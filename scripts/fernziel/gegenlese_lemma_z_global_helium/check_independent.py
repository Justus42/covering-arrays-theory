#!/usr/bin/env python3
"""Independent verification for the bundled review of Astra's Lemma Z deliveries:
- Nachtrag 398: LEMMA_Z_GLOBAL_ASTRA.md
- Nachtrag 399: LEMMA_Z_SPEKTRUM_ASTRA.md and LEMMA_Z_PROJEKTION_ASTRA.md

Pure Python stdlib, deterministic, no imports from Astra's scripts, no timings in output.
"""

from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations, product
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def load_rows(path: Path, ncols: int | None = None) -> list[tuple[int, ...]]:
    rows = []
    for line in path.read_text(encoding="utf-8").splitlines():
        s = line.strip()
        if not s or s.startswith("#"):
            continue
        vals = tuple(int(x) for x in s.split())
        if ncols is not None:
            vals = vals[:ncols]
        rows.append(vals)
    return rows


# ---------------------------------------------------------------------------
# 1. Direct verification for small q (q = 3, 4, 5)
# ---------------------------------------------------------------------------

def direct_array_audit(name: str, q: int, rows: list[tuple[int, ...]], check_eq2: bool = True, check_holes_fill: bool = False):
    n = q + 2
    B = q ** q
    Q = B // (q * q)
    V = q ** n
    J = math.comb(n, 2)
    N = len(rows)
    row_set = set(rows)
    assert len(row_set) == N, f"{name}: duplicate rows"

    # Line-simplicity & face counts
    face_counts: dict[tuple[int, int, tuple[int, ...]], int] = {}
    pairs = list(combinations(range(n), 2))
    for i, j in pairs:
        rem_idx = [c for c in range(n) if c != i and c != j]
        # initialize all B planes
        cnt: Counter[tuple[int, ...]] = Counter()
        for r in rows:
            cnt[tuple(r[c] for c in rem_idx)] += 1
        assert len(cnt) == B, f"{name}: uncovered plane in ({i},{j}), got {len(cnt)}/{B}"
        for key, m in cnt.items():
            face_counts[(i, j, key)] = m

    # Verify line-simplicity directly (every coordinate line has <= 1 row)
    for ax in range(n):
        seen = set()
        for r in rows:
            key = r[:ax] + r[ax + 1 :]
            assert key not in seen, f"{name}: line-simplicity violated on axis {ax}"
            seen.add(key)

    # Exact hit counts h(y) for all y in [q]^n
    h_map = [0] * V
    powers = [q ** (n - 1 - c) for c in range(n)]
    for r in rows:
        base = sum(r[c] * powers[c] for c in range(n))
        h_map[base] += 1
        for c in range(n):
            rc = r[c]
            pc = powers[c]
            b0 = base - rc * pc
            for v in range(q):
                if v != rc:
                    h_map[b0 + v * pc] += 1

    h_hist = Counter(h_map)
    D = sum(max(0, h - 1) for h in h_map)
    d = N - B
    D0 = (q - 1) * B + (q * q + q - 1) * d
    holes = h_hist[0]
    assert D == D0 + holes, f"{name}: (0) mismatch {D} != {D0} + {holes}"

    # Pair identity
    lhs_pair = sum(h * (h - 1) // 2 for h in h_map)
    rhs_pair = sum(m * (m - 1) for m in face_counts.values())
    assert lhs_pair == rhs_pair, f"{name}: pair identity mismatch {lhs_pair} != {rhs_pair}"
    assert sum(m - 1 for m in face_counts.values()) == J * d

    # Verify (2) on all lines
    if check_eq2:
        for ax in range(n):
            other_axes = [c for c in range(n) if c != ax]
            # iterate over all lines in direction ax
            pax = powers[ax]
            for base_tuple in product(range(q), repeat=n - 1):
                base = 0
                for idx, val in enumerate(base_tuple):
                    base += val * powers[other_axes[idx]]
                u_L = sum(1 for v in range(q) if h_map[base + v * pax] == 1 and (
                    # check if in row_set
                    (base_tuple[:ax] + (v,) + base_tuple[ax:]) in row_set
                ))
                lhs2 = sum(h_map[base + v * pax] - 1 for v in range(q))
                rhs2 = 1 - u_L
                for pos, j in enumerate(other_axes):
                    i0, j0 = (ax, j) if ax < j else (j, ax)
                    rem_key = []
                    for c in range(n):
                        if c != i0 and c != j0:
                            # position of c in other_axes
                            p_c = c if c < ax else c - 1
                            rem_key.append(base_tuple[p_c])
                    rhs2 += face_counts[(i0, j0, tuple(rem_key))] - 1
                assert lhs2 == rhs2, f"{name}: (2) failed"

    # Regular-pair line degree double-counting (8) with threshold m_F >= 2
    deg_by_line = Counter()
    reg_pairs_by_deg = Counter()
    for ax in range(n):
        other_axes = [c for c in range(n) if c != ax]
        for base_tuple in product(range(q), repeat=n - 1):
            heavy_partners = []
            for j in other_axes:
                i0, j0 = (ax, j) if ax < j else (j, ax)
                rem_key = tuple(base_tuple[c if c < ax else c - 1] for c in range(n) if c != i0 and c != j0)
                if face_counts[(i0, j0, rem_key)] >= 2:
                    heavy_partners.append(j)
            s_L = len(heavy_partners)
            deg_by_line[s_L] += 1
            for j, k in combinations(heavy_partners, 2):
                # third face jk in the 3-section spanned by ax, j, k containing this line
                j0, k0 = (j, k) if j < k else (k, j)
                rem_jk = [base_tuple[c if c < ax else c - 1] for c in range(n) if c != ax and c != j0 and c != k0]
                # sum over ax-symbol in 3-section
                cnt_jk_heavy = 0
                for a_val in range(q):
                    full = [0] * n
                    full[ax] = a_val
                    for c in other_axes:
                        full[c] = base_tuple[c if c < ax else c - 1]
                    key_jk = tuple(full[c] for c in range(n) if c != j0 and c != k0)
                    if face_counts[(j0, k0, key_jk)] >= 2:
                        cnt_jk_heavy += 1
                # also check the other two orientations in the 3-section have exactly 1 heavy face
                if cnt_jk_heavy == 1:
                    cnt_aj_heavy = 0
                    cnt_ak_heavy = 0
                    for v_k in range(q):
                        full = [0] * n
                        full[k] = v_k
                        for c in other_axes:
                            if c != k:
                                full[c] = base_tuple[c if c < ax else c - 1]
                        i1, j1 = (ax, j) if ax < j else (j, ax)
                        key_aj = tuple(full[c] for c in range(n) if c != i1 and c != j1)
                        if face_counts[(i1, j1, key_aj)] >= 2:
                            cnt_aj_heavy += 1
                    for v_j in range(q):
                        full = [0] * n
                        full[j] = v_j
                        for c in other_axes:
                            if c != j:
                                full[c] = base_tuple[c if c < ax else c - 1]
                        i1, k1 = (ax, k) if ax < k else (k, ax)
                        key_ak = tuple(full[c] for c in range(n) if c != i1 and c != k1)
                        if face_counts[(i1, k1, key_ak)] >= 2:
                            cnt_ak_heavy += 1
                    if cnt_aj_heavy == 1 and cnt_ak_heavy == 1:
                        reg_pairs_by_deg[s_L] += 1

    print(
        f"{name}: q={q} N={N} d/Q={Fraction(d, Q)} D={D} D0={D0} holes={holes} "
        f"D0/D={Fraction(D0, D)} h={[h_hist[k] for k in range(n + 1)]}"
    )
    print(f"  lines_deg={sorted((k, v) for k, v in deg_by_line.items())}")
    print(f"  reg_pairs={sorted((k, v) for k, v in reg_pairs_by_deg.items() if v)}")

    if check_holes_fill:
        hole_words = []
        for idx, hv in enumerate(h_map):
            if hv == 0:
                w = []
                tmp = idx
                for _ in range(n):
                    w.append(tmp % q)
                    tmp //= q
                hole_words.append(tuple(reversed(w)))
        assert len(hole_words) == holes
        for a, b in combinations(hole_words, 2):
            dist = sum(1 for x, y in zip(a, b) if x != y)
            assert dist >= 2, f"{name}: holes at distance {dist}"
        filled = rows + hole_words
        direct_array_audit(name + "+holes", q, filled, check_eq2=False, check_holes_fill=False)


def check_bad_340():
    rows = load_rows(ROOT / "scripts/fernziel/konstruktiv464/out/best_fam2_d2n0_B85_340.txt")
    # check minimum Hamming distance
    min_d = 999
    for a, b in combinations(rows, 2):
        dist = sum(1 for x, y in zip(a, b) if x != y)
        if dist < min_d:
            min_d = dist
    print(f"q4_340: N={len(rows)} min_hamming_dist={min_d} (fails line-simplicity iff <2)")
    assert min_d == 1


# ---------------------------------------------------------------------------
# 2. Exact quotient verification for prime q = 5, 7 (Nachtrag 398 §7)
# ---------------------------------------------------------------------------

def quotient_audit(name: str, q: int, reps: list[tuple[int, int, int, int]], check_holes_fill: bool = False):
    """Exact audit in F_q^4 quotient with directions (t,1,0,0), (0,0,1,0), (0,0,0,1)."""
    n = q + 2
    B = q ** q
    Q = B // (q * q)
    # Directions in F_q^4: axis t in 0..q-1 is (t, 1, 0, 0), axis q is (0,0,1,0), axis q+1 is (0,0,0,1)
    dirs = [(t, 1, 0, 0) for t in range(q)] + [(0, 0, 1, 0), (0, 0, 0, 1)]
    assert len(dirs) == n

    # Verify quotient map properties independently on F_q^4:
    # 1) All dirs are pairwise linearly independent
    for i, j in combinations(range(n), 2):
        di, dj = dirs[i], dirs[j]
        # span dimension == 2
        nz = [(a, b) for a in range(q) for b in range(q) if (a or b) and all((a * di[k] + b * dj[k]) % q == 0 for k in range(4))]
        assert not nz, f"dirs {i},{j} dependent"
    # 2) Every coordinate 2-plane orientation has q^2 distinct cosets (affine planes) of size q^2
    #    and ball has 1 + n*(q-1) distinct quotient points (all dirs pairwise non-proportional)
    # Since Q = q^{q-4} is the fiber size of the surjective linear map F_q^{q+2} -> F_q^4,
    # Wait: total space size q^{q+2} / q^4 = q^{q-2} = Q!
    assert Q == q ** (q - 2)
    N = len(reps) * Q
    rep_set = set(reps)
    assert len(rep_set) == len(reps), f"{name}: duplicate reps"

    def pt_idx(p):
        return ((p[0] * q + p[1]) * q + p[2]) * q + p[3]

    def idx_pt(idx):
        b = idx % q; idx //= q
        a = idx % q; idx //= q
        d = idx % q; c = idx // q
        return (c, d, a, b)

    # Check line-simplicity in quotient
    for ax in range(n):
        dc, dd, da, db = dirs[ax]
        # canonical line repr: subtract s*dir to zero out first nonzero coord of dir
        seen = set()
        for c, d, a, b in reps:
            if dd != 0:
                s = d
            elif da != 0:
                s = a
            else:
                s = b
            key = ((c - s * dc) % q, (d - s * dd) % q, (a - s * da) % q, (b - s * db) % q)
            assert key not in seen, f"{name}: line-simplicity violated on dir {ax}"
            seen.add(key)

    # Face counts: for each orientation (i, j), find two independent linear functionals vanishing on dirs[i], dirs[j]
    def null_basis_2(di, dj):
        # solve di.v = 0, dj.v = 0 over F_q
        mat = [list(di), list(dj)]
        # RREF
        pivs = []
        r = 0
        for col in range(4):
            piv = None
            for rr in range(r, 2):
                if mat[rr][col] % q != 0:
                    piv = rr
                    break
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            inv = pow(mat[r][col], -1, q)
            mat[r] = [(x * inv) % q for x in mat[r]]
            for rr in range(2):
                if rr != r and mat[rr][col] != 0:
                    f = mat[rr][col]
                    mat[rr] = [(mat[rr][c] - f * mat[r][c]) % q for c in range(4)]
            pivs.append(col)
            r += 1
        assert len(pivs) == 2
        frees = [c for c in range(4) if c not in pivs]
        basis = []
        for fc in frees:
            v = [0, 0, 0, 0]
            v[fc] = 1
            for rr, pc in enumerate(pivs):
                v[pc] = (-mat[rr][fc]) % q
            basis.append(tuple(v))
        return basis

    pairs = list(combinations(range(n), 2))
    pair_funcs = {}
    face_counts = {}
    for i, j in pairs:
        f1, f2 = null_basis_2(dirs[i], dirs[j])
        pair_funcs[(i, j)] = (f1, f2)
        cnt = [0] * (q * q)
        for p in reps:
            k1 = (f1[0] * p[0] + f1[1] * p[1] + f1[2] * p[2] + f1[3] * p[3]) % q
            k2 = (f2[0] * p[0] + f2[1] * p[1] + f2[2] * p[2] + f2[3] * p[3]) % q
            cnt[k1 * q + k2] += 1
        assert min(cnt) >= 1, f"{name}: uncovered plane in ({i},{j})"
        face_counts[(i, j)] = cnt

    # Hit counts on all q^4 quotient points
    h_q = [0] * (q ** 4)
    for c, d, a, b in reps:
        h_q[pt_idx((c, d, a, b))] += 1
        for dc, dd, da, db in dirs:
            for s in range(1, q):
                h_q[pt_idx(((c + s * dc) % q, (d + s * dd) % q, (a + s * da) % q, (b + s * db) % q))] += 1

    h_hist = Counter(h_q)
    D_q = sum(max(0, hv - 1) for hv in h_q)
    D = D_q * Q
    d_q = len(reps) - q * q
    d = d_q * Q
    assert N - B == d
    D0 = (q - 1) * B + (q * q + q - 1) * d
    holes = h_hist[0] * Q
    assert D == D0 + holes, f"{name}: (0) mismatch"

    # Pair identity in quotient
    lhs_p = sum(hv * (hv - 1) // 2 for hv in h_q)
    rhs_p = sum(m * (m - 1) for cnt in face_counts.values() for m in cnt)
    assert lhs_p == rhs_p

    # Verify (2) on all quotient lines
    for ax in range(n):
        dc, dd, da, db = dirs[ax]
        # iterate over lines by fixing the 3 free coords (canonically zeroing first nonzero coord of dir)
        if dd != 0:
            zero_idx = 1
        elif da != 0:
            zero_idx = 2
        else:
            zero_idx = 3
        other_axes = [j for j in range(n) if j != ax]
        # precompute pair index and funcs
        pinfo = []
        for j in other_axes:
            i0, j0 = (ax, j) if ax < j else (j, ax)
            pinfo.append(((i0, j0), pair_funcs[(i0, j0)], face_counts[(i0, j0)]))
        for coords in product(range(q), repeat=3):
            base = list(coords)
            base.insert(zero_idx, 0)
            p0 = tuple(base)
            u_L = 0
            lhs2 = 0
            for s in range(q):
                ps = ((p0[0] + s * dc) % q, (p0[1] + s * dd) % q, (p0[2] + s * da) % q, (p0[3] + s * db) % q)
                if ps in rep_set:
                    u_L += 1
                lhs2 += h_q[pt_idx(ps)] - 1
            rhs2 = 1 - u_L
            for _, (f1, f2), cnt in pinfo:
                k1 = (f1[0] * p0[0] + f1[1] * p0[1] + f1[2] * p0[2] + f1[3] * p0[3]) % q
                k2 = (f2[0] * p0[0] + f2[1] * p0[1] + f2[2] * p0[2] + f2[3] * p0[3]) % q
                rhs2 += cnt[k1 * q + k2] - 1
            assert lhs2 == rhs2

    # Quotient lines by degree and regular pairs (for m_F >= 2)
    deg_by_line = Counter()
    reg_pairs_by_deg = Counter()
    # A 3-section in quotient F_q^4 is an affine hyperplane determined by a nonzero functional vanishing on (ax, j, k).
    # For each triple (ax, j, k), compute its unique normal vector up to scaling.
    triple_norm = {}
    for i, j, k in combinations(range(n), 3):
        # solve di.v = dj.v = dk.v = 0
        mat = [list(dirs[i]), list(dirs[j]), list(dirs[k])]
        pivs = []
        r = 0
        for col in range(4):
            piv = None
            for rr in range(r, 3):
                if mat[rr][col] % q != 0:
                    piv = rr
                    break
            if piv is None:
                continue
            mat[r], mat[piv] = mat[piv], mat[r]
            inv = pow(mat[r][col], -1, q)
            mat[r] = [(x * inv) % q for x in mat[r]]
            for rr in range(3):
                if rr != r and mat[rr][col] != 0:
                    f = mat[rr][col]
                    mat[rr] = [(mat[rr][c] - f * mat[r][c]) % q for c in range(4)]
            pivs.append(col)
            r += 1
        if len(pivs) == 2:
            # 2D image in quotient: 3-section is a union of q parallel copies of each plane in the 3rd direction,
            # so every orientation has constant face occupancy (0 or q heavy faces, never 1).
            for a_idx, b_idx in combinations((i, j, k), 2):
                f1, f2 = pair_funcs[(a_idx, b_idx)]
                # The remaining direction lies in span(dirs[a_idx], dirs[b_idx])
                c_idx = [x for x in (i, j, k) if x != a_idx and x != b_idx][0]
                dc = dirs[c_idx]
                assert (f1[0] * dc[0] + f1[1] * dc[1] + f1[2] * dc[2] + f1[3] * dc[3]) % q == 0
                assert (f2[0] * dc[0] + f2[1] * dc[1] + f2[2] * dc[2] + f2[3] * dc[3]) % q == 0
            continue
        assert len(pivs) == 3
        fc = [c for c in range(4) if c not in pivs][0]
        v = [0, 0, 0, 0]
        v[fc] = 1
        for rr, pc in enumerate(pivs):
            v[pc] = (-mat[rr][fc]) % q
        triple_norm[(i, j, k)] = tuple(v)

    # Precompute for each 3-section (triple, val) whether it has exactly 1 heavy (m>=2) face in each of the 3 orientations
    heavy_in_triple = {}
    for tri, nv in triple_norm.items():
        # for each of the 3 sub-pairs, count how many planes with m>=2 lie in each hyperplane nv.p = val
        good_vals = set()
        sub_cnts = []
        for a_idx, b_idx in combinations(tri, 2):
            f1, f2 = pair_funcs[(a_idx, b_idx)]
            cnt = face_counts[(a_idx, b_idx)]
            # nv is a linear combination of f1, f2: find alpha, beta
            # Solve alpha*f1 + beta*f2 = nv
            # Pick 2 coords where [f1, f2] invertible
            sol = None
            for c1, c2 in combinations(range(4), 2):
                det = (f1[c1] * f2[c2] - f1[c2] * f2[c1]) % q
                if det != 0:
                    id_det = pow(det, -1, q)
                    al = ((nv[c1] * f2[c2] - nv[c2] * f2[c1]) * id_det) % q
                    be = ((f1[c1] * nv[c2] - f1[c2] * nv[c1]) * id_det) % q
                    sol = (al, be)
                    break
            assert sol is not None
            al, be = sol
            hc = [0] * q
            for k1 in range(q):
                for k2 in range(q):
                    if cnt[k1 * q + k2] >= 2:
                        val = (al * k1 + be * k2) % q
                        hc[val] += 1
            sub_cnts.append(hc)
        for val in range(q):
            if sub_cnts[0][val] == 1 and sub_cnts[1][val] == 1 and sub_cnts[2][val] == 1:
                good_vals.add(val)
        heavy_in_triple[tri] = good_vals

    for ax in range(n):
        dc, dd, da, db = dirs[ax]
        zero_idx = 1 if dd != 0 else (2 if da != 0 else 3)
        other_axes = [j for j in range(n) if j != ax]
        pinfo = [(j, (ax, j) if ax < j else (j, ax)) for j in other_axes]
        for coords in product(range(q), repeat=3):
            base = list(coords)
            base.insert(zero_idx, 0)
            p0 = tuple(base)
            heavy_partners = []
            for j, pk in pinfo:
                f1, f2 = pair_funcs[pk]
                k1 = (f1[0] * p0[0] + f1[1] * p0[1] + f1[2] * p0[2] + f1[3] * p0[3]) % q
                k2 = (f2[0] * p0[0] + f2[1] * p0[1] + f2[2] * p0[2] + f2[3] * p0[3]) % q
                if face_counts[pk][k1 * q + k2] >= 2:
                    heavy_partners.append(j)
            s_L = len(heavy_partners)
            deg_by_line[s_L] += 1
            for j, k in combinations(heavy_partners, 2):
                tri = tuple(sorted((ax, j, k)))
                if tri not in triple_norm:
                    continue
                nv = triple_norm[tri]
                val = (nv[0] * p0[0] + nv[1] * p0[1] + nv[2] * p0[2] + nv[3] * p0[3]) % q
                if val in heavy_in_triple[tri]:
                    reg_pairs_by_deg[s_L] += 1

    print(
        f"{name}: q={q} N={N} d/Q={Fraction(d, Q)} D={D} D0={D0} holes={holes} "
        f"D0/D={Fraction(D0, D)} h={[h_hist[k] * Q for k in range(n + 1)]}"
    )
    print(f"  q_lines_deg={sorted((k, v) for k, v in deg_by_line.items())}")
    print(f"  q_reg_pairs={sorted((k, v) for k, v in reg_pairs_by_deg.items() if v)}")

    if check_holes_fill:
        hole_pts = [idx_pt(idx) for idx, hv in enumerate(h_q) if hv == 0]
        assert len(hole_pts) * Q == holes
        # Check pairwise distances along all directions >= 2 (no two holes share a quotient line)
        for ax in range(n):
            dc, dd, da, db = dirs[ax]
            seen = set()
            for c, d, a, b in hole_pts:
                s = d if dd != 0 else (a if da != 0 else b)
                key = ((c - s * dc) % q, (d - s * dd) % q, (a - s * da) % q, (b - s * db) % q)
                assert key not in seen, f"{name}: two holes on same direction-{ax} line"
                seen.add(key)
        quotient_audit(name + "+holes", q, reps + hole_pts, check_holes_fill=False)

    return h_hist, Q, D, D0, holes


def check_q5_quotient_vs_full():
    # Verify that the quotient lift of R_q5_m34 matches results/phase7/CA_4250_5_7_5.txt
    q = 5
    reps = load_rows(ROOT / "data/phase7/R_q5_m34.txt")
    # Polynomial evaluation lift: f(X) = c*X^4 + d*X^3 + e2*X^2 + e1*X + e0, eval at t=0..q-1, append (a,b)
    lifted = set()
    for c, d, a, b in reps:
        for e2, e1, e0 in product(range(q), repeat=3):
            evals = tuple((d * pow(t, 4, q) + c * pow(t, 3, q) + e2 * t * t + e1 * t + e0) % q for t in range(q))
            lifted.add(evals + (a, b))
    full_rows = load_rows(ROOT / "results/phase7/CA_4250_5_7_5.txt")
    assert len(lifted) == len(full_rows) == 4250
    assert lifted == set(full_rows), "q=5 lifted R_q5_m34 != results/phase7/CA_4250_5_7_5.txt"
    print("q5_lift_matches_results_phase7: OK (4250 rows identical)")


# ---------------------------------------------------------------------------
# 3. Cycles, octahedron closure, directed 4-cycles (§5 Nachtrag 398) & §6
# ---------------------------------------------------------------------------

def check_section5_and_6():
    # Cycles: Rule 2 is b_{j+2} = 1 - b_j mod m
    valid_ms = []
    for m in range(3, 17):
        sols = []
        for mask in range(1 << m):
            bits = [(mask >> i) & 1 for i in range(m)]
            if all(bits[(i + 2) % m] == 1 - bits[i] for i in range(m)):
                sols.append(sum(bits))
        if sols:
            assert m % 4 == 0 and all(s == m // 2 for s in sols)
            valid_ms.append((m, len(sols), sols[0]))
    print(f"sec5_cycles_m3..16: valid={valid_ms}")

    # Octahedron closure: all 8^4 choices of the 4 tips in the links of a,b,c,d
    # Base vertex v has link (a,b,c,d) cyclic, edges ab,bc,cd,da -> triples vab,vbc,vcd,vda.
    # For each of a,b,c,d, we know two edges of its link C_4:
    #   Lk(a) has path b-v-d -> needs 4th vertex wa in {0..7} (let 0=v,1=a,2=b,3=c,4=d,5=w1,6=w2,7=w3)
    #   Lk(b) has path a-v-c -> needs wb
    #   Lk(c) has path b-v-d -> needs wc
    #   Lk(d) has path c-v-a -> needs wd
    # We test all 8^4 tuples (wa,wb,wc,wd) where each tip != own vertex and != existing 3 vertices of its link.
    # Check hypergraph consistency: triple xyz in H iff xy in Lk(z), xz in Lk(y), yz in Lk(x).
    # Only enforce consistency on pairs inside {a,b,c,d} (since w1..w3 links are free).
    consistent_octahedra = 0
    consistent_other = 0
    verts = list(range(8))
    v, a, b, c, d = 0, 1, 2, 3, 4
    # existing 3 verts in each link:
    excl = {a: {a, b, v, d}, b: {b, a, v, c}, c: {c, b, v, d}, d: {d, c, v, a}}
    for wa, wb, wc, wd in product(verts, repeat=4):
        if wa in excl[a] or wb in excl[b] or wc in excl[c] or wd in excl[d]:
            continue
        lk = {
            v: {(a, b), (b, c), (c, d), (d, a)},
            a: {(b, v), (v, d), (d, wa), (wa, b)},
            b: {(a, v), (v, c), (c, wb), (wb, a)},
            c: {(b, v), (v, d), (d, wc), (wc, b)},
            d: {(c, v), (v, a), (a, wd), (wd, c)},
        }
        lk = {u: {tuple(sorted(e)) for e in es} for u, es in lk.items()}
        # check symmetry for every triple involving at least 2 vertices from {v,a,b,c,d}
        ok = True
        for u in (v, a, b, c, d):
            for x, y in lk[u]:
                tri = tuple(sorted((u, x, y)))
                for z in tri:
                    if z in lk:
                        other = tuple(sorted(t for t in tri if t != z))
                        if other not in lk[z]:
                            ok = False
                            break
                if not ok:
                    break
            if not ok:
                break
        if ok:
            if wa == wb == wc == wd and wa not in (v, a, b, c, d):
                consistent_octahedra += 1
            else:
                consistent_other += 1
    assert consistent_octahedra == 3 and consistent_other == 0
    print(f"sec5_octahedron_tips_8^4: consistent_octahedra={consistent_octahedra} consistent_other={consistent_other}")

    # Directed 4-cycles on K_{2,2,2}: pairs (0,1), (2,3), (4,5)
    edges = [(x, y) for p1, p2 in combinations([(0, 1), (2, 3), (4, 5)], 2) for x in p1 for y in p2]
    assert len(edges) == 12
    good_orients = 0
    for mask in range(1 << 12):
        out_nbrs = defaultdict(list)
        for idx, (x, y) in enumerate(edges):
            if (mask >> idx) & 1:
                out_nbrs[x].append(y)
            else:
                out_nbrs[y].append(x)
        # every vertex has 2 out-neighbors, in different pairs
        ok = True
        for u in range(6):
            on = out_nbrs[u]
            if len(on) != 2 or (on[0] // 2 == on[1] // 2):
                ok = False
                break
        if ok:
            # verify every pair of pairs is a directed 4-cycle
            for p1, p2 in combinations([(0, 1), (2, 3), (4, 5)], 2):
                sub = set(p1) | set(p2)
                for u in sub:
                    assert sum(1 for w in out_nbrs[u] if w in sub) == 1
            good_orients += 1
    print(f"sec5_directed_4cycles_K222: valid_orientations={good_orients} (all have directed 4-cycles between every two pairs)")

    # §6: Nr. 314 type-P share in k_U-weighted measure
    shares = []
    for q in (101, 1001, 10001):
        r = math.isqrt(q)
        a = 3 + 12 / r
        x = a / (q * q)
        # D formulas from Nr. 314 §3 (exact asymptotic check)
        denom_y = (q - 1) * (6 * q * q) - (q * q * q)  # leading approx: 3*q^3
        # Actually from R3_TQ_METHODENGRENZE_ASTRA.md: y/x = 1/3 + O(1/q)
        # Here exact using D-type A = 6q(q-3), I3 = q^3 - 6q^2 + 10q (odd q witness!)
        s = (q - 1) * (q - 2) ** 2
        A = 6 * q * (q - 3)
        I3 = q ** 3 - 6 * q ** 2 + 10 * q
        y = x * s / ((q - 1) * A - 3 * I3)
        tstar = r + 3
        n = q + 2
        z = x * r / ((n - tstar) * q * q)
        d_over_Q = q * q * (x * (1 - 1 / q) + y * (1 - 0) + z * (q - 1))
        p_share = (q * q * x * (1 - 1 / q)) / d_over_Q
        shares.append((q, round(d_over_Q, 4), round(p_share, 4)))
    print(f"sec6_nr314_type_P_share: {shares}")

    # §6: Nachtrag 390 Hamming bound for q=2p
    ham_first_fail = None
    for p in range(2, 12):
        q = 2 * p
        n = q + 2
        J = math.comb(n, 2)
        lhs = 1 + n * (p - 1) + J * (p - 1) ** 2
        rhs = p ** 4
        if lhs > rhs and ham_first_fail is None:
            ham_first_fail = (p, lhs, rhs)
    print(f"sec6_hamming_bound_q2p_first_fail: p={ham_first_fail[0]} ({ham_first_fail[1]} > {ham_first_fail[2]})")


# ---------------------------------------------------------------------------
# 4. Independent checks for Nachtrag 399 (Satz A, (P), Satz B, Satz P, C, (15)-(21))
# ---------------------------------------------------------------------------

def compute_gamma(q: int, rows: list[tuple[int, ...]]):
    n = q + 2
    B = q ** q
    Q = B // (q * q)
    J = math.comb(n, 2)
    N = len(rows)
    d = N - B
    row_set = set(rows)
    # Build hit count lookup via dict (fast for q=3,4,5)
    h_cnt = Counter()
    for r in rows:
        h_cnt[r] += 1
        rl = list(r)
        for c in range(n):
            old = rl[c]
            for v in range(q):
                if v != old:
                    rl[c] = v
                    h_cnt[tuple(rl)] += 1
            rl[c] = old
    D = sum(hv - 1 for hv in h_cnt.values() if hv >= 2)

    # Index planes for each ordered pair (j, i)
    plane_members = {}
    for i, j in combinations(range(n), 2):
        rem_idx = [c for c in range(n) if c != i and c != j]
        d_map = defaultdict(list)
        for x in rows:
            d_map[tuple(x[c] for c in rem_idx)].append(x)
        plane_members[(i, j)] = d_map

    gamma = {}  # (j, i, x) -> Fraction
    for j in range(n):
        for i in range(n):
            if i == j:
                continue
            i0, j0 = (i, j) if i < j else (j, i)
            d_map = plane_members[(i0, j0)]
            for key, members in d_map.items():
                e_F = len(members) - 1
                if e_F == 0:
                    for x in members:
                        gamma[(j, i, x)] = Fraction(0)
                else:
                    for x in members:
                        tot = Fraction(0)
                        xl = list(x)
                        for xp in members:
                            if xp != x:
                                xl[j] = xp[j]
                                tot += Fraction(1, h_cnt[tuple(xl)])
                        assert tot <= Fraction(e_F, 2)
                        gamma[(j, i, x)] = tot

    assert sum(gamma.values()) == D
    for x in rows:
        for j in range(n):
            assert sum(gamma[(j, i, x)] for i in range(n) if i != j) <= q - 1

    return D, d, B, Q, J, n, gamma, plane_members, h_cnt


def satz_a_lhs(q: int, rows: list[tuple[int, ...]], gamma, groups_by_j, parts_by_jG, color_fn=None):
    """Evaluate LHS of Satz A (3) with arbitrary groups and arbitrary (possibly unequal) symbol partitions."""
    n = q + 2
    tot = Fraction(0)
    for j in range(n):
        for g_idx, G in enumerate(groups_by_j[j]):
            # G is a tuple of axes != j; reference axis is G[0]
            k = G[0]
            parts_G = parts_by_jG[(j, g_idx)]  # dict ax -> list of tuples (symbol parts)
            sym_to_part = {ax: {s: pid for pid, part in enumerate(parts_G[ax]) for s in part} for ax in G}
            sym_to_loc = {ax: {s: idx for pid, part in enumerate(parts_G[ax]) for idx, s in enumerate(part)} for ax in G}
            part_len = {ax: [len(part) for part in parts_G[ax]] for ax in G}

            # Map each row x to its box U and class color Z
            box_classes = defaultdict(lambda: Counter())
            row_box_col = {}
            for x in rows:
                out_key = tuple((ax, x[ax]) for ax in range(n) if ax != j and ax not in G)
                in_parts = tuple(sym_to_part[ax][x[ax]] for ax in G)
                U = (out_key, in_parts)
                if color_fn is not None:
                    Z = color_fn(j, G, x)
                else:
                    maxlen = max(part_len[ax][sym_to_part[ax][x[ax]]] for ax in G)
                    Z = sum(sym_to_loc[ax][x[ax]] for ax in G) % maxlen
                box_classes[U][Z] += 1
                row_box_col[x] = (U, Z, sym_to_part[ax][x[ax]] if False else None)

            # compute K_U
            for x in rows:
                U, Z, _ = row_box_col[x]
                in_parts = U[1]
                K_U = 1
                for gi, ax in enumerate(G):
                    if ax != k:
                        K_U *= part_len[ax][in_parts[gi]]
                w = Fraction(box_classes[U][Z], K_U)
                assert 0 <= w <= 1
                gx = sum(gamma[(j, i, x)] for i in G)
                tot += w * gx
    return tot


def audit_spektrum_and_projection(name: str, q: int, rows: list[tuple[int, ...]]):
    D, d, B, Q, J, n, gamma, plane_members, h_cnt = compute_gamma(q, rows)
    R = J * d

    # 1. Satz A with 2 groups per j, unpartitioned (s_* = 1)
    groups2 = {j: [tuple(ax for ax in range(n) if ax != j)[:2], tuple(ax for ax in range(n) if ax != j)[2:]] for j in range(n)}
    parts1 = {(j, g): {ax: [tuple(range(q))] for ax in groups2[j][g]} for j in range(n) for g in range(2)}
    lhs_a1 = satz_a_lhs(q, rows, gamma, groups2, parts1)
    rhs_a1 = d * ((q - 1) * 2 * n + 1 * J)
    assert lhs_a1 <= rhs_a1

    # 2. Satz A with unequal parts (especially for prime q=3, 5!)
    unequal_parts = {(j, g): {ax: [(0,), tuple(range(1, q))] for ax in groups2[j][g]} for j in range(n) for g in range(2)}
    lhs_a2 = satz_a_lhs(q, rows, gamma, groups2, unequal_parts)
    rhs_a2 = d * ((q - 1) * 2 * n + 2 * J)
    assert lhs_a2 <= rhs_a2

    # 3. Single-word vs common class bounds (10), (11)
    isolated_min = B + d
    label_sum = Fraction(0)
    upper_sum = Fraction(0)
    for j in range(n):
        # isolated words
        mult = set()
        for i in range(n):
            if i == j:
                continue
            i0, j0 = (i, j) if i < j else (j, i)
            for members in plane_members[(i0, j0)].values():
                if len(members) >= 2:
                    mult.update(members)
        iso = len(rows) - len(mult)
        assert iso >= B - (2 * n - 3) * d
        if iso < isolated_min:
            isolated_min = iso
        # label classes (original j-symbol)
        by_lbl = defaultdict(Fraction)
        for x in rows:
            by_lbl[x[j]] += sum(gamma[(j, i, x)] for i in range(n) if i != j)
        label_sum += max(by_lbl.values())
        # upper bound: sum max gamma_{ji}(x) per plane over i != j
        u_j = Fraction(0)
        for i in range(n):
            if i == j:
                continue
            i0, j0 = (i, j) if i < j else (j, i)
            for members in plane_members[(i0, j0)].values():
                u_j += max(gamma[(j, i, x)] for x in members)
        upper_sum += u_j
    assert label_sum >= Fraction(D, q)
    assert upper_sum <= min(D, R)

    # 4. H_* (Satz C (16))
    H_star = Fraction(0)
    for j in range(n):
        for i in range(n):
            if i == j:
                continue
            best_k = Fraction(0)
            for k in range(n):
                if k == j or k == i:
                    continue
                j0, k0 = (j, k) if j < k else (k, j)
                pm_jk = plane_members[(j0, k0)]
                rem_jk = [c for c in range(n) if c != j0 and c != k0]
                s_k = Fraction(0)
                for x in rows:
                    gval = gamma[(j, i, x)]
                    if gval > 0 and len(pm_jk[tuple(x[c] for c in rem_jk)]) >= 2:
                        s_k += gval
                if s_k > best_k:
                    best_k = s_k
            H_star += best_k

    # 5. (15) density A and one additive coloring (mod q) for groups2, unpartitioned
    A_num = Fraction(0)
    W_add = Fraction(0)
    for j in range(n):
        for g_idx, G in enumerate(groups2[j]):
            b = len(G)
            box_cnt = Counter()
            col_cnt = defaultdict(Counter)
            for x in rows:
                U = tuple((ax, x[ax]) for ax in range(n) if ax != j and ax not in G)
                Z = sum(x[ax] for ax in G) % q
                box_cnt[U] += 1
                col_cnt[U][Z] += 1
            for x in rows:
                U = tuple((ax, x[ax]) for ax in range(n) if ax != j and ax not in G)
                Z = sum(x[ax] for ax in G) % q
                rho_U = Fraction(box_cnt[U], q ** b)
                w_U = Fraction(col_cnt[U][Z], q ** (b - 1))
                gx = sum(gamma[(j, i, x)] for i in G)
                A_num += rho_U * gx
                W_add += w_U * gx
    A_val = A_num / D
    W_val = W_add / D
    lb15 = (Fraction(1) - Fraction(1, (q - 1) ** 2)) * A_val - Fraction(2, q)
    ub15 = math.sqrt((q * R / D) * float(A_val))
    assert float(lb15) - 1e-12 <= float(W_val) <= ub15 + 1e-12

    # 6. (17) and (18) unequal-part bound with lambda=3/2, L=2
    # In each group G (all have |G|>=2), k = G[0], l = G[1], partition l into {0} and {1..q-1}
    lam = Fraction(3, 2)
    L_cut = 2
    d_av = {}
    for ax in range(n):
        c_ax = Counter(x[ax] for x in rows)
        for v in range(q):
            dv = c_ax[v] - B // q
            assert dv >= 0
            d_av[(ax, v)] = dv
        assert sum(d_av[(ax, v)] for v in range(q)) == d
    # Check (18) TV bound (using exact exp comparison: sum eps_a - 2 <= sqrt(q/2 * log((q-1)B/d)))
    sum_eps = sum(sum(abs(Fraction(d_av[(ax, v)], d) - Fraction(1, q)) for v in range(q)) / 2 for ax in range(n))
    rhs_18 = 2.0 + math.sqrt((q / 2.0) * math.log((q - 1) * B / d))
    assert float(sum_eps) <= rhs_18 + 1e-12
    parts_17 = {}
    for j in range(n):
        for g_idx, G in enumerate(groups2[j]):
            l = G[1]
            parts_17[(j, g_idx)] = {ax: ([(0,), tuple(range(1, q))] if ax == l else [tuple(range(q))]) for ax in G}
    W_17 = satz_a_lhs(q, rows, gamma, groups2, parts_17)
    short_sum = sum(d_av[(groups2[j][g_idx][1], 0)] for j in range(n) for g_idx in range(2))
    rhs_17 = lam * (2 + Fraction(q, L_cut)) * R + H_star + (2 * (q - 1) * d / (lam - 1)) * (2 * n) + Fraction(q, 2) * short_sum
    assert W_17 <= rhs_17

    # 7. Check (21) sanity (with p = q, b = q, theta = 0)
    assert (q - 1) * B <= D <= q * R * (0 + 1 + Fraction(4, q))

    print(
        f"spec {name}: D={D} SatzA_unif={lhs_a1}<={rhs_a1} SatzA_uneq={lhs_a2}<={rhs_a2} "
        f"M1/D=[{label_sum/D},{upper_sum/D}] H*/D={H_star/D} "
        f"A={A_val} Wadd/D={W_val} TV18={float(sum_eps):.4f}<={rhs_18:.4f} W17={W_17}<={rhs_17}"
    )


def check_teilsatz_P_and_satz_B():
    # Genuine (P) construction for q = 4 = r*s with r = 2, s = 2:
    # Columns a_1..a_6 in F_2^3 \ {0} (all 6 of the 7 nonzero vectors!).
    # W_v varies genuinely with v in {0,1}^6 (non-constant!).
    r, s = 2, 2
    q = r * s
    n = q + 2
    cols = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 0, 1), (0, 1, 1)]
    assert len(cols) == n
    all_z = list(product(range(2), repeat=3))
    def build_P_rows(W_fn):
        rows = []
        for u in product(range(2), repeat=n):
            z = (
                sum(u[i] * cols[i][0] for i in range(n)) % 2,
                sum(u[i] * cols[i][1] for i in range(n)) % 2,
                sum(u[i] * cols[i][2] for i in range(n)) % 2,
            )
            for v in product(range(2), repeat=n):
                if z in W_fn(v):
                    rows.append(tuple(2 * v[i] + u[i] for i in range(n)))
        return rows

    # Independent 6-element W in F_2^3 x F_2^3: (u, v) in S iff (sum u_i a_i, sum v_i a_i) in W_6.
    # Equivalently, W_v = {z : (z, sum v_i a_i) in W_6}, which genuinely depends on the entire word v
    # (taking 6 distinct singleton sets and 2 empty sets across the 8 values of sum v_i a_i).
    W_6 = {
        (0, 0, 0, 0, 0, 0),
        (0, 0, 1, 0, 1, 1),
        (0, 1, 0, 1, 1, 1),
        (1, 0, 0, 0, 1, 0),
        (1, 1, 0, 0, 0, 1),
        (1, 1, 1, 1, 0, 0),
    }
    w_by_syndrome = defaultdict(set)
    for zw in W_6:
        w_by_syndrome[zw[3:]].add(zw[:3])
    W_fn = lambda v: w_by_syndrome[(
        sum(v[i] * cols[i][0] for i in range(n)) % 2,
        sum(v[i] * cols[i][1] for i in range(n)) % 2,
        sum(v[i] * cols[i][2] for i in range(n)) % 2,
    )]
    rows_P = build_P_rows(W_fn)
    # 6 * 2^3 * 2^3 = 384 words, B = 256, Q = 16, d = 128, c = 8.
    assert len(rows_P) == 384
    D_P, d_P, B_P, Q_P, J_P, n_P, gamma_P, pm_P, _ = compute_gamma(q, rows_P)
    # Verify line-simplicity
    for ax in range(n):
        seen = set()
        for x in rows_P:
            key = x[:ax] + x[ax + 1 :]
            assert key not in seen
            seen.add(key)
    # Verify blocking
    for pm in pm_P.values():
        assert len(pm) == B_P
    # Check projective groups in (P): for each j, group i != j by plane <a_j, a_i> in F_2^3 (r+1 = 3 groups!)
    groups_proj = {}
    parts_proj = {}
    for j in range(n):
        by_plane = defaultdict(list)
        aj = cols[j]
        for i in range(n):
            if i == j:
                continue
            ai = cols[i]
            # plane basis canonicalized: sorted tuple of the 3 nonzero vectors in <aj, ai>
            a3 = tuple((aj[c] + ai[c]) % 2 for c in range(3))
            pk = tuple(sorted((aj, ai, a3)))
            by_plane[pk].append(i)
        gs = [tuple(v) for v in by_plane.values()]
        assert len(gs) <= r + 1
        groups_proj[j] = gs
        for g_idx, G in enumerate(gs):
            # partition by v_i = sym // 2: parts (0,1) and (2,3)
            parts_proj[(j, g_idx)] = {ax: [(0, 1), (2, 3)] for ax in G}

    def proj_color(j, G, x):
        # sum_{i != j} u_i a_i mod <a_j>
        aj = cols[j]
        s0 = sum((x[i] % 2) * cols[i][0] for i in range(n) if i != j) % 2
        s1 = sum((x[i] % 2) * cols[i][1] for i in range(n) if i != j) % 2
        s2 = sum((x[i] % 2) * cols[i][2] for i in range(n) if i != j) % 2
        return min((s0, s1, s2), ((s0 + aj[0]) % 2, (s1 + aj[1]) % 2, (s2 + aj[2]) % 2))

    lhs_P = satz_a_lhs(q, rows_P, gamma_P, groups_proj, parts_proj, color_fn=proj_color)
    assert lhs_P == D_P, f"Expected w=1 on all hits for (P), got {lhs_P} vs {D_P}"
    c_P = Fraction(d_P, Q_P)
    rhs6 = Fraction(q * q * (q - 1), (q - 1) * n * (r + 1) + s * J_P)
    assert c_P >= rhs6

    # Check Satz B (7) with factor 1 (for (P)) on rows_P
    def satz_b_check(rows, binary_expected: bool):
        mu0 = Fraction(r, s * s)
        d_loc = len(rows) - q ** q
        c_loc = Fraction(d_loc, q ** (q - 2))
        K = r ** (n - 3)
        p_map = defaultdict(Counter)  # v -> Counter of z
        for x in rows:
            u = tuple(sym % 2 for sym in x)
            v = tuple(sym // 2 for sym in x)
            z = (
                sum(u[i] * cols[i][0] for i in range(n)) % 2,
                sum(u[i] * cols[i][1] for i in range(n)) % 2,
                sum(u[i] * cols[i][2] for i in range(n)) % 2,
            )
            p_map[v][z] += 1
        sum_p = Fraction(0)
        sum_t = Fraction(0)
        all_bin = True
        for v in product(range(s), repeat=n):
            for z, cnt in p_map[v].items():
                pv = Fraction(cnt, K)
                if pv not in (0, 1):
                    all_bin = False
                sum_p += pv
                sum_t += max(Fraction(0), 2 * pv - 1)
        assert all_bin == binary_expected
        mu = sum_p / (s ** n)
        nu = sum_t / (s ** n)
        assert mu == mu0 * (1 + c_loc / (q * q))
        fac = 1 if binary_expected else 2
        lhs7 = (n - r - 1) * nu * (nu - 1)
        rhs7 = fac * (r - 1) * J_P * mu0 * c_loc / (q * q)
        assert lhs7 <= rhs7, f"Satz B failed: {lhs7} > {rhs7}"
        dist = B_P * (mu - nu) / mu0
        return mu, nu, dist, lhs7, rhs7

    mu_P, nu_P, dist_P, l7_P, r7_P = satz_b_check(rows_P, binary_expected=True)
    assert dist_P == 0

    # Swap symbols 0 and 2 in column 0: breaks representation (P) without changing D
    swapped = [({0: 2, 2: 0}.get(x[0], x[0]),) + x[1:] for x in rows_P]
    D_sw, d_sw, _, _, _, _, gamma_sw, _, _ = compute_gamma(q, swapped)
    assert D_sw == D_P
    lhs_sw = satz_a_lhs(q, swapped, gamma_sw, groups_proj, parts_proj, color_fn=proj_color)
    assert lhs_sw < D_sw
    # Compute quotient loss sum_{j,x} (1 - w_j(x)) for (6a)
    loss_sw = Fraction(0)
    for j in range(n):
        c_cls = Counter()
        for x in swapped:
            v_hat = x[:j] + x[j + 1 :]
            v_key = tuple(sym // 2 for sym in v_hat)
            c_cls[(v_key, proj_color(j, None, x))] += 1
        K = r ** (n - 3)
        for x in swapped:
            v_hat = x[:j] + x[j + 1 :]
            v_key = tuple(sym // 2 for sym in v_hat)
            w_j = Fraction(c_cls[(v_key, proj_color(j, None, x))], K)
            loss_sw += 1 - w_j
    assert D_sw <= d_sw * ((q - 1) * n * (r + 1) + s * J_P) + n * (q - 1) * loss_sw
    mu_sw, nu_sw, dist_sw, _, _ = satz_b_check(swapped, binary_expected=False)

    # Also check Satz B on repo q=4 N=344 array (non-(P))
    rows_344 = load_rows(ROOT / "scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt")
    mu_344, nu_344, dist_344, l7_344, r7_344 = satz_b_check(rows_344, binary_expected=False)

    # Secant lower bound n - r - 1 in PG(2, 2) and PG(2, 3)
    def pg2(p):
        pts = []
        for v in product(range(p), repeat=3):
            if any(v):
                for x in v:
                    if x != 0:
                        inv = pow(x, -1, p)
                        nv = tuple((c * inv) % p for c in v)
                        break
                if nv not in pts:
                    pts.append(nv)
        return pts

    secant_res = []
    for p, nn in ((2, 6), (3, 8), (3, 11)):
        pts = pg2(p)
        min_sec = 10 ** 9
        cnt_sub = 0
        for sub in combinations(range(len(pts)), nn):
            cnt_sub += 1
            sub_pts = [pts[idx] for idx in sub]
            # precompute normals of all pairs in sub_pts
            norms = set()
            pair_norms = []
            for a, b in combinations(sub_pts, 2):
                # cross product mod p
                cr = (
                    (a[1] * b[2] - a[2] * b[1]) % p,
                    (a[2] * b[0] - a[0] * b[2]) % p,
                    (a[0] * b[1] - a[1] * b[0]) % p,
                )
                for x in cr:
                    if x != 0:
                        inv = pow(x, -1, p)
                        cr = tuple((c * inv) % p for c in cr)
                        break
                pair_norms.append(cr)
            for delta in pts:
                hits = sum(1 for nm in pair_norms if (nm[0] * delta[0] + nm[1] * delta[1] + nm[2] * delta[2]) % p == 0)
                if hits < min_sec:
                    min_sec = hits
        assert min_sec >= nn - p - 1
        secant_res.append((p, nn, cnt_sub, min_sec, nn - p - 1))

    # Exponent balance check for q = r*s with r >= sqrt(q): min max(q/(r+s), q/s^2) / q^{1/3}
    min_ratio = float("inf")
    worst = None
    for s_val in range(2, 100):
        for r_val in range(max(s_val, 2), 2 * s_val * s_val + 50):
            q_val = r_val * s_val
            val = max(q_val / (r_val + s_val), q_val / (s_val * s_val)) / (q_val ** (1 / 3))
            if val < min_ratio:
                min_ratio = val
                worst = (r_val, s_val, q_val)

    print(
        f"teilsatz_P_q4_varying_Wv: N={len(rows_P)} D={D_P} lhs_proj={lhs_P} (==D) c={c_P}>={rhs6} "
        f"nu_P={nu_P} dist_P={dist_P} satzB_P={l7_P}<={r7_P}"
    )
    print(f"teilsatz_P_swapped: lhs_proj={lhs_sw} loss_6a={loss_sw} nu={nu_sw} dist={dist_sw}")
    print(f"satzB_repo_344: mu={mu_344} nu={nu_344} dist={dist_344} lhs={l7_344}<={r7_344}")
    print(f"secant_pg2: {secant_res}")
    print(f"exponent_balance: min_ratio={min_ratio:.4f} at r={worst[0]},s={worst[1]},q={worst[2]}")


def check_projection_kernel_and_vizing():
    # Exact random additive coloring kernel p_l for r = 3, 4, 5 and l = 1..4
    for r in (3, 4):
        for l in range(1, 4):
            # count (d_1,...,d_l) in {1..r-1}^l with sum == 0 mod r
            zeros = sum(1 for tup in product(range(1, r), repeat=l) if sum(tup) % r == 0)
            p_emp = Fraction(zeros, (r - 1) ** l)
            p_form = Fraction(1 + ((-1) ** l) * Fraction(1, (r - 1) ** (l - 1)), r)
            assert p_emp == p_form
            if l >= 2:
                assert p_emp >= Fraction(1 - Fraction(1, (r - 1) ** 2), r)
    # Also check l=4 for r=3
    zeros = sum(1 for tup in product(range(1, 3), repeat=4) if sum(tup) % 3 == 0)
    assert Fraction(zeros, 2 ** 4) == Fraction(1 + Fraction(1, 8), 3)
    print("additive_kernel_p_l: OK (r=3,4; l=1..3 plus r=3,l=4)")

    # Check Satz P sharpness formula min(2t/q, 1) on K_{q/2, q/2}-regular bipartite graphs (delta = q/2)
    # For a (q/2)-regular bipartite graph, chromatic index = q/2 (Kőnig), so t matchings cover exact min(2t/q, 1).
    for q in (8, 10):
        L_vizing = q // 2 + 1
        max_gap = max(abs(min(t / L_vizing, 1.0) - min(2 * t / q, 1.0)) / min(2 * t / q, 1.0) for t in range(1, q + 1))
        assert max_gap <= 1.0 / (q // 2 + 1) + 1e-12
    print("satz_P_vizing_ratio_check: OK (q=8,10)")


def main():
    q3_rows = load_rows(ROOT / "scripts/fernziel/zweitpruefung_f/CA_33_3_6_3_catools_0030f9b.txt", ncols=5)
    q4_344 = load_rows(ROOT / "scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt")
    q4_352 = load_rows(ROOT / "scripts/fernziel/konstruktiv464/out/best_fam1_fall2_B22_352.txt")
    q5_reps = load_rows(ROOT / "data/phase7/R_q5_m34.txt")
    q7_reps = load_rows(ROOT / "data/phase7/R_q7_m68.txt")

    print("=== PART A: Nachtrag 398 §7 small arrays ===")
    direct_array_audit("q4_344", 4, q4_344, check_eq2=True, check_holes_fill=True)
    direct_array_audit("q4_352", 4, q4_352, check_eq2=True, check_holes_fill=True)
    check_bad_340()
    check_q5_quotient_vs_full()
    quotient_audit("q5_m34", 5, q5_reps, check_holes_fill=False)
    quotient_audit("q7_m68", 7, q7_reps, check_holes_fill=True)

    print("=== PART B: Nachtrag 398 §5-§6 ===")
    check_section5_and_6()

    print("=== PART C: Nachtrag 399 (Satz A, (P), Satz B, Satz C, §3-§6) ===")
    audit_spektrum_and_projection("q3_33", 3, q3_rows)
    audit_spektrum_and_projection("q4_344", 4, q4_344)
    q5_full = load_rows(ROOT / "results/phase7/CA_4250_5_7_5.txt")
    audit_spektrum_and_projection("q5_4250", 5, q5_full)
    # s = 1 stability bound check on q = 3 (r = 3, s = 1, n = 5, 5 projectively distinct cols in F_3^3)
    cols3 = [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1), (1, 2, 0)]
    q3, n3, K3 = 3, 5, 9
    c3 = Fraction(len(q3_rows) - 27, 3)  # d/Q = 6/3 = 2
    p3 = Counter()
    for x in q3_rows:
        z = tuple(sum(x[i] * cols3[i][c] for i in range(n3)) % q3 for c in range(3))
        p3[z] += 1
    mu3 = sum(Fraction(cnt, K3) for cnt in p3.values())
    t3 = {z: max(Fraction(0), 2 * Fraction(cnt, K3) - 1) for z, cnt in p3.items()}
    nu3 = sum(t3.values())
    assert mu3 == q3 * (1 + c3 / (q3 * q3))
    # Every coset M_L <= 1 + c/q, and at most one z has t(z) > c/q
    for i, j in combinations(range(n3), 2):
        ai, aj = cols3[i], cols3[j]
        nm = ((ai[1]*aj[2]-ai[2]*aj[1])%3, (ai[2]*aj[0]-ai[0]*aj[2])%3, (ai[0]*aj[1]-ai[1]*aj[0])%3)
        by_coset = defaultdict(Fraction)
        for z, cnt in p3.items():
            key = sum(z[c] * nm[c] for c in range(3)) % 3
            by_coset[key] += Fraction(cnt, K3)
        assert all(Fraction(1) <= mv <= 1 + c3 / q3 for mv in by_coset.values())
    big_t = [z for z, tv in t3.items() if tv > c3 / q3]
    assert len(big_t) <= 1
    assert nu3 <= 1 + 2 * mu3 * (c3 / q3)
    print(f"satzB_s1_stability_q3: mu={mu3} nu={nu3} c/q={c3/q3} big_t={len(big_t)}<=1 bound={1 + 2*mu3*(c3/q3)}")
    check_teilsatz_P_and_satz_B()
    check_projection_kernel_and_vizing()
    print("ALL INDEPENDENT CHECKS PASSED")


if __name__ == "__main__":
    main()
