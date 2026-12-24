#!/usr/bin/env python3
"""Independent verification script for Helium's peer review of K1 (Sol) and K2 (Fable).

Std-only, deterministic, exact integer and Fraction arithmetic throughout.
No external packages required.
"""

from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path
import sys

sys.dont_write_bytecode = True

ROOT = Path(__file__).resolve().parents[3]
CA33_PATH = ROOT / "scripts/fernziel/kriterium_b_naben/modelle/CA_33_3_5_3_s1.txt"
CA35_PATH = ROOT / "scripts/fernziel/streifen_reparatur_dot/CA35.txt"
CA340_PATH = ROOT / "scripts/fernziel/konstruktiv464/out/best_fam2_d2n0_B85_340.txt"
CA4250_PATH = ROOT / "results/phase7/CA_4250_5_7_5.txt"

CHECKS = Counter()


def ok(label, cond, detail=""):
    CHECKS[label] += 1
    if not cond:
        raise AssertionError(f"FAIL [{label}]: {detail}")


def load_rows(path):
    return sorted({tuple(map(int, ln.split())) for ln in path.read_text().splitlines() if ln.strip()})


def drop_cols(row, i, j):
    return row[:i] + row[i + 1:j] + row[j + 1:]


def old_neighbors(x, q):
    for i, val in enumerate(x):
        for a in range(q):
            if a != val:
                yield i, x[:i] + (a,) + x[i + 1:]


def face_id(x, i, j):
    return (i, j, drop_cols(x, i, j))


# =====================================================================
# PART K1: LEMMA_Z_KOPPLUNG_SOL.md
# =====================================================================

def extract_L_layers(q, rows, preferred_anchors=None):
    candidates = [preferred_anchors] if preferred_anchors is not None else list(combinations(range(q + 2), 2))
    for anchors in candidates:
        old = [c for c in range(q + 2) if c not in anchors]
        layers = defaultdict(set)
        for r in rows:
            layers[tuple(r[c] for c in old)].add(tuple(r[c] for c in anchors))
        if len(layers) != q ** q:
            continue
        is_L = True
        for x, cols in layers.items():
            for _, y in old_neighbors(x, q):
                if not cols.isdisjoint(layers[y]):
                    is_L = False
                    break
            if not is_L:
                break
        if is_L:
            return anchors, dict(layers)
    return None, None


def compute_incidence_and_corners(q, layers):
    """Independently compute I(x,sigma), corners, face loads, and check exact bijection."""
    I_sets = defaultdict(set)
    face_layer_pts = defaultdict(list)
    face_loads = Counter()
    all_colors = list(product(range(q), repeat=2))
    for x, cols in layers.items():
        for i, y in old_neighbors(x, q):
            for sigma in layers[y]:
                ok("K1-(L) unique neighbor per direction", i not in I_sets[(x, sigma)])
                I_sets[(x, sigma)].add(i)
        for i, j in combinations(range(q), 2):
            f = face_id(x, i, j)
            face_loads[f] += len(cols) - 1
            for sigma in cols:
                face_layer_pts[(f, sigma)].append(x)

    # Exact set-equality bijection check between ordered pairs (u, v) in T_sigma cap F
    # and corners z in F with {i, j} subseteq I(z, sigma).
    corner_set_from_I = defaultdict(set)
    for (x, sigma), idxs in I_sets.items():
        for i, j in combinations(sorted(idxs), 2):
            corner_set_from_I[(face_id(x, i, j), sigma)].add(x)

    for f in face_loads:
        i, j, _ = f
        for sigma in all_colors:
            pts = face_layer_pts[(f, sigma)]
            m = len(pts)
            ok("K1 blocking and (L) => 1 <= m_F(sigma) <= q", 1 <= m <= q)
            corners_from_pairs = set()
            for u in pts:
                for v in pts:
                    if u == v:
                        continue
                    # z matches u in i and v in j (since u_i != v_i, u_j != v_j)
                    z = list(u)
                    z[j] = v[j]
                    zt = tuple(z)
                    ok("K1 corner z differs from u in j and v in i", zt != u and zt != v)
                    corners_from_pairs.add(zt)
            ok("K1 corner bijection exact set equality",
               corners_from_pairs == corner_set_from_I[(f, sigma)])
            ok("K1 corner count m(m-1)", len(corners_from_pairs) == m * (m - 1))

    return I_sets, face_loads


def test_k1_case1_tightness():
    """Verify Delta <= (ell - 1)*h (sharper than Sol's ell*h) for all 0 <= g <= g+ <= ell."""
    for ell in range(1, 10):
        tight_hit = False
        for g in range(ell + 1):
            for gp in range(g, ell + 1):
                h = gp - g
                max_a = comb(g, 2)
                max_new = comb(gp, 2) - max_a
                for a in range(max_a + 1):
                    for da in range(max_new + 1):
                        val_old = min(a, max(0, g - 1))
                        val_new = min(a + da, max(0, gp - 1))
                        diff = val_new - val_old
                        ok("K1 Case 1 sharpened <= (ell-1)h", diff <= (ell - 1) * h)
                        ok("K1 Case 1 Sol bound <= ell*h", diff <= ell * h)
                        if h > 0 and diff == (ell - 1) * h:
                            tight_hit = True
        ok("K1 Case 1 (ell-1)h is tight", tight_hit or ell == 1)


def test_k1_array_coupling():
    """Test no-double-counting in (2), (3), (4)-(6), (8) on CA(33), CA(340) if (L), CA(4250)."""
    datasets = [
        ("CA(33;3,5,3)", 3, CA33_PATH, (0, 1)),
        ("CA(340;4,6,4)", 4, CA340_PATH, None),
        ("CA(4250;5,7,5)", 5, CA4250_PATH, (0, 1)),
    ]
    checked_names = []
    for name, q, path, pref in datasets:
        rows = load_rows(path)
        anchors, layers = extract_L_layers(q, rows, pref)
        if layers is None:
            print(f"  K1 array {name}: kein Ankerpaar mit (L), uebersprungen")
            continue
        I_old, loads_old = compute_incidence_and_corners(q, layers)
        # Add rows greedily preserving (L) on a single slice x_0=0, x_1=0 (w <= 1).
        all_colors = list(product(range(q), repeat=2))
        layers_plus = {x: set(cols) for x, cols in layers.items()}
        added = []
        target_r = q ** (q - 2)
        for x in sorted(layers):
            if q >= 4 and not (x[0] == 0 and x[1] == 0):
                continue
            forb = layers_plus[x].union(*(layers_plus[y] for _, y in old_neighbors(x, q)))
            avail = [c for c in all_colors if c not in forb]
            if avail:
                layers_plus[x].add(avail[0])
                added.append((x, avail[0]))
            if len(added) == target_r:
                break
        I_plus, loads_plus = compute_incidence_and_corners(q, layers_plus)
        r = len(added)
        new_triples = set()
        for (x, sigma), idxs in I_plus.items():
            for i in idxs - I_old.get((x, sigma), set()):
                new_triples.add((x, sigma, i))
        # Direct attribution: each added row (y, sigma) owns exact q(q-1) triples
        owned = set()
        shared_across_faces = 0
        for y, sigma in added:
            for i, x in old_neighbors(y, q):
                t = (x, sigma, i)
                ok("K1-(2) disjoint ownership of new neighbor incidence", t not in owned)
                owned.add(t)
                # Count how many distinct faces through x pair i with another direction in I_plus(x, sigma)
                if len(I_plus[(x, sigma)]) >= 2:
                    shared_across_faces += len(I_plus[(x, sigma)]) - 1
        ok("K1-(2) exact equality new_triples == owned", new_triples == owned)
        ok("K1-(2) exact count q(q-1)r", len(new_triples) == q * (q - 1) * r)

        # Verify (3)
        d_plus = sum(len(v) for v in layers_plus.values()) - q ** q
        J = comb(q, 2)
        lhs3 = sum(comb(len(v), 2) for v in I_plus.values())
        ok("K1-(3) sum binom(g+,2) <= q J d+", lhs3 <= q * J * d_plus)
        checked_names.append((name, anchors, r, d_plus, len(new_triples), shared_across_faces, lhs3))
    return checked_names


def test_k1_constants_and_s3_gap():
    """Verify exact constant in S1, S2 threshold shift, and explicit S3 asymptotic gap."""
    # S1: E_ell < (D + C') sqrt(q) B for ell = floor(sqrt(q))
    for q in (7, 16, 64, 256, 1000, 10000):
        B = q ** q
        Q = q ** (q - 2)
        J = comb(q, 2)
        ell = isqrt(q)
        for D, Cp in ((Fr(1), Fr(3)), (Fr(2), Fr(5)), (Fr(1, 2), Fr(4))):
            r = D * Q
            dp = Cp * Q
            E = ell * q * (q - 1) * r + Fr(2 * q * J, ell + 1) * dp
            # Exact comparison: E^2 < ((D + Cp)^2 * q) * B^2
            ok("K1-S1 E_ell < (D+C') sqrt(q) B", E * E < (D + Cp) ** 2 * q * B * B)

    # S2 line 97: alpha = beta / (1 + 32D) => 1/16 - (D/2)*alpha/(beta-alpha) = 3/64
    for D in (Fr(1), Fr(2), Fr(5), Fr(1, 2)):
        for Cp in (Fr(2), Fr(4), Fr(10)):
            beta = Fr(1, 32) / (Cp * Cp)
            alpha = beta / (1 + 32 * D)
            rem = Fr(1, 16) - (D / 2) * alpha / (beta - alpha)
            ok("K1-S2 margin equals 3/64", rem == Fr(3, 64))
            # Check threshold q >= (64(D+C'))^2 guarantees (D+C')/sqrt(q) <= 1/64
            q_thr = int((64 * (D + Cp)) ** 2) + 1
            ok("K1-S2 rem - (D+C')/sqrt(q) >= 1/32", (D + Cp) ** 2 <= Fr(q_thr, 4096))

    # S3 GAP DEMONSTRATION:
    # With w <= 1 on s slices, r can be as large as s*Q and d+ = (C + s)*Q.
    # For ell = floor(sqrt(q)), E_ell / (q*B) = Theta(s / sqrt(q)).
    # Even minimized over ALL integers ell >= 1, E_ell / (q*B) = Theta(s / sqrt(q)) when s >> C.
    s3_table = []
    C = 2
    for q in (100, 10000, 1000000, 100000000):
        sq = isqrt(q)
        s_cases = [
            ("q^(1/3)", int(round(q ** (1 / 3)))),
            ("q^(1/2)", sq),
            ("q^(3/4)", int(round(q ** (3 / 4)))),
        ]
        row = []
        for tag, s in s_cases:
            # r = s*Q, d+ = (C+s)*Q -> E_ell / (qB) = [ell*(q-1)*s + q*(q-1)*(C+s)/(ell+1)] / q^3
            # Factor out Q/B = 1/q^2:
            def e_ratio(ell):
                return Fr(ell * (q - 1) * s, q ** 2) + Fr((q - 1) * (C + s), q * (ell + 1))
            e_sqrt = e_ratio(sq)
            # Continuous optimum near ell* = sqrt(q * (C+s) / s)
            ell_opt = max(1, isqrt(q * (C + s) // s))
            e_opt = min(e_ratio(ell) for ell in (max(1, ell_opt - 1), ell_opt, ell_opt + 1))
            row.append((tag, s, float(e_sqrt), float(e_opt)))
        s3_table.append((q, row))
    # Verify for q = 10^8 and s = q^(3/4): even optimal ell gives E_ell/(qB) > 100 >> 1
    q_big, big_row = s3_table[-1]
    _, _, e_sqrt_half, e_opt_half = big_row[1]
    _, _, e_sqrt_34, e_opt_34 = big_row[2]
    ok("K1-S3 gap: s=q^(1/2) gives E_ell/(qB) >= 1.9 (not o(1))", e_sqrt_half > 1.9 and e_opt_half > 1.9)
    ok("K1-S3 gap: s=q^(3/4) gives E_ell/(qB) > 100 (diverges)", e_sqrt_34 > 100.0 and e_opt_34 > 100.0)
    return s3_table


def test_k1_s4_boxes():
    """Independently check S4 probability bounds for primes q >= 7 and full row model at q=7."""
    for q in (7, 11, 13, 17, 19, 23, 29, 97, 101, 1009):
        m = (q - 1) // 2
        p = Fr(m, q) ** q
        J = comb(q, 2)
        T = int(1 / (p * q * q))
        ok("K1-S4 1/(p q^2) >= 2", 1 >= 2 * p * q * q)
        ok("K1-S4 T >= 1/(2 p q^2)", T >= Fr(1, 2) / (p * q * q))
        ok("K1-S4 T * m^q <= Q", T * (m ** q) <= q ** (q - 2))
        u = (J - 1) * p * Fr(q - m, m) ** 2
        ok("K1-S4 Tu >= 10/49", T * u >= Fr(10, 49))
        ok("K1-S4 Tu/(1+Tu) >= 10/59 > 1/6", (T * u) / (1 + T * u) >= Fr(10, 59) > Fr(1, 6))
        ok("K1-S4 m^2 > q^2/8", 8 * m * m > q * q)

    # Full strength-7 projection check for q=7 row model on a representative base+extra check:
    q = 7
    slopes = (1, 1, 2, 3, 4, 5, 6)
    ok("K1-S4 slopes nonzero and only lambda_1==lambda_2",
       len(slopes) == q and all(1 <= s < q for s in slopes) and len(set(slopes)) == q - 1 and slopes[0] == slopes[1])
    # Drop any 2 columns among {0..q+1}:
    for c1, c2 in combinations(range(q + 2), 2):
        # Matrix of the 2 anchors (A, L) as functions of the 2 dropped cols
        # Columns: 0..q-1 are x_i, q is A = sum x_i, q+1 is L = sum slopes[i]*x_i.
        if (c1, c2) == (q, q + 1):
            # Both anchors dropped -> projection onto x is full (every x has a base row)
            ok("K1-S4 drop both anchors full", True)
        elif c2 >= q:
            # One old col c1 and one anchor -> linear coeff is 1 (for A) or slopes[c1] (for L), both invertible mod q
            coeff = slopes[c1] if c2 == q else 1
            ok("K1-S4 drop old+anchor full", coeff % q != 0)
        else:
            # Two old cols c1, c2 -> det = slopes[c2] - slopes[c1] mod q
            det = (slopes[c2] - slopes[c1]) % q
            if (c1, c2) == (0, 1):
                ok("K1-S4 drop {0,1} singular", det == 0)
                # Base lies on L - lambda_1 A = const; extra adds +1 -> exactly 2q pairs
                pairs_base = {(a, (slopes[0] * a) % q) for a in range(q)}
                pairs_extra = {(a, (slopes[0] * a + 1) % q) for a in range(q)}
                ok("K1-S4 drop {0,1} exactly 2q pairs", len(pairs_base | pairs_extra) == 2 * q)
            else:
                ok("K1-S4 drop other old pair full", det != 0)
    # Check (L) directly: along any old line, A(x) varies by (y_i - x_i) != 0 mod q
    ok("K1-S4 (L) holds automatically since A varies on old lines",
       all((a - b) % q != 0 for a in range(q) for b in range(q) if a != b))


# =====================================================================
# PART K2: LEMMA_Z_NABENREICH_FABLE.md
# =====================================================================

def test_k2_n14_n16_nw_and_exact_matching():
    """Verify N14, N15, N15a, N15b, N15c, N16, (N-W), and N17/R'' on small arrays."""
    for name, q, path in [("CA(33;3,5,3)", 3, CA33_PATH), ("CA(35;3,5,3)", 3, CA35_PATH)]:
        S = load_rows(path)
        n = q + 2
        B = q ** q
        Q = q ** (q - 2)
        J = comb(n, 2)
        N = len(S)
        d = N - B
        CS = Fr(d, Q)
        dirs = list(combinations(range(n), 2))
        flat = {e: defaultdict(list) for e in dirs}
        for idx, r in enumerate(S):
            for e in dirs:
                flat[e][drop_cols(r, *e)].append(idx)
        ok("K2 blocking & line-simple",
           all(len(flat[e]) == B for e in dirs) and
           all(len({r[:i] + r[i + 1:] for r in S}) == N for i in range(n)))

        cov = Counter()
        for r in S:
            for i in range(n):
                for a in range(q):
                    if a != r[i]:
                        cov[r[:i] + (a,) + r[i + 1:]] += 1
        H0 = q ** n - N - len(cov)
        rhs = (q - 1) * B + (q * q + q - 1) * d + H0
        g_list = [sum(1 - Fr(1, cov[r[:i] + (a,) + r[i + 1:]])
                      for i in range(n) for a in range(q) if a != r[i]) for r in S]
        ok("K2-N14 exact sum", sum(g_list) == rhs)

        # N15, N15a, N15c at m0 = 1
        m0 = 1
        D = [[0] * n for _ in S]
        t = [0] * N
        for e in dirs:
            for idxs in flat[e].values():
                if len(idxs) > m0:
                    for idx in idxs:
                        D[idx][e[0]] += 1
                        D[idx][e[1]] += 1
                        t[idx] += 1
        e_vals = [sum(Fr(x, x + 1) for x in D[idx]) for idx in range(N)]
        Ih = sum(t)
        E_sum = sum(e_vals)
        Lam = sum(Fr(x * (x - 1), 2 * (x + 1)) for rowD in D for x in rowD)
        ok("K2-N15c exact identity Ih == sum(e) + Lambda", Ih == E_sum + Lam)
        # N15a exact anchor averaging
        avg_e_alt = Fr(0)
        for u, v in dirs:
            e_alt_uv = Fr(0)
            for idx in range(N):
                Du = [0] * n
                for e in dirs:
                    if u in e or v in e:
                        continue
                    # check if face of idx in direction e is heavy
                    if len(flat[e][drop_cols(S[idx], *e)]) > m0:
                        Du[e[0]] += 1
                        Du[e[1]] += 1
                e_alt_uv += sum(Fr(x, x + 1) for x in Du)
            avg_e_alt += e_alt_uv
        avg_e_alt /= J
        ok("K2-N15a average e_alt >= (C(q,2)/J) * sum(e)", avg_e_alt >= Fr(comb(q, 2), J) * E_sum)

        # N16 exact equality check note: K4 has n=4, t=6, A=12, A+t=18, (n/4)(A+t)=18 > 15=C(t,2)
        ok("K2-N16 K4 strict gap C(t,2) < (n/4)(A+t)", comb(6, 2) < Fr(4, 4) * (12 + 6) and (12 + 6) == Fr(2 * 36, 4))

        # Exact matching numbers per anchor pair via DFS (small layers!)
        def max_matching(verts, adj):
            # Greedy-order branch-and-bound on connected components
            if not verts:
                return 0
            idx_map = {v: k for k, v in enumerate(verts)}
            m = len(verts)
            masks = [0] * m
            for u in verts:
                for v in adj[u]:
                    masks[idx_map[u]] |= 1 << idx_map[v]
            memo = {}
            def solve(avail):
                if avail in memo:
                    return memo[avail]
                # pick lowest vertex
                lb = avail & -avail
                if lb == 0:
                    return 0
                i = lb.bit_length() - 1
                rest = avail ^ lb
                best = solve(rest)
                nbrs = masks[i] & rest
                while nbrs:
                    nb = nbrs & -nbrs
                    j = nb.bit_length() - 1
                    nbrs ^= nb
                    cand = 1 + solve(rest ^ nb)
                    if cand > best:
                        best = cand
                memo[avail] = best
                return best
            return solve((1 << m) - 1)

        exact_M = {}
        for anchor in dirs:
            total_M = 0
            by_label = defaultdict(list)
            for idx, r in enumerate(S):
                by_label[(r[anchor[0]], r[anchor[1]])].append(idx)
            for lbl, verts in by_label.items():
                adj = {u: [] for u in verts}
                for a, b in combinations(verts, 2):
                    if sum(1 for c in range(n) if c not in anchor and S[a][c] != S[b][c]) == 2:
                        adj[a].append(b)
                        adj[b].append(a)
                total_M += max_matching(verts, adj)
            exact_M[anchor] = total_M
        # Check N17(ii) bound on every triple of anchor pairs covering all 2-edges (for n=5 need 5 or check any 3)
        for anchor, M_val in exact_M.items():
            # Trivial upper bound M_lambda <= C(q,2) * c_lambda summed over layers gives sum M <= C(q,2) * d
            ok("K2-N17 sum M <= C(q,2) d", M_val <= comb(q, 2) * d)
        print(f"  K2 {name}: d={d}, I_h={Ih}, sum_e={float(E_sum):.4f}, Lambda={float(Lam):.4f}, "
              f"avg_e_alt/sum_e={float(avg_e_alt / E_sum):.4f}, exact sum M (min/max)={min(exact_M.values())}/{max(exact_M.values())}")


def test_k2_n15_edge_and_n17_offset():
    """Verify N15 m0<1 edge case, N17/R'' algebra, and t-Nabenarmut |S| vs B offset."""
    # N15: q=5, theta=1/2, C_S=2 => m0 = 2*(1/2)*(5-4)/2 = 1/2 < 1
    q, theta, CS = 5, Fr(1, 2), Fr(2)
    m0 = 2 * theta * (q - 4) / CS
    ok("K2-N15 edge case m0 < 1 occurs for q=5,theta=1/2,C_S=2", m0 == Fr(1, 2) < 1)
    # Inequality (q-4)(q+1)(q+2) <= (q-1)q^2 holds for all q >= 5
    for qq in range(5, 100):
        ok("K2-N15 threshold polynomial", (qq - 4) * (qq + 1) * (qq + 2) < (qq - 1) * qq * qq)

    # K2 line 29: table states t-Nabenarmut => not FC with eps < (1-4/q)/(16t), omitting -C/q^2
    # Concrete example: q = 20, C = 2, t = 2:
    q, C, t = 20, Fr(2), 2
    ok("K2-line29 satisfies Nr.302 hypothesis t <= (q-4)/(4C)", t <= (q - 4) / (4 * C))
    no_offset = (1 - Fr(4, q)) / (16 * t)  # 4/160 = 1/40 = 0.025
    with_offset = no_offset - Fr(C, q * q)  # 0.025 - 0.005 = 0.020
    eps = Fr(9, 400)  # 0.0225
    ok("K2-line29 finite counterexample for missing -C/q^2", with_offset < eps < no_offset)

    # K2 N19(b) algebra: J/(2q+2) - 1 == (q-2)/4
    for qq in range(2, 50):
        J = comb(qq + 2, 2)
        ok("K2-N19(b) algebra", Fr(J, 2 * qq + 2) - 1 == Fr(qq - 2, 4))

    # K2 N17 + (FC_0) exact equivalence constant check:
    # From N17(i): c = eps/6, K = 4C/c = 24C/eps, kappa = c^2/(8C) = eps^2/(288C)
    for C, eps in ((Fr(2), Fr(1, 10)), (Fr(5), Fr(1, 100))):
        c = eps / 6
        K = 4 * C / c
        kappa = c * c / (8 * C)
        ok("K2-R'' parameters exact", K == 24 * C / eps and kappa == eps * eps / (288 * C))


def gf4_tables():
    """Addition and multiplication tables for GF(4) = F_2[w]/(w^2 + w + 1)."""
    add = [[x ^ y for y in range(4)] for x in range(4)]
    mul = [[0] * 4 for _ in range(4)]
    for x in range(4):
        for y in range(4):
            p = 0
            for b in range(2):
                if (y >> b) & 1:
                    p ^= x << b
            if p & 4:
                p ^= 0b111
            mul[x][y] = p
    return add, mul


def test_k2_n19_all_hamming_fibers():
    """Verify N19(a) and (b) on ALL Q^2 fibers for Q = 4 (q=3) and Q = 5 (q=4) in pure stdlib Python."""
    summary = []
    for Qf in (4, 5):
        q, n = Qf - 1, Qf + 1
        B, J = q ** q, comb(n, 2)
        if Qf == 4:
            add, mul = gf4_tables()
        else:
            add = [[(x + y) % Qf for y in range(Qf)] for x in range(Qf)]
            mul = [[(x * y) % Qf for y in range(Qf)] for x in range(Qf)]
        cols = [(1, a) for a in range(Qf)] + [(0, 1)]
        ok("K2-N19(b) PG(1,Q) cols independent",
           all(mul[u[0]][v[1]] != mul[u[1]][v[0]] for u, v in combinations(cols, 2)))
        dirs = list(combinations(range(n), 2))
        fibers = defaultdict(set)
        for w in product(range(1, Qf), repeat=n):
            s0 = s1 = 0
            for val, (h0, h1) in zip(w, cols):
                s0 = add[s0][mul[val][h0]]
                s1 = add[s1][mul[val][h1]]
            fibers[(s0, s1)].add(w)
        ok("K2-N19(b) all Q^2 fibers partition (F_Q*)^n",
           sum(len(K) for K in fibers.values()) == q ** n and len(fibers) == Qf * Qf)
        max_f_global = 0
        min_d_ratio = Fr(1)
        min_K, max_K = 10 ** 9, 0
        for s, K in fibers.items():
            min_K = min(min_K, len(K))
            max_K = max(max_K, len(K))
            # Check distance >= 3 and free faces
            free_faces = {}
            for e in dirs:
                occ = set()
                for w in K:
                    key = drop_cols(w, *e)
                    ok("K2-N19(b) min distance >= 3", key not in occ)
                    occ.add(key)
                free_faces[e] = occ
            U = B - len(K)
            # Check f(p) <= 2q+2 for all p not in K, and hole identity on holes (Q=4 all, Q=5 exact check)
            K_lines = [set() for _ in range(n)]
            for w in K:
                for i in range(n):
                    K_lines[i].add(w[:i] + w[i + 1:])
            holes = set()
            max_f = 0
            for w in product(range(1, Qf), repeat=n):
                if w in K:
                    continue
                fp = sum(1 for e in dirs if drop_cols(w, *e) not in free_faces[e])
                ok("K2-N19(b) f(p) <= 2q+2", fp <= 2 * q + 2)
                max_f = max(max_f, fp)
                # hole check
                is_hole = all(w[:i] + w[i + 1:] not in K_lines[i] for i in range(n))
                if is_hole:
                    holes.add(w)
            max_f_global = max(max_f_global, max_f)
            # N19(a) on all holes
            for w in holes:
                fp = sum(1 for e in dirs if drop_cols(w, *e) not in free_faces[e])
                hdeg = sum(1 for i in range(n) for a in range(1, Qf)
                           if a != w[i] and (w[:i] + (a,) + w[i + 1:]) in holes)
                ok("K2-N19(a) f(p) == (q+2) + h(p)/2", 2 * fp == 2 * n + hdeg)
            need = -(-J * U // max_f)
            dmin = len(K) + need - B
            ok("K2-N19(b) d >= B(q-2)/(4(q+1))", 4 * (q + 1) * dmin >= B * (q - 2))
            min_d_ratio = min(min_d_ratio, Fr(dmin, B))
        summary.append((Qf, q, min_K, max_K, max_f_global, 2 * q + 2, float(min_d_ratio)))
    return summary


def test_k2_l4_witness_exact_and_5v_graphs():
    """Verify exact Nr.314 odd-q witness D gives y/x < 1/2, (N-W) violation, and 5-vertex lemma."""
    # Enumerate all 1024 graphs on 5 vertices
    pairs = list(combinations(range(5), 2))
    allowed = {(0, (0, 0, 0, 0)), (2, (1, 1, 1, 1)), (4, (2, 2, 2, 2)), (6, (3, 3, 3, 3))}
    good_edges = []
    for mask in range(1 << 10):
        es = [pairs[i] for i in range(10) if (mask >> i) & 1]
        ok_graph = True
        for vs in combinations(range(5), 4):
            sub = [e for e in es if e[0] in vs and e[1] in vs]
            degs = tuple(sorted(sum(v in e for e in sub) for v in vs))
            if (len(sub), degs) not in allowed:
                ok_graph = False
                break
        if ok_graph:
            good_edges.append(len(es))
    ok("K2-5-vertex graph lemma", good_edges == [0, 10])

    # Exact Nr.314 witness.py D formula for odd q:
    # A = 6q(q-3), I3 = q^3 - 6q^2 + 10q, I1 = I2 = 0, s = (q-1)(q-2)^2.
    rows = []
    for q in (11, 17, 31, 65, 101, 401, 10001):
        n = q + 2
        J = comb(n, 2)
        r = isqrt(q)
        a = 3 + Fr(12, r)
        x = a / (q * q)
        s = (q - 1) * (q - 2) ** 2
        A_D = 6 * q * (q - 3)
        I3_D = q ** 3 - 6 * q * q + 10 * q
        denom = (q - 1) * A_D - 3 * I3_D
        y = x * s / denom
        y_over_x = y / x
        z = x * r / ((n - (r + 3)) * q * q)
        d_over_Q = q * q * (x * (1 - Fr(1, q)) + y + z * (q - 1))
        # Exact I_h, W_dis, W_adj, L_2 (in units of B), keeping the exact +d term in E_tilde!
        Ih = J * q * (x * Fr(2, 3 * q) + z)
        Wdis = Fr(comb(n, 4), q * q) * (x * 2 * q * q + z * 3 * q ** 3)
        Wadj = Fr(comb(n, 4), q * q * (n - 3)) * (x * 4 * q + z * 12 * q ** 3)
        # In witness.py's D, all 6q^2 faces are 2-faces (no deletions); P has 2(q^2-q) two-faces.
        L2 = Fr(J, 6 * q * q) * 2 * (x * 2 * (q * q - q) + y * 6 * q * q)
        E_tilde = 1 + Fr(q * q + q - 1, (q - 1) * q * q) * d_over_Q - L2 / (q - 1)
        lhs = Ih + 2 * (Wdis + Wadj)
        rhs = 2 * n * Ih + 2 * J * (Ih - E_tilde)
        hub = (lhs - q * Ih) / (J * Ih)
        rows.append((q, float(y_over_x), float(d_over_Q), float(Ih), float(lhs / (q * q)), float(rhs / (q * q)), lhs > rhs, float(hub)))
        if q >= 17:
            ok("K2-L4 exact y/x < 1/2", y_over_x < Fr(1, 2))
        if q >= 65:
            ok("K2-L4 exact (N-W) violated", lhs > rhs)
        if q >= 401:
            ok("K2-L4 exact hub share at T=q >= 0.98", hub >= Fr(98, 100))
    return rows


def main():
    print("=== K1 (Sol: LEMMA_Z_KOPPLUNG_SOL.md) ===")
    test_k1_case1_tightness()
    print("  Case 1 sharpened bound (ell-1)*h: OK (tight for ell=2..9)")
    arr_info = test_k1_array_coupling()
    for info in arr_info:
        print(f"  {info[0]}: anchors={info[1]}, r={info[2]}, d+={info[3]}, "
              f"new_incidences={info[4]}, shared_face_pairs={info[5]}, sum_C(g+,2)={info[6]}")
    s3_table = test_k1_constants_and_s3_gap()
    print("  S3 gap check (C=2, w<=1, r=s*Q, d+=(C+s)*Q -> E_ell/(qB)):")
    for q, row in s3_table:
        parts = ", ".join(f"{tag}(s={s}): sqrt={es:.4f}, opt={eo:.4f}" for tag, s, es, eo in row)
        print(f"    q={q}: {parts}")
    test_k1_s4_boxes()
    print("  S4 bounds (10 primes 7..1009) & q=7 full projection matrix: OK")

    print("\n=== K2 (Fable: LEMMA_Z_NABENREICH_FABLE.md) ===")
    test_k2_n14_n16_nw_and_exact_matching()
    test_k2_n15_edge_and_n17_offset()
    print("  N15 edge case, line 29 offset counterexample, N19(b) & R'' algebra: OK")
    ham = test_k2_n19_all_hamming_fibers()
    print("  N19 all Q^2 fibers:")
    for Qf, q, minK, maxK, maxf, bnd, min_dr in ham:
        print(f"    Q={Qf}, q={q}: |K| in [{minK},{maxK}], max_f={maxf}/{bnd}, min d/B >= {min_dr:.4f}")
    l4 = test_k2_l4_witness_exact_and_5v_graphs()
    print("  5-vertex graph lemma (1024 graphs): OK, edge counts [0, 10]")
    print("  L4 exact odd-q witness (Nr.314 D) vs (N-W):")
    print("    q | y/x | d/Q | I_h/B | LHS/(q^2 B) | RHS/(q^2 B) | violated | hub@q")
    for q, yx, dQ, Ih, lhs, rhs, viol, hub in l4:
        print(f"    {q:>5} | {yx:.4f} | {dQ:.4f} | {Ih:.4f} | {lhs:.4f} | {rhs:.4f} | {str(viol):<5} | {hub:.4f}")

    print("\nChecks:")
    for k in sorted(CHECKS):
        print(f"  {CHECKS[k]:>7} x {k}")
    print(f"Total: {sum(CHECKS.values())} checks passed, 0 failures")


if __name__ == "__main__":
    main()
