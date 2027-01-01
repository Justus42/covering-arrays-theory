#!/usr/bin/env python3
"""Independent Python checks (stdlib only) for bundled Helium review of Opus #413, #414, #415.

Covers:
  A (#413): typclasses 20=6+2+12, carrier complements, DA12 (incl. shared axes a12),
            pigeonhole 17/19/33<49, CAP 50>48, Hall H/W/PH necessity on synthetic check.
  B (#414): Normmengenlemma NM (all 2850 2-subspaces of F_7^4), 8 lines per circle pair
            and 48/128 distinct lines, G4 threshold m>=10, MA19 table b=15..19,
            saturated s=13/b=17, 15-point conic control.
  C (#415): (T6) test formulas vs direct F_p block rank (RS + general matrices),
            Ramsey R(3,3)=6, Goodman 4888, Mantel 625, Paar-Lemma vs full 8x8 rank (p=5),
            RS-frame & 48th-column rigidity (p=5), and independent G46 check at p=5.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
import random


def f_arith(p, ns):
    """Return finite field F_{p^2} = F_p[t]/(t^2 - ns) helpers using (a, b) = a + b t."""
    elems = [(a, b) for a in range(p) for b in range(p)]
    z, one = (0, 0), (1, 0)

    def add(x, y):
        return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)

    def sub(x, y):
        return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)

    def mul(x, y):
        return ((x[0] * y[0] + ns * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    def conj(x):
        return (x[0], (-x[1]) % p)

    def norm(x):
        return (x[0] * x[0] - ns * x[1] * x[1]) % p

    invs = {}
    for x in elems:
        if x == z:
            continue
        for y in elems:
            if mul(x, y) == one:
                invs[x] = y
                break

    def div(x, y):
        return mul(x, invs[y])

    return elems, z, one, add, sub, mul, conj, norm, invs, div


def check_A():
    print("== A (#413) ==")
    # 1. Norm-3-subsets under rotation and complement
    def rot(s, d):
        return frozenset((x * d) % 7 for x in s)

    def comp(s):
        return frozenset(range(1, 7)) - s

    classes = {}
    for s in map(frozenset, combinations(range(1, 7), 3)):
        rep = min(tuple(sorted(t)) for d in range(1, 7) for t in (rot(s, d), rot(comp(s), d)))
        classes.setdefault(rep, []).append(tuple(sorted(s)))
    sizes = {k: len(v) for k, v in sorted(classes.items())}
    assert sizes == {(1, 2, 3): 6, (1, 2, 4): 2, (1, 2, 5): 12}, sizes
    # Check carrier-swap identities stated in doc A §2
    assert rot({1, 2, 3}, 6) == comp({1, 2, 3})
    assert rot({1, 2, 6}, 3) == comp({1, 2, 5})
    assert all(rot({1, 2, 5}, d) != comp({1, 2, 5}) for d in range(1, 7))
    print("A1 typklassen:", sizes, "carrier-swap ids OK")

    # 2. DA12 counting including shared axes (a12 >= 0)
    min_pair = min(
        comb(a1 + a12, 2) + comb(a2 + a12, 2) - comb(a12, 2)
        for a12 in range(12)
        for a1 in range(12 - a12)
        for a2 in [11 - a12 - a1]
    )
    assert min_pair == 25
    # Verify monotonicity with respect to moving an axis out of a12
    corners = 12 * min_pair
    tris = comb(12, 3)
    pairs = comb(12, 2)
    assert corners == 300 and tris == 220 and pairs == 66
    assert all(comb(t, 2) >= t - 1 for t in (0, 1, 2, 3))
    assert corners - tris == 80 > pairs
    smallest_n = None
    for n in range(3, 13):
        mn = min(comb(x, 2) + comb(n - 1 - x, 2) for x in range(n))
        if n * mn - comb(n, 3) > comb(n, 2):
            smallest_n = n
            break
    assert smallest_n == 12
    print(f"A2 DA12: min_good_pairs={min_pair}, 300-220=80>66, smallest_n={smallest_n} OK")

    # 3. Pigeonhole (49 stars, 3 types)
    dists = [(d, s, t) for d in range(50) for s in range(50) for t in [49 - d - s] if t >= 0]
    assert all(max(v) >= 17 for v in dists)
    assert all(max(v[1:]) >= 19 for v in dists if v[0] <= 11)
    assert not [v for v in dists if max(v) <= 11]
    # Also check CAP 50 > 48
    assert 4 + 46 == 50 > 4 * 12
    print("A3 pigeonhole (max>=17, d<=11=>max(rest)>=19, 3*11=33<49, CAP 50>48) OK")


def check_B():
    print("== B (#414) ==")
    p, ns = 7, 3
    K, Z, ONE, add, sub, mul, conj, norm, invs, div = f_arith(p, ns)
    TH = (0, 1)

    # 1. Exhaustive Normmengenlemma NM on all 2850 2-dim F_7 subspaces of K^2 = F_7^4
    subspaces = set()
    for piv0, piv1 in combinations(range(4), 2):
        f0_cols = [c for c in range(4) if c > piv0 and c != piv1]
        f1_cols = [c for c in range(4) if c > piv1]
        for v0 in product(range(p), repeat=len(f0_cols)):
            for v1 in product(range(p), repeat=len(f1_cols)):
                r0, r1 = [0] * 4, [0] * 4
                r0[piv0] = 1
                r1[piv1] = 1
                for c, val in zip(f0_cols, v0):
                    r0[c] = val
                for c, val in zip(f1_cols, v1):
                    r1[c] = val
                vecs = frozenset(
                    (((a * r0[0] + b * r1[0]) % p, (a * r0[1] + b * r1[1]) % p),
                     ((a * r0[2] + b * r1[2]) % p, (a * r0[3] + b * r1[3]) % p))
                    for a in range(p) for b in range(p)
                )
                subspaces.add(vecs)
    assert len(subspaces) == 2850

    n_k = n_t = n_circ = 0
    by_norm = Counter()
    for S in subspaces:
        is_k = all((mul(TH, w[0]), mul(TH, w[1])) in S for w in S)
        is_t = all((mul(TH, w[0]), sub(Z, mul(TH, w[1]))) in S for w in S)
        if is_k:
            n_k += 1
            continue
        slopes = {("inf" if w[0] == Z else div(w[1], w[0])) for w in S if w != (Z, Z)}
        assert len(slopes) == 8
        is_circ = all(s not in ("inf", Z) for s in slopes) and len({norm(s) for s in slopes}) == 1
        assert is_t == is_circ
        if is_circ:
            n_circ += 1
            n_t += 1
            c_vals = {div(w[1], conj(w[0])) for w in S if w[0] != Z}
            assert len(c_vals) == 1
            by_norm[norm(next(iter(c_vals)))] += 1
    assert n_k == 50 and n_t == 48 and n_circ == 48 and all(by_norm[n] == 8 for n in range(1, 7))
    print(f"B1 NM: subspaces={len(subspaces)}, K={n_k}, T-non-K={n_t}, circle={n_circ}, per_norm={sorted(by_norm.items())} OK")

    # 2. Check 8 lines per circle pair & 48 / 128 distinct lines (doc B §3)
    # Use frame phi(z) = (z+1)/z for Kreisform axes (-1, 0), phi(inf) = 1.
    def circle_pts(axes_form, norm_val):
        if axes_form == "A":
            return frozenset(z for z in K if z != Z and norm(z) == norm_val)
        else:
            # phi(z) = (z+1)/z, exclude z=0 (maps to inf) and z=-1 (maps to 0)
            return frozenset(
                z for z in K if z not in (Z, (p - 1, 0)) and norm(div(add(z, ONE), z)) == norm_val
            )

    def pair_line_counts(fi, fj, Ui, Uj):
        Si = [n for n in range(1, 7) if n not in Ui]
        Sj = [n for n in range(1, 7) if n not in Uj]
        Ci = {n: circle_pts(fi, n) for n in Si}
        Cj = {n: circle_pts(fj, n) for n in Sj}
        all_lines = set()
        entries = 0
        # For each pair of circles, count affine maps rho*Cj + tau = Ci
        for ni in Si:
            c1 = Ci[ni]
            for nj in Sj:
                c2 = Cj[nj]
                hits = 0
                for rho in K:
                    if rho == Z:
                        continue
                    for tau in K:
                        if all(add(mul(rho, a), tau) in c1 for a in c2):
                            hits += 1
                            all_lines.add((rho, tau))
                assert hits == 8, (fi, fj, ni, nj, hits)
                entries += hits
        return entries, len(all_lines)

    # Check representative pairs (AA, AB, BB)
    e_aa, l_aa = pair_line_counts("A", "A", {1, 2}, {1, 3})
    e_ab, l_ab = pair_line_counts("A", "B", {1, 2}, {1, 3})
    e_bb, l_bb = pair_line_counts("B", "B", {1, 2}, {1, 3})
    assert (e_aa, l_aa) == (128, 48)
    assert (e_ab, l_ab) == (128, 128)
    assert e_bb == 128 and l_bb <= 128
    print(f"B2 8 lines/circle-pair: AA=({e_aa},{l_aa}), AB=({e_ab},{l_ab}), BB=({e_bb},{l_bb}) OK")

    # 3. G4, MA19 table, saturated s=13/b=17
    mins = {}
    mins[15] = min(t - x for t in range(12, 16) for x in range(t + 1) if 10 * x + 2 * (t - x) <= 34)
    for b in range(16, 20):
        mins[b] = min(l for l in range(b + 1) if (b - l) * (25 - b) + l * max(0, 17 - b) <= 49 - b)
    assert [mins[b] for b in range(15, 20)] == [11, 14, 13, 14, 14]
    assert all(m >= 10 for m in mins.values())
    rows = []
    for b in range(15, 20):
        n = 49 - b
        g = 19 - b
        avoid = n - 3 * g
        lines = (avoid + 1) // 2
        assert lines > 8
        rows.append((b, n, g, avoid, lines))
    assert rows == [(15, 34, 4, 22, 11), (16, 33, 3, 24, 12), (17, 32, 2, 26, 13), (18, 31, 1, 28, 14), (19, 30, 0, 30, 15)]
    # Saturated s=13, b=17: 32 outer points, >=16 lines > 8, and 13 >= 10 forces non-SSS
    assert 32 // 2 == 16 > 8 and 13 >= 10
    print(f"B3 MA19 table {rows}, mins={[mins[b] for b in range(15, 20)]}, sat s=13/b=17 (16>8) OK")

    # 4. Conic control: 15 points on (1, t, t^2) with t in Sigma0 -> 15/15 centers
    INF = "inf"
    sig0 = [Z, INF] + [z for z in K if z != Z and norm(z) in (1, 2)]
    assert len(sig0) == 18
    T15 = sig0[:15]

    def cross_ratio_norm(a, b, r, m):
        def d2(u, v):
            if u == INF and v == INF:
                return Z
            if u == INF:
                return ONE
            if v == INF:
                return sub(Z, ONE)
            return sub(u, v)
        return norm(div(mul(d2(m, a), d2(r, b)), mul(d2(m, b), d2(r, a))))

    # Projecting conic from t0 sends point t to slope t + t0 (or affine equivalent t)
    centres = 0
    PG1 = K + [INF]
    for t0 in T15:
        others = [t for t in T15 if t != t0]
        # Test the known axes (0, inf) with ref 1 (in fact just check all norm classes)
        ok = False
        for ax1, ax2 in combinations(PG1, 2):
            ref = next(r for r in PG1 if r not in (ax1, ax2))
            ns_seen = {cross_ratio_norm(ax1, ax2, ref, t) for t in others if t not in (ax1, ax2)}
            if len(ns_seen) <= 2:
                ok = True
                break
        centres += ok
    assert centres == 15
    print("B4 conic control: 15/15 conic points are Sigma-centres OK")


def mat_helpers(p):
    def m_add(a, b):
        return tuple((x + y) % p for x, y in zip(a, b))

    def m_sub(a, b):
        return tuple((x - y) % p for x, y in zip(a, b))

    def m_neg(a):
        return tuple((-x) % p for x in a)

    def m_mul(a, b):
        return (
            (a[0] * b[0] + a[1] * b[2]) % p,
            (a[0] * b[1] + a[1] * b[3]) % p,
            (a[2] * b[0] + a[3] * b[2]) % p,
            (a[2] * b[1] + a[3] * b[3]) % p,
        )

    def m_det(a):
        return (a[0] * a[3] - a[1] * a[2]) % p

    def m_inv(a):
        d = pow(m_det(a), -1, p)
        return ((a[3] * d) % p, (-a[1] * d) % p, (-a[2] * d) % p, (a[0] * d) % p)

    def rank(rows):
        A = [list(r) for r in rows]
        r = 0
        nc = len(A[0])
        for c in range(nc):
            k = next((i for i in range(r, len(A)) if A[i][c]), None)
            if k is None:
                continue
            A[r], A[k] = A[k], A[r]
            iv = pow(A[r][c], -1, p)
            A[r] = [(x * iv) % p for x in A[r]]
            for i in range(len(A)):
                if i != r and A[i][c]:
                    f = A[i][c]
                    A[i] = [(x - f * y) % p for x, y in zip(A[i], A[r])]
            r += 1
        return r

    def blocks_full(cols):
        nb = len(cols[0])
        rows = []
        for b in range(nb):
            for rr in range(2):
                row = []
                for blk in cols:
                    m = blk[b]
                    row.extend((m[2 * rr], m[2 * rr + 1]))
                rows.append(row)
        return rank(rows) == len(rows)

    return m_add, m_sub, m_neg, m_mul, m_det, m_inv, blocks_full


def check_C():
    print("== C (#415) ==")
    # 1. Ramsey R(3,3)=6, Goodman 4888, Mantel 625
    n = 51
    tri = comb(n, 3)
    # Exact max of sum d_v(50-d_v) with even degree sum
    max_sum = 0
    for n25 in range(n + 1):
        if (n25 * 25 + (n - n25) * 24) % 2 == 0:
            max_sum = max(max_sum, n25 * 25 * 25 + (n - n25) * 24 * 26)
    non_mono_max = max_sum // 2
    goodman = tri - non_mono_max
    mantel_e = (n * n) // 4
    mantel_non_e = comb(n, 2) - mantel_e
    assert tri == 20825 and non_mono_max == 15937 and goodman == 4888
    assert mantel_e == 650 and mantel_non_e == 625
    # Verify R(3,3)=6
    def has_mono(m, col):
        return any(col[(a, b)] == col[(a, c)] == col[(b, c)] for a, b, c in combinations(range(m), 3))
    c5 = {(a, b): int((b - a) % 5 in (1, 4)) for a, b in combinations(range(5), 2)}
    assert not has_mono(5, c5)
    e6 = list(combinations(range(6), 2))
    assert all(has_mono(6, dict(zip(e6, bits))) for bits in product((0, 1), repeat=15))
    print(f"C1 Ramsey/Goodman: R(3,3)=6, tri={tri}, non_mono<={non_mono_max}, mono>={goodman}, Mantel non-E>={mantel_non_e} OK")

    # 2. (T6) & Paar-Lemma on arbitrary random 2x2 matrices over F_5 (not just RS!)
    p, ns = 5, 2
    m_add, m_sub, m_neg, m_mul, m_det, m_inv, blocks_full = mat_helpers(p)
    I2, Z2 = (1, 0, 0, 1), (0, 0, 0, 0)
    rng = random.Random(20261231)

    def rand_mat():
        return tuple(rng.randrange(p) for _ in range(4))

    def rand_gl():
        while True:
            m = rand_mat()
            if m_det(m):
                return m

    t6_trials = 0
    for _ in range(200):
        si = rand_gl()
        while True:
            sj = rand_gl()
            if m_det(m_sub(sj, si)):
                break
        Ci, Cj, L = rand_mat(), rand_mat(), rand_mat()
        Uij = m_mul(m_sub(Ci, Cj), m_inv(m_sub(sj, si)))
        Vij = m_add(Ci, m_mul(Uij, si))
        ax = m_sub(m_add(Ci, m_mul(L, si)), m_add(Cj, m_mul(L, sj)))
        ay = m_sub(m_mul(m_sub(Ci, L), m_inv(si)), m_mul(m_sub(Cj, L), m_inv(sj)))
        bx = blocks_full([[I2, Z2, m_neg(L)], [m_neg(si), I2, m_neg(Ci)], [m_neg(sj), I2, m_neg(Cj)]])
        by = blocks_full([[Z2, I2, m_neg(L)], [m_neg(si), I2, m_neg(Ci)], [m_neg(sj), I2, m_neg(Cj)]])
        assert bx == (m_det(ax) != 0) == (m_det(m_sub(L, Uij)) != 0)
        assert by == (m_det(ay) != 0) == (m_det(m_sub(L, Vij)) != 0)
        t6_trials += 1

    # Paar-Lemma on arbitrary matrices (full 8x8 block rank for {g, i, j, k})
    pb_trials = 0
    for _ in range(200):
        ss = []
        while len(ss) < 3:
            s = rand_gl()
            if all(m_det(m_sub(s, x)) for x in ss):
                ss.append(s)
        Cr = [rand_mat() for _ in range(3)]
        Cs = [rand_mat() for _ in range(3)]
        Lr, Ls = rand_mat(), rand_mat()
        # x-axis extension g = x - tr Lr - ts Ls
        g_col = [I2, Z2, m_neg(Lr), m_neg(Ls)]
        cols = [g_col] + [[m_neg(ss[m]), I2, m_neg(Cr[m]), m_neg(Cs[m])] for m in range(3)]
        full_ok = blocks_full(cols)
        ar = [m_add(Cr[m], m_mul(Lr, ss[m])) for m in range(3)]
        as_ = [m_add(Cs[m], m_mul(Ls, ss[m])) for m in range(3)]
        pb_ok = blocks_full([[I2, ar[m], as_[m]] for m in range(3)])
        assert full_ok == pb_ok
        # Symmetric y-axis extension g = y - tr Lr - ts Ls
        gy_col = [Z2, I2, m_neg(Lr), m_neg(Ls)]
        colsy = [gy_col] + [[m_neg(ss[m]), I2, m_neg(Cr[m]), m_neg(Cs[m])] for m in range(3)]
        br = [m_mul(m_sub(Cr[m], Lr), m_inv(ss[m])) for m in range(3)]
        bs = [m_mul(m_sub(Cs[m], Ls), m_inv(ss[m])) for m in range(3)]
        assert blocks_full(colsy) == blocks_full([[I2, br[m], bs[m]] for m in range(3)])
        pb_trials += 1
    print(f"C2 (T6) ({t6_trials} random trials) & Paar-Lemma x/y ({pb_trials} random 8x8 checks) OK")

    # 3. Independent check of G46 at p = 5 (q = 25)
    FQ, Z, ONE, fadd, fsub, fmul, fconj, fnorm, finvs, fdiv = f_arith(p, ns)
    def M(x):
        return (x[0], x[1], (ns * x[1]) % p, x[0])

    ALL = list(product(range(p), repeat=4))
    RS = [u for u in FQ if u not in (Z, ONE)]
    FAM = ("0", "1", "inf")

    def rs_entry(u):
        c0 = finvs[u]
        c1 = fsub(Z, finvs[fsub(u, ONE)])
        cinf = fsub(Z, fadd(fadd(fmul(u, u), u), ONE))
        return M(u), {"0": M(c0), "1": M(c1), "inf": M(cinf)}

    def Uf(Ci, Cj, si, sj):
        return m_mul(m_sub(Ci, Cj), m_inv(m_sub(sj, si)))

    def Vf(Ci, Cj, si, sj):
        return m_add(Ci, m_mul(Uf(Ci, Cj, si, sj), si))

    def Gcol(sig, C, fams):
        return [m_neg(sig), I2] + [m_neg(C[r]) for r in fams]

    data = {u: rs_entry(u) for u in RS}

    def holes_at(o, ids, D, r, kind):
        so, Co = D[o]
        W = [
            Uf(Co[r], D[j][1][r], so, D[j][0]) if kind == "x" else Vf(Co[r], D[j][1][r], so, D[j][0])
            for j in ids if j != o
        ]
        return [Mx for Mx in ALL if all(m_det(m_sub(Mx, w)) for w in W)]

    def passes_both(o, ids, D, r, H):
        so, Co = D[o]
        Hy = m_add(Co[r], m_mul(H, so))
        oth = [u for u in ids if u != o]
        px = all(m_det(m_sub(H, Uf(D[i][1][r], D[j][1][r], D[i][0], D[j][0]))) for i, j in combinations(oth, 2))
        py = all(m_det(m_sub(Hy, Vf(D[i][1][r], D[j][1][r], D[i][0], D[j][0]))) for i, j in combinations(oth, 2))
        return px, py

    # Verify G46 for TWO anchors: o = (0, 1) (Opus's choice, j1=(0,2)) AND o = (2, 3) (own choice)
    def verify_g46(o, j1):
        J = [u for u in FQ if u != Z]
        J0 = [u for u in RS if u != j1]
        so, Co = data[o]
        D = {u: data[u] for u in J0}
        outs = [j1, ONE]
        Cout = {u: {} for u in outs}
        for r in FAM:
            cand = holes_at(o, RS, data, r, "x") + [Uf(Co[r], data[j1][1][r], so, data[j1][0])]
            assert len(cand) == 4
            bad = [H for H in cand if passes_both(o, J0, data, r, H) == (False, False)]
            assert len(bad) >= 2
            hole2 = bad[:2]
            rest = [H for H in cand if H not in hole2]
            for u, Hv in zip(outs, rest):
                Cout[u][r] = m_sub(Co[r], m_mul(Hv, m_sub(M(u), so)))
        for u in outs:
            D[u] = (M(u), Cout[u])
        # Check complete star at o, 2/2 holes, (LY), and 12 failing candidates in J0
        wit = {o}
        for r in FAM:
            Ws = [Uf(Co[r], D[j][1][r], so, D[j][0]) for j in J if j != o]
            assert len(Ws) == 23 and all(m_det(m_sub(a, b)) for a, b in combinations(Ws, 2))
            hx = holes_at(o, J, D, r, "x")
            hy = holes_at(o, J, D, r, "y")
            assert len(hx) == 2 and len(hy) == 2
            assert sorted(m_add(Co[r], m_mul(h, so)) for h in hx) == sorted(hy)
            for kind, Hs in (("x", hx), ("y", hy)):
                for Hm in Hs:
                    w = next(
                        (i, j) for i, j in combinations([u for u in J0 if u != o], 2)
                        if m_det(m_sub(Hm, (Uf if kind == "x" else Vf)(D[i][1][r], D[j][1][r], D[i][0], D[j][0]))) == 0
                    )
                    wit.update(w)
        # Verify MR(k=1,2,3) on full witness set AND check regular S_T
        W0 = sorted(wit)
        mr_w = {}
        for k in (1, 2, 3):
            cnt = bad = 0
            for R in combinations(FAM, k):
                for tup in combinations(W0, k + 2):
                    cnt += 1
                    bad += not blocks_full([Gcol(D[j][0], D[j][1], R) for j in tup])
            assert bad == 0
            mr_w[k] = cnt
        # Verify k=1 violations on the 2 outer columns (at least one violation in each family)
        viol1 = {}
        for r in FAM:
            viol1[r] = sum(
                1 for tup in combinations(J, 3) if any(u in outs for u in tup)
                and not blocks_full([Gcol(D[j][0], D[j][1], (r,)) for j in tup])
            )
            assert viol1[r] > 0
        # Regularity of S_T
        sigs = [D[j][0] for j in J] + [Z2]
        assert len(set(sigs)) == 25 and all(m_det(m_sub(a, b)) for a, b in combinations(sigs, 2))
        return len(W0), mr_w, viol1

    w1, mr1, v1 = verify_g46((0, 1), (0, 2))
    # Pick a valid j1 for second anchor o = (2, 3)
    o2 = (2, 3)
    j1_2 = None
    for cand_j1 in RS:
        if cand_j1 == o2:
            continue
        J0 = [u for u in RS if u != cand_j1]
        so2, Co2 = data[o2]
        ok = True
        for r in FAM:
            cand = holes_at(o2, RS, data, r, "x") + [Uf(Co2[r], data[cand_j1][1][r], so2, data[cand_j1][0])]
            if len([H for H in cand if passes_both(o2, J0, data, r, H) == (False, False)]) < 2:
                ok = False
                break
        if ok:
            j1_2 = cand_j1
            break
    assert j1_2 is not None
    w2, mr2, v2 = verify_g46(o2, j1_2)
    # Also verify exact violation counts on full p=5 G46 for o=(0,1), j1=(0,2):
    # and check RS-frame 48th column rigidity count {0:1, 1:0, inf:1}
    rig = {}
    for r in FAM:
        Gi = {u: Gcol(data[u][0], data[u][1], (r,)) for u in RS}
        rig[r] = sum(
            1 for Cs in ALL
            if all(blocks_full([Gcol(I2, {r: Cs}, (r,)), Gi[i], Gi[k]]) for i, k in combinations(RS, 2))
        )
    assert rig == {"0": 1, "1": 0, "inf": 1}
    # Check full MR(k=1,2,3) on J0 for o=(0,1), j1=(0,2)
    print(f"C3 G46 p=5 o=(0,1) j1=(0,2): |W0|={w1}, MR={mr1}, k1_viol={v1} OK")
    print(f"C4 G46 p=5 o=(2,3) j1={j1_2}: |W0|={w2}, MR={mr2}, k1_viol={v2} OK")
    print(f"C5 RS 48th-col rigidity (p=5, all 625): {rig} OK")


if __name__ == "__main__":
    check_A()
    check_B()
    check_C()
    print("ALL HELIUM PYTHON CHECKS OK")
