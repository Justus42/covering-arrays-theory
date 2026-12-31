"""Independent algebraic & combinatorial checks for GEGENLESE_DICKSON_HELIUM.

Covers:
1. Satz HP: literal F_7^4 spreads for Dickson halvings (U in {{1,2,4}, {3,5,6}}),
   anticommutation T A_d = -A_d T, intersection histogram [(2, 64), (14, 64)],
   all 14-hit sets equal z_0 mu_12 U {0, inf} in R-coordinates, non-harmonic
   2-subline union excluded from the 4900 HP sets.
2. D15, B15-dom, §3.2-3.3 arithmetic and eigenaxis avoidance C(m,2) > 2m.
3. Satz DA12 double-counting inequality (300 good corners, 220 triangles, 80 > 66).
4. §5.2 classification of all 20 3-subsets of F_7* into 3 homotypes (sizes 2, 6, 12)
   and the pigeonhole count max(n_D, n_0, n_1) >= 17, n_D <= 11 => max(n_0, n_1) >= 19.
5. Dickson group H (48), subgroup G (24), (DD*) vs 6x6 F_7-rank, regular conic
   witness (t, t^2, 1), Paley srg(49, 24, 11, 12), and CAP 50 > 48 check.
6. Stabilizer-orbit identities for Dickson, Type 0, and Type 1.
"""
from collections import Counter
from itertools import combinations, product
from math import comb

P = 7
Q = 49
INF = 49
N = 3  # theta^2 = 3 (nonsquare in F_7)


def fadd(x, y):
    return ((x % P + y % P) % P) + P * ((x // P + y // P) % P)


def fneg(x):
    return ((-x % P) % P) + P * ((-(x // P)) % P)


def fsub(x, y):
    return fadd(x, fneg(y))


def fmul(x, y):
    a, b = x % P, x // P
    c, d = y % P, y // P
    return ((a * c + N * b * d) % P) + P * ((a * d + b * c) % P)


def fbar(x):
    return (x % P) + P * ((-(x // P)) % P)


def fnorm(x):
    return fmul(x, fbar(x))


FINV = {a: next(b for b in range(1, Q) if fmul(a, b) == 1) for a in range(1, Q)}


def fdiv(x, y):
    return fmul(x, FINV[y])


def fpow(x, e):
    r = 1
    for _ in range(e):
        r = fmul(r, x)
    return r


def m_mul(A, B):
    n = len(A)
    return tuple(
        tuple(sum(A[i][k] * B[k][j] for k in range(n)) % P for j in range(n))
        for i in range(n)
    )


def m_add(A, B):
    return tuple(tuple((a + b) % P for a, b in zip(r, s)) for r, s in zip(A, B))


def m_neg(A):
    return tuple(tuple(-a % P for a in r) for r in A)


def mat2_mul(a, b):
    return (
        (a[0] * b[0] + a[1] * b[2]) % P,
        (a[0] * b[1] + a[1] * b[3]) % P,
        (a[2] * b[0] + a[3] * b[2]) % P,
        (a[2] * b[1] + a[3] * b[3]) % P,
    )


def mat2_add(a, b):
    return tuple((x + y) % P for x, y in zip(a, b))


def mat2_sub(a, b):
    return tuple((x - y) % P for x, y in zip(a, b))


def mat2_det(a):
    return (a[0] * a[3] - a[1] * a[2]) % P


def mat2_inv(a):
    d = pow(mat2_det(a), -1, P)
    return tuple((d * x) % P for x in (a[3], -a[1], -a[2], a[0]))


def rank_fp(rows):
    rows = [list(r) for r in rows]
    ncols = len(rows[0])
    rk = 0
    for c in range(ncols):
        piv = next((r for r in range(rk, len(rows)) if rows[r][c] % P), None)
        if piv is None:
            continue
        rows[rk], rows[piv] = rows[piv], rows[rk]
        inv_p = pow(rows[rk][c], -1, P)
        rows[rk] = [(x * inv_p) % P for x in rows[rk]]
        for r in range(len(rows)):
            if r != rk and rows[r][c]:
                f = rows[r][c]
                rows[r] = [(u - f * v) % P for u, v in zip(rows[r], rows[rk])]
        rk += 1
    return rk


def check_hp():
    mu12 = {x for x in range(1, Q) if fpow(x, 12) == 1}
    f7_star = set(range(1, P))
    theta_f7_star = {fmul(P, x) for x in f7_star}
    assert len(mu12) == 12
    assert f7_star.isdisjoint(theta_f7_star)
    assert f7_star | theta_f7_star == mu12

    # 4x4 matrices over F_7 for A_0, A_1, T = diag(b1, b2) F_0.
    def mult_block(c):
        a, b = c % P, c // P
        return ((a, (N * b) % P), (b, a))

    F0_2 = ((1, 0), (0, P - 1))

    def diag4(M1, M2):
        return (
            (M1[0][0], M1[0][1], 0, 0),
            (M1[1][0], M1[1][1], 0, 0),
            (0, 0, M2[0][0], M2[0][1]),
            (0, 0, M2[1][0], M2[1][1]),
        )

    th = P  # 0 + 1*theta
    A0 = diag4(mult_block(th), mult_block(th))
    A1 = diag4(mult_block(th), mult_block(fneg(th)))
    Z4 = tuple((0,) * 4 for _ in range(4))
    B_norm3 = [b for b in range(Q) if fnorm(b) == N]
    assert len(B_norm3) == 8

    # Check T^2 = 3 I and T A_d = - A_d T literally for all 64 pairs (b1, b2).
    I4 = tuple(tuple(1 if i == j else 0 for j in range(4)) for i in range(4))
    eta_I4 = tuple(tuple(N if i == j else 0 for j in range(4)) for i in range(4))
    for b1, b2 in product(B_norm3, repeat=2):
        T = diag4(
            m_mul(mult_block(b1), F0_2),
            m_mul(mult_block(b2), F0_2),
        )
        assert m_mul(T, T) == eta_I4
        assert m_add(m_mul(T, A0), m_mul(A0, T)) == Z4
        assert m_add(m_mul(T, A1), m_mul(A1, T)) == Z4
    # Literal 2-subspaces in F_7^4.
    def enc_v(x, y):
        return x + Q * y

    def graph_line(c, anti):
        return frozenset(enc_v(x, fmul(c, fbar(x) if anti else x)) for x in range(1, Q))

    l_zero = graph_line(0, False)
    l_inf = frozenset(enc_v(0, y) for y in range(1, Q))

    def R_line(z, b1, b2):
        if z == INF:
            return l_inf
        return frozenset(
            enc_v(fadd(x % P, fmul(x // P, b1)), fadd(fmul(z, x) % P, fmul(fmul(z, x) // P, b2)))
            for x in range(1, Q)
        )

    hist = Counter()
    for U in ({1, 2, 4}, {3, 5, 6}):
        S = {l_zero, l_inf} | {graph_line(c, fnorm(c) in U) for c in range(1, Q)}
        assert len(S) == 50 and len(set().union(*S)) == 2400
        for b1, b2 in product(B_norm3, repeat=2):
            R = {z: R_line(z, b1, b2) for z in range(50)}
            assert len(set(R.values())) == 50 and len(set().union(*R.values())) == 2400
            hits = {z for z, line in R.items() if line in S}
            hist[len(hits)] += 1
            if len(hits) == 14:
                assert {0, INF} <= hits
                rest = hits - {0, INF}
                z0 = min(rest)
                assert rest == {fmul(z0, w) for w in mu12}
                # Also check trace(z1/z0) == 0 for the antilinear ratio.
                r0_hits = {z for z in rest if R[z] in {graph_line(c, False) for c in range(1, Q)}}
                r1_hits = rest - r0_hits
                assert len(r0_hits) == 6 and len(r1_hits) == 6
                z0_lin = min(r0_hits)
                z1_anti = min(r1_hits)
                ratio = fdiv(z1_anti, z0_lin)
                assert fadd(ratio, fbar(ratio)) == 0
    assert sorted(hist.items()) == [(2, 64), (14, 64)]

    # Verify non-harmonic 2-subline union {0, inf} U F_7* U (1+theta) F_7* fails.
    bad = {0, INF} | f7_star | {fmul(8, x) for x in f7_star}
    assert len(bad) == 14
    # Build all 4900 HP sets via cross-ratio mu_12-cosets.
    def pt(z):
        return (0, 1) if z == INF else (1, z)
    def d2(u, v):
        return fsub(fmul(u[0], v[1]), fmul(u[1], v[0]))
    cls_vals = sorted({fpow(z, 12) for z in range(1, Q)})
    hp_sets = set()
    for a, b in combinations(range(50), 2):
        buckets = {c: set() for c in cls_vals}
        for z in range(50):
            if z in (a, b):
                continue
            r = fdiv(d2(pt(a), pt(z)), d2(pt(z), pt(b)))
            buckets[fpow(r, 12)].add(z)
        for s in buckets.values():
            w = frozenset({a, b} | s)
            assert len(w) == 14
            hp_sets.add(w)
    assert len(hp_sets) == 4900
    assert frozenset(bad) not in hp_sets
    print("CHECK_HP OK hist", sorted(hist.items()), "mu12_union OK bad_subline_rejected OK")


def check_b15_and_mix():
    # B15-dom eigenaxis avoidance: for m >= 11, C(m, 2) > 2m.
    assert all(comb(m, 2) > 2 * m for m in range(11, 16))
    b15_rows = []
    for t in range(12, 16):
        valid_x = [x for x in range(t + 1) if 2 * t + 8 * x <= 34]
        xmax = max(valid_x)
        b15_rows.append((t, xmax, t - xmax))
    assert b15_rows == [(12, 1, 11), (13, 1, 12), (14, 0, 14), (15, 0, 15)]
    b16_19 = []
    for b in range(16, 20):
        valid_l = [l for l in range(b + 1) if (b - l) * (25 - b) + l * max(0, 17 - b) <= 49 - b]
        b16_19.append((b, min(valid_l)))
    assert b16_19 == [(16, 14), (17, 13), (18, 14), (19, 14)]
    # Pure halving b=15: 12 * 10 = 120 > 34.
    assert 12 * 10 > 34
    print("CHECK_B15_MIX OK b15", b15_rows, "b16_19", b16_19)


def check_da12():
    min_good = min(comb(c, 2) + comb(11 - c, 2) for c in range(12))
    assert min_good == 25
    total_good = 12 * min_good
    triangles = comb(12, 3)
    pairs = comb(12, 2)
    assert total_good == 300 and triangles == 220 and pairs == 66
    assert all(comb(t, 2) >= t - 1 for t in range(4))
    excess = total_good - triangles
    assert excess == 80 and excess > pairs
    print("CHECK_DA12 OK min_good", min_good, "total", total_good, "tri", triangles, "excess", excess, "pairs", pairs)


def check_homotypes():
    universe = frozenset(range(1, P))
    subsets = [frozenset(s) for s in combinations(range(1, P), 3)]
    assert len(subsets) == 20

    def norm_scale(s, lam):
        return frozenset((lam * x) % P for x in s)

    seen = set()
    orbits_scale = []
    for s in sorted(subsets, key=sorted):
        if s in seen:
            continue
        orb = {norm_scale(s, lam) for lam in range(1, P)}
        seen |= orb
        orbits_scale.append(sorted(sorted(x) for x in orb))
    assert len(orbits_scale) == 4
    assert sorted(len(o) for o in orbits_scale) == [2, 6, 6, 6]

    seen2 = set()
    orbits_full = []
    for s in sorted(subsets, key=sorted):
        if s in seen2:
            continue
        orb = set()
        for lam in range(1, P):
            t = norm_scale(s, lam)
            orb.add(t)
            orb.add(universe - t)
        seen2 |= orb
        orbits_full.append((sorted(min(orb, key=sorted)), len(orb)))
    assert len(orbits_full) == 3
    assert sorted(sz for _, sz in orbits_full) == [2, 6, 12]

    # Check exact pigeonhole counts for n_D + n_0 + n_1 = 49.
    assert (49 + 2) // 3 == 17
    for nD in range(12):
        for n0 in range(49 - nD + 1):
            n1 = 49 - nD - n0
            assert max(n0, n1) >= 19
    assert (49 - 11 + 1) // 2 == 19
    print("CHECK_HOMOTYPES OK scale_orbits 4 full_orbits", orbits_full, "min_other 19")


def check_dickson_group_dd_paley_cap():
    def fm(x, anti=False):
        a, b = x % P, x // P
        s = -1 if anti else 1
        return (a, (s * N * b) % P, b, (s * a) % P)

    H = {fm(x, fnorm(x) in (3, 5, 6)) for x in range(1, Q)}
    G = {fm(x, False) for x in range(1, Q) if fnorm(x) in (1, 2, 4)}
    assert len(H) == 48 and len(G) == 24
    assert {mat2_mul(a, b) for a, b in product(H, repeat=2)} == H
    assert {mat2_inv(a) for a in H} == H
    assert {mat2_mul(a, b) for a, b in product(G, repeat=2)} == G
    assert {mat2_inv(a) for a in G} == G
    # Axis swap inverts graph matrices and preserves both G and H.
    assert {mat2_inv(a) for a in G} == G and {mat2_inv(a) for a in H} == H

    # Check (DD*) equivalence to literal 6x6 F_7-rank 6 on the regular conic witness.
    conic = [(t, fmul(t, t), 1) for t in range(Q)]
    def det3(a, b, c):
        t0 = fmul(a[0], fsub(fmul(b[1], c[2]), fmul(b[2], c[1])))
        t1 = fmul(a[1], fsub(fmul(b[0], c[2]), fmul(b[2], c[0])))
        t2 = fmul(a[2], fsub(fmul(b[0], c[1]), fmul(b[1], c[0])))
        return fadd(fsub(t0, t1), t2)

    A0, B0, C0 = conic[0], conic[1], conic[7]
    def coords(v):
        z = det3(A0, B0, v)
        return fmul(det3(v, B0, C0), FINV[z]), fmul(det3(A0, v, C0), FINV[z])
    a0, b0 = coords(conic[2])
    rows = []
    for k, v in enumerate(conic):
        if k in (0, 1, 7):
            continue
        a, b = coords(v)
        a = fmul(a, FINV[a0])
        b = fmul(b, FINV[b0])
        rows.append((a, b, fmul(b, FINV[a])))
    assert len(rows) == 46 and (1, 1, 1) in rows
    for c_idx in range(3):
        assert len({r[c_idx] for r in rows}) == 46
    for r, s, t in combinations(rows, 3):
        lhs = fmul(fsub(r[1], t[1]), FINV[fsub(r[0], t[0])])
        rhs = fmul(fsub(s[1], t[1]), FINV[fsub(s[0], t[0])])
        assert lhs != rhs

    # Also test (DD*) == literal 6x6 F_7 rank on 30 non-scalar triples from H.
    H_list = sorted(H)
    checked = 0
    for i in range(1, 31):
        A1, B1 = H_list[i], H_list[(i * 7 + 1) % 48]
        A2, B2 = H_list[(i * 3 + 2) % 48], H_list[(i * 11 + 5) % 48]
        A3, B3 = (1, 0, 0, 1), (1, 0, 0, 1)
        if not (mat2_det(mat2_sub(A1, A3)) and mat2_det(mat2_sub(A2, A3)) and mat2_det(mat2_sub(A1, A2))):
            continue
        # 6x6 block matrix [A1 A2 A3; B1 B2 B3; I I I].
        M6 = []
        for r in range(2):
            M6.append((A1[2*r], A1[2*r+1], A2[2*r], A2[2*r+1], A3[2*r], A3[2*r+1]))
        for r in range(2):
            M6.append((B1[2*r], B1[2*r+1], B2[2*r], B2[2*r+1], B3[2*r], B3[2*r+1]))
        M6.append((1, 0, 1, 0, 1, 0))
        M6.append((0, 1, 0, 1, 0, 1))
        dd_lit = (rank_fp(M6) == 6)
        s1 = mat2_mul(mat2_sub(B1, B3), mat2_inv(mat2_sub(A1, A3)))
        s2 = mat2_mul(mat2_sub(B2, B3), mat2_inv(mat2_sub(A2, A3)))
        dd_star = (mat2_det(mat2_sub(s1, s2)) != 0)
        assert dd_lit == dd_star
        checked += 1
    assert checked >= 15

    # Paley graph srg(49, 24, 11, 12).
    sq = {fmul(x, x) for x in range(1, Q)}
    assert len(sq) == 24 and fneg(1) in sq
    c_dist = Counter()
    for x, y in combinations(range(Q), 2):
        col = fsub(x, y) in sq
        common = sum((fsub(x, z) in sq) == col and (fsub(y, z) in sq) == col for z in range(Q) if z not in (x, y))
        c_dist[common] += 1
    assert sorted(c_dist.items()) == [(11, 1176)]
    assert all(fsub(x, y) in sq for x, y in combinations(range(7), 2))  # F_7 is a monochromatic K_7!

    # CAP counting check.
    assert 4 * 1 + 46 == 50 and 50 > 4 * 12
    print("CHECK_GROUP_DD_PALEY_CAP OK H 48 G 24 dd_checked", checked, "paley [(11,1176)] cap 50>48")


def check_orbit_identities():
    # Verify stabilizer-orbit sums against Dots typecounts numbers:
    assert 138 * (336 // 8) + 49 * (336 // 16) == 6825  # Dickson A/B
    assert 459 * (336 // 8) + 57 * (336 // 16) == 20475  # Type 0 A/B
    assert 939 * (336 // 8) + 72 * (336 // 16) == 40950  # Type 1 A/B
    assert 135 * 336 + 66 * 168 + 3 * 84 + 459 * 42 + 57 * 21 == 77175  # Type 0 Q
    assert 279 * 336 + 117 * 168 + 939 * 42 + 72 * 21 == 154350  # Type 1 Q
    # Verify C(26,2)*21 == 6825 and C(50,2)*21 == 25725 and multiples 3, 6.
    assert comb(26, 2) * 21 == 6825
    assert comb(50, 2) * 21 == 25725
    assert 20475 == 3 * 6825 and 40950 == 6 * 6825
    assert 77175 == 3 * 25725 and 154350 == 6 * 25725
    print("CHECK_ORBIT_IDENTITIES OK")


if __name__ == "__main__":
    check_hp()
    check_b15_and_mix()
    check_da12()
    check_homotypes()
    check_dickson_group_dd_paley_cap()
    check_orbit_identities()
    print("HELIUM_DICKSON_CHECKS ALL OK")
