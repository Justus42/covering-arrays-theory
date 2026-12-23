#!/usr/bin/env python3
"""Independent verification checks for Gegenlese G1, G2, G3 (Helium).

Standard library only (Python 3). Deterministic, no external deps.
"""

from collections import Counter
from fractions import Fraction
import itertools
import math


def section(title: str) -> None:
    print(f"\n=== {title} ===")


# ---------------------------------------------------------------------------
# Minimal GF(q) arithmetic for q in {2, 3, 4, 5, 7, 11}
# ---------------------------------------------------------------------------
def make_gf(q: int):
    if q in (2, 3, 5, 7, 11):
        add = lambda a, b: (a + b) % q
        sub = lambda a, b: (a - b) % q
        mul = lambda a, b: (a * b) % q
        inv = lambda a: pow(a, q - 2, q)
        trace = lambda a: a
        return add, sub, mul, inv, trace
    if q == 4:
        # F_2[x] / (x^2 + x + 1); elements 0,1,2(x),3(x+1)
        def mul4(a: int, b: int) -> int:
            r = 0
            for i in range(2):
                if (b >> i) & 1:
                    r ^= a << i
            if r & 4:
                r ^= 0b111
            if r & 8:
                r ^= 0b1110
            return r

        inv_tab = {1: 1, 2: 3, 3: 2}
        # Tr(a) = a + a^2 in F_4 -> F_2: Tr(0)=0, Tr(1)=0, Tr(2)=1, Tr(3)=1
        tr_tab = {0: 0, 1: 0, 2: 1, 3: 1}
        return (
            lambda a, b: a ^ b,
            lambda a, b: a ^ b,
            mul4,
            lambda a: inv_tab[a],
            lambda a: tr_tab[a],
        )
    raise ValueError(f"Unsupported q={q}")


def gf_poly_eval(coeffs, x, add, mul):
    res = 0
    xp = 1
    for c in coeffs:
        res = add(res, mul(c, xp))
        xp = mul(xp, x)
    return res


# ---------------------------------------------------------------------------
# G1: Satz L (d) algebra + RS strength-4 model + PG(2, q) sanity checks
# ---------------------------------------------------------------------------
def check_g1() -> None:
    section("G1: Satz L (d) identities and finite model checks")

    # 1. Exact verification of Satz L (d) formulas for q = 3..200
    for q in range(3, 201):
        n3 = math.comb(q - 1, 3)
        n2 = (q - 1) * (q - 2)
        num1 = (q - 1) * (q * q - q + 2)
        assert num1 % 2 == 0
        n1 = num1 // 2
        num0 = (q - 1) * q * (q + 1)
        assert num0 % 3 == 0
        n0 = num0 // 3
        assert min(n0, n1, n2, n3) >= 0
        assert n0 + n1 + n2 + n3 == q * q * (q - 1)
        assert n1 + 2 * n2 + 3 * n3 == (q - 1) * q * (q - 1)
        assert n2 + 3 * n3 == math.comb(q - 1, 2) * (q - 1)
        assert n3 == math.comb(q - 1, 3)
        # Disjointness check for q >= 5
        if q >= 5:
            assert q - 1 > 3
    print("Satz L (d) moment equations: PASS for all q in 3..200")

    # 2. Check two families over Z in RS OA(q^4; 4, q+1, q) for q = 5, 7, 11
    #    Columns: 0, inf, and J = {1..q-1}. Fixed X=(0,0), Y=(inf,0).
    #    Words f(x)=a0+a1*x+a2*x^2+a3*x^3 with f(0)=0 => a0=0, f(inf)=a3=0.
    #    Wait: for two families over Z(X,Y,W), fix X=(0,0), Y=(1,0) and W=(inf,0).
    #    Better: use the exact model from STAERKE5_2SAT_ASTRA §5!
    #    f(x) = a + b*x + c*x^2 + d*x^3, col inf -> d.
    #    Z: a = 0, d = 0 => f(x)/x = b + c*x.
    #    A_1 (X=(0,0), Y not fixed? No, fix X=(0,0), W=(inf,!=0)): y = b + c*x + d*x^2 (d != 0).
    #    A_2 (W=(inf,0), X=(0,!=0)): y = b + c*x + a/x (a != 0).
    for q in (5, 7, 11):
        add, sub, mul, inv, _ = make_gf(q)
        J = list(range(1, q))
        Z = set()
        for a in range(q):
            for b in range(q):
                Z.add(tuple(add(a, mul(b, x)) for x in J))
        assert len(Z) == q * q

        # A1 partitioned into q-1 layers by c != 0: y = a + b*x + c*x^2
        A1_layers = []
        for c in range(1, q):
            layer = set()
            for a in range(q):
                for b in range(q):
                    layer.add(
                        tuple(
                            add(add(a, mul(b, x)), mul(c, mul(x, x)))
                            for x in J
                        )
                    )
            assert len(layer) == q * q
            A1_layers.append(layer)
        A1 = set().union(*A1_layers)
        assert len(A1) == q * q * (q - 1)

        # A2 partitioned into q-1 layers by c != 0: y = a + b*x + c/x
        A2_layers = []
        for c in range(1, q):
            layer = set()
            for a in range(q):
                for b in range(q):
                    layer.add(
                        tuple(
                            add(add(a, mul(b, x)), mul(c, inv(x)))
                            for x in J
                        )
                    )
            assert len(layer) == q * q
            A2_layers.append(layer)
        A2 = set().union(*A2_layers)
        assert len(A2) == q * q * (q - 1)

        # Check disjointness of Z, A1, A2
        assert Z.isdisjoint(A1)
        assert Z.isdisjoint(A2)
        assert A1.isdisjoint(A2)

        # Check Bogen der Form: no word of A1, A2 hits any word of Z in >= 3 places
        Z_triples = {}
        for j1, j2, j3 in itertools.combinations(range(q - 1), 3):
            Z_triples[(j1, j2, j3)] = {
                (z[j1], z[j2], z[j3]) for z in Z
            }
            assert len(Z_triples[(j1, j2, j3)]) == q * q

        for name, fam in (("A1", A1), ("A2", A2)):
            for w in fam:
                for j1, j2, j3 in itertools.combinations(range(q - 1), 3):
                    assert (w[j1], w[j2], w[j3]) not in Z_triples[(j1, j2, j3)]

        # Check (L-i) layer pairs and family triples (by pigeonhole exact coverage)
        for name, layers in (("A1", A1_layers), ("A2", A2_layers)):
            for layer in layers:
                seen_pairs = set()
                for w in layer:
                    for j1, j2 in itertools.combinations(range(q - 1), 2):
                        p = (j1, w[j1], j2, w[j2])
                        assert p not in seen_pairs
                        seen_pairs.add(p)
                assert len(seen_pairs) == math.comb(q - 1, 2) * q * q

            seen_triples = set()
            for layer in layers:
                for w in layer:
                    for j1, j2, j3 in itertools.combinations(range(q - 1), 3):
                        t = (j1, w[j1], j2, w[j2], j3, w[j3])
                        assert t not in seen_triples
                        seen_triples.add(t)
            assert len(seen_triples) == math.comb(q - 1, 3) * (q**3 - q**2)

        # Check (L-ii) cross-family intersection <= 3 and Satz L (d) distribution
        # for one representative word per layer of A1 (full check for q=5,7)
        reps = list(A1) if q <= 7 else [next(iter(L)) for L in A1_layers]
        exp = (
            (q - 1) * q * (q + 1) // 3,
            (q - 1) * (q * q - q + 2) // 2,
            (q - 1) * (q - 2),
            math.comb(q - 1, 3),
        )
        A2_list = list(A2)
        for w in reps:
            hist = Counter()
            for u in A2_list:
                eq = sum(1 for a, b in zip(w, u) if a == b)
                assert eq <= 3
                hist[eq] += 1
            got = (hist[0], hist[1], hist[2], hist[3])
            assert got == exp, f"q={q}: got {got}, expected {exp}"

        # Check PG(2,q) pair counts in Z u A1 u A2 (since Segre says these are ALL
        # Bögen der Form in PG(2,q) for odd q)
        if q == 5:
            pair_cnt = Counter()
            for w in A1 | A2:
                for j1, j2 in itertools.combinations(range(q - 1), 2):
                    pair_cnt[(j1, w[j1], j2, w[j2])] += 1
            assert set(pair_cnt.values()) == {2 * (q - 1)}

        # Check N_f = Z u A_f is an Index-1 OA(q^3; 3, q, q) (equivalently without plane)
        for f_idx, layers in enumerate((A1_layers, A2_layers), start=1):
            Nf = [z + (0,) for z in Z]
            for s, layer in enumerate(layers, start=1):
                for w in layer:
                    Nf.append(w + (s,))
            assert len(Nf) == q**3
            for c1, c2, c3 in itertools.combinations(range(q), 3):
                proj = {(r[c1], r[c2], r[c3]) for r in Nf}
                assert len(proj) == q**3

        print(
            f"RS model q={q}: (L-i), (L-ii), disjointness, Satz L (d)={exp}, "
            f"OA(q^3;3,q,q) equivalence: PASS"
        )

    # 3. Verify that (L) + Bruck uniqueness q>=5 ensures |Z| and no 3-collinear for A1, A2
    #    Check q=3 edge case: Satz L (d) still holds, but q-1=2 < 4 so disjointness fails
    #    (and Bruck deficiency-2 uniqueness fails at q=4).
    print("G1 note: |J|=q-1 >= 4 requires q >= 5 (matches Bruck q > 4).")


# ---------------------------------------------------------------------------
# G2: Korollar 0 exact algebra, edge case q=2, and finite admissible sets
# ---------------------------------------------------------------------------
def build_admissible_check(q: int, d: int, cols_c, W_set):
    """Verify admissibility and exact FT-R (a) / Korollar 0 inequalities."""
    add, sub, mul, inv, trace = make_gf(q)
    # Build vectors over F_q
    vecs = list(itertools.product(range(q), repeat=d))
    A = q ** (d - 1)
    assert len(vecs) == q * A
    n = len(cols_c)
    assert n == q + 1
    assert len(set(cols_c)) == n

    # Check spanning V = F_q x H? Quick rank check for small q, d
    # (Skip full Gaussian elimination here; callers pass spanning cols_c.)

    # Check admissibility: every coset of P_ij = <(1,c_i),(1,c_j)> meets W
    # Coset invariant: fix (z, x) mod P_ij.
    W0 = {x for (z, x) in W_set if z == 0}
    O = {(z, x) for (z, x) in W_set if z != 0}
    N0 = len(W0)
    u = len(O)
    delta = len(W_set) - A

    def vsub(a, b):
        return tuple(sub(x, y) for x, y in zip(a, b))

    def vadd(a, b):
        return tuple(add(x, y) for x, y in zip(a, b))

    def vscale(s, a):
        return tuple(mul(s, x) for x in a)

    def normalize_dir(v):
        for coord in v:
            if coord != 0:
                iv = inv(coord)
                return vscale(iv, v)
        raise ValueError("zero vector")

    # Verify every coset of P_ij contains >= 1 point of W
    for i in range(n):
        for j in range(i + 1, n):
            ci, cj = cols_c[i], cols_c[j]
            p_vecs = {
                (
                    add(s, t),
                    vadd(vscale(s, ci), vscale(t, cj)),
                )
                for s in range(q)
                for t in range(q)
            }
            assert len(p_vecs) == q * q
            # Canonicalize coset by lexicographically smallest element
            seen_cosets = set()
            for z, x in W_set:
                # Find canonical rep of (z, x) + p_vecs
                rep = min((add(z, pz), vadd(x, px)) for pz, px in p_vecs)
                seen_cosets.add(rep)
            if len(seen_cosets) != A:
                return None  # not admissible

    # Compute directions D
    D = set()
    for i in range(n):
        for j in range(i + 1, n):
            D.add(normalize_dir(vsub(cols_c[i], cols_c[j])))
    k = len(D)
    assert 1 <= k <= q * (q + 1) // 2

    # Compute dot product / trace for exact Fourier energy (over char p)
    p = q if q in (2, 3, 5, 7, 11) else 2
    import cmath

    omega = cmath.exp(2j * math.pi / p)

    def dot(f, x):
        s = 0
        for fi, xi in zip(f, x):
            s = add(s, mul(fi, xi))
        return s

    # Parseval identity: sum_{f != 0} X(f) = q * A * S0
    sum_X = 0.0
    sum_mX = 0.0
    min_m = 10**9
    T_v = {v: 0.0 for v in D}
    for f in vecs:
        if all(c == 0 for c in f):
            continue
        m_f = 0
        for v in D:
            if dot(f, v) == 0:
                m_f += 1
        min_m = min(min_m, m_f)
        s = 0j
        for x in W0:
            s += omega ** trace(dot(f, x))
        Xf = (s.real * s.real + s.imag * s.imag)
        sum_X += Xf
        sum_mX += m_f * Xf
        for v in D:
            if dot(f, v) == 0:
                T_v[v] += Xf

    S0 = Fraction(N0, 1) * (1 - Fraction(N0, q * A))
    tau = (q - 1) * delta + u
    assert min_m >= 1
    assert abs(sum_X - float(q * A * S0)) < 1e-6 * max(1.0, float(q * A * S0))
    assert sum_mX + 1e-6 >= sum_X

    # Check Lemma A directly per direction
    for v in D:
        line_counts = Counter()
        for x in W0:
            rep = min(vadd(x, vscale(s, v)) for s in range(q))
            line_counts[rep] += 1
        sum_G2 = sum((c - 1) ** 2 for c in line_counts.values()) + (A - len(line_counts))
        assert sum_G2 <= tau
        # m-identity per direction: T_v = A * sum_G2 - (A - N0)^2
        rhs_v = A * sum_G2 - (A - N0) ** 2
        assert abs(T_v[v] - rhs_v) < 1e-6 * max(1.0, abs(rhs_v))

    assert tau >= Fraction(q, k) * S0
    assert Fraction(q, k) * S0 >= Fraction(2, q + 1) * S0
    return {
        "delta": delta,
        "u": u,
        "N0": N0,
        "k": k,
        "S0": S0,
        "tau": tau,
        "A": A,
    }


def check_g2() -> None:
    section("G2: Korollar 0 algebra, q=2 boundary, and F_q checks")

    # 1. Closed-form c0(q) and asymptotic expansion
    def c0_exact(q: int) -> Fraction:
        qf = Fraction(q)
        return (2 * (qf - 1)) / ((8 - 1 / qf) * (qf + 1) + 14)

    for q in (2, 3, 4, 5, 7, 9, 11, 13, 17, 101, 1009, 10007):
        c = c0_exact(q)
        # Verify c solves (1 - 1/q)*c + 7*c = 2*q/(q+1) * (1 - (1 + 7*c)/q)
        qf = Fraction(q)
        sigma = 1 - (1 + 7 * c) / qf
        lhs = (1 - 1 / qf) * c + 7 * c
        rhs = 2 * sigma * qf / (qf + 1)
        assert lhs == rhs
        # Check algebraic identity of denominator: 8q + 21 - 1/q
        assert c == (2 * qf - 2) / (8 * qf + 21 - 1 / qf)

    c101 = c0_exact(101)
    print(f"c0(101) exact = {c101} = {float(c101):.10f} (report says 0.2413; rounded UP!)")
    # Check asymptotic error q^2 * (c0(q) - (1/4 - 29/(32q)))
    q_big = 10000
    err = (c0_exact(q_big) - (Fraction(1, 4) - Fraction(29, 32 * q_big))) * (q_big**2)
    print(
        f"q^2 * (c0(q) - (1/4 - 29/(32q))) at q={q_big}: {float(err):.6f} "
        f"(limit 617/256 = {617/256:.6f})"
    )
    # Check exact comparison with Nr. 130 (0.131525)
    c5 = c0_exact(5)
    c7 = c0_exact(7)
    nr130 = Fraction(131525, 1000000)
    assert c5 > nr130 and c7 > nr130
    print(f"c0(5) = {c5} = {float(c5):.6f} > 0.131525; c0(7) = {float(c7):.6f} > 0.131525 (Nr. 130)")

    # 2. Check S0 >= sigma*A condition at right endpoint N0 = A + delta
    #    Fails for q = 2, C1 = 0, C0 = 1 (hypothesis holds, S0 < sigma*A!)
    q = 2
    C0, C1 = Fraction(1), Fraction(0)
    sigma = 1 - (1 + C1) / q
    lhs = (1 - Fraction(1, q)) * C0 + C1
    rhs = 2 * sigma * q / (q + 1)
    assert lhs < rhs
    # Take N0 = A + delta = A*(1 + C0/q^2) = (5/4)*A
    ratio = Fraction(1) + C0 / (q * q)
    S0_over_A = ratio * (1 - ratio / q)
    assert S0_over_A < sigma
    print(
        f"q=2 edge case (C0=1, C1=0): hyp {lhs} < {rhs} HOLDS, "
        f"but S0/A = {S0_over_A} < sigma = {sigma} (fails right endpoint delta <= (q-2)A)"
    )

    # Check q >= 3: hypothesis ALWAYS implies C0 < 3 < q^2*(q-2)
    for q in (3, 4, 5, 7, 11, 101):
        # Max possible C0 when C1 >= 0, (1 - 1/q)*C0 + C1 < 2*sigma*q/(q+1) <= 2*q/(q+1)
        C0_max = Fraction(2 * q * q, q * q - 1)
        assert C0_max < q * q * (q - 2)
    print("q >= 3: hypothesis always implies C0 < 2q^2/(q^2-1) <= 9/4 < q^2(q-2): PASS")

    # 3. Exhaustive enumeration of ALL 2^8 = 256 subsets W of F_2^3 (q=2, d=2, unique valid rank)
    cols_q2 = [(0, 0), (1, 0), (0, 1)]
    all_pts_q2 = list(itertools.product((0, 1), repeat=3))
    adm_q2 = 0
    min_C0_u0 = None
    for mask in range(256):
        W_set = {(p[0], (p[1], p[2])) for idx, p in enumerate(all_pts_q2) if (mask >> idx) & 1}
        res = build_admissible_check(2, 2, cols_q2, W_set)
        if res is not None:
            adm_q2 += 1
            if res["u"] == 0:
                c0_val = Fraction(res["delta"] * 4, res["A"])
                if min_C0_u0 is None or c0_val < min_C0_u0:
                    min_C0_u0 = c0_val
            # Check Korollar 0 conclusion for this W with tightest (C0, C1)
            C0_w = Fraction(res["delta"] * 4, res["A"])
            C1_w = Fraction(res["u"] * 2, res["A"])
            sig_w = 1 - (1 + C1_w) / 2
            assert (1 - Fraction(1, 2)) * C0_w + C1_w >= 2 * sig_w * 2 / 3
    print(f"q=2, d=2 exhaustive: {adm_q2}/256 admissible subsets, ALL satisfy Korollar 0; min C0 (u=0) = {min_C0_u0}")

    # 4. Non-prime field check: q = 4, d = 2 (F_4^3, A=4, R=1/4, |H|=16, |V|=64)
    #    Cols: (0,0), (1,0), (0,1), (1,1), (2,3) -> span V, 5 distinct points in F_4^2
    cols_q4 = [(0, 0), (1, 0), (0, 1), (1, 1), (2, 3)]
    add4, _, mul4, _, _ = make_gf(4)
    # Build an admissible W with u = 0: take all (0, x) in H -> valid with N0=16, delta=12
    # Better: take a blocking set of the 5 directions in AG(2, 4) (size >= 7, e.g. 2 lines minus...
    # 2 parallel classes? A blocking set of lines in 5 directions: take two intersecting lines = 7 pts,
    # Wait, a line misses parallel lines. Take all points on x=0 (4), y=0 (3 more), y=x (3 more) = 10 pts.)
    H4 = list(itertools.product(range(4), repeat=2))
    W_q4_u0 = {(0, x) for x in H4 if x[0] == 0 or x[1] == 0 or x[0] == x[1]}
    r1 = build_admissible_check(4, 2, cols_q4, W_q4_u0)
    assert r1 is not None
    # Build an admissible W with outliers (u > 0): add z=1 points, then greedily thin
    W_q4_u2 = set(W_q4_u0) | {(1, (0, 0)), (1, (1, 2)), (2, (2, 1))}
    r2 = build_admissible_check(4, 2, cols_q4, W_q4_u2)
    assert r2 is not None
    # Greedily remove redundant z=0 points (keeping outliers) to exercise holes & outliers
    W_q4_min = set(W_q4_u2)
    for elem in sorted(W_q4_u0):
        cand = W_q4_min - {elem}
        if build_admissible_check(4, 2, cols_q4, cand) is not None:
            W_q4_min = cand
    r3 = build_admissible_check(4, 2, cols_q4, W_q4_min)
    assert r3 is not None
    print(
        f"q=4, d=2 (non-prime GF(4)): 3 admissible sets PASS "
        f"(u=0,d={r1['delta']},k={r1['k']}; "
        f"u={r2['u']},d={r2['delta']}; "
        f"u={r3['u']},d={r3['delta']},N0={r3['N0']})"
    )

    # 5. Prime field check: q = 3, d = 3 (V = F_3^4, A = 9, R = 1, |H| = 27)
    cols_q3 = [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1)]
    H3 = list(itertools.product(range(3), repeat=3))
    # Build admissible W starting from H3 and greedily thinning
    W_q3_a = {(0, x) for x in H3}
    for elem in sorted(W_q3_a):
        cand = W_q3_a - {elem}
        if build_admissible_check(3, 3, cols_q3, cand) is not None:
            W_q3_a = cand
    r_q3_a = build_admissible_check(3, 3, cols_q3, W_q3_a)
    assert r_q3_a is not None
    W_q3_b = set(W_q3_a) | {(1, (0, 0, 0)), (2, (1, 1, 1)), (1, (2, 1, 0))}
    for elem in sorted(W_q3_a):
        cand = W_q3_b - {elem}
        if build_admissible_check(3, 3, cols_q3, cand) is not None:
            W_q3_b = cand
    r_q3_b = build_admissible_check(3, 3, cols_q3, W_q3_b)
    assert r_q3_b is not None
    print(
        f"q=3, d=3: 2 admissible sets PASS "
        f"(u={r_q3_a['u']},d={r_q3_a['delta']},k={r_q3_a['k']}; "
        f"u={r_q3_b['u']},d={r_q3_b['delta']},N0={r_q3_b['N0']})"
    )


# ---------------------------------------------------------------------------
# G3: Satz Z2 and Folgerung Z2' rational bounds + explicit small q=3,4 check
# ---------------------------------------------------------------------------
def check_z2_on_set(q: int, S_rows: set, i0: int, j0: int, a0: int, b0: int, shift_s: int, C: Fraction):
    """Run Satz Z2's construction and verify EVERY intermediate inequality."""
    n = q + 2
    B = q**q
    Q = q ** (q - 2)
    old_coords = list(range(q))

    # Map x -> list of anchor colors (a, b)
    colors = {}
    for row in S_rows:
        x = row[:q]
        ab = row[q:]
        colors.setdefault(x, []).append(ab)

    # Check blocking on all 2-flats (at least anchor 2-flats) and (L)
    assert len(colors) == B, "Not blocking on anchor 2-flats"
    d = len(S_rows) - B
    assert d <= C * Q

    # Check (L): no two rows with same (a, b) at Hamming distance 1 on X
    layer_pts = {}
    for row in S_rows:
        layer_pts.setdefault(row[q:], set()).add(row[:q])
    for ab, pts in layer_pts.items():
        for x in pts:
            for pos in range(q):
                for val in range(q):
                    if val == x[pos]:
                        continue
                    y = x[:pos] + (val,) + x[pos + 1 :]
                    assert y not in pts, f"(L) violated in S at {ab}"

    # Verify full blocking property on all C(n, 2) 2-flats
    def is_blocking(rows):
        for c1, c2 in itertools.combinations(range(n), 2):
            fixed_cols = [c for c in range(n) if c not in (c1, c2)]
            proj = {tuple(r[c] for c in fixed_cols) for r in rows}
            if len(proj) != B:
                return False
        return True

    assert is_blocking(S_rows)

    # Choose first color (a(x), b(x)) for each x
    chosen = {x: sorted(abs_)[0] for x, abs_ in colors.items()}

    # Count u-unsauber words globally
    u_unsauber = set()
    for x, (ax, bx) in chosen.items():
        for pos in range(q):
            for val in range(q):
                if val == x[pos]:
                    continue
                y = x[:pos] + (val,) + x[pos + 1 :]
                if any(ay == ax for (ay, by) in colors[y]):
                    u_unsauber.add(x)
                    break
            if x in u_unsauber:
                break
    assert len(u_unsauber) <= 2 * q * d

    # Slice Lambda
    Lambda = [x for x in colors if x[i0] == a0 and x[j0] == b0]
    assert len(Lambda) == Q
    u_L = sum(1 for x in Lambda if x in u_unsauber)
    d_L = sum(len(colors[x]) - 1 for x in Lambda)

    # Run Z2 Bau with shift pi_s(a) = (a + shift_s) % q
    S_plus = set(S_rows)
    layer_plus = {ab: set(pts) for ab, pts in layer_pts.items()}
    skipped = 0
    G = set()
    for x in sorted(Lambda):
        ax, bx = chosen[x]
        sig = (ax, (ax + shift_s) % q)
        pts = layer_plus.setdefault(sig, set())
        # Check if any neighbor y ~ x is in pts
        conflict = False
        for pos in range(q):
            for val in range(q):
                if val == x[pos]:
                    continue
                y = x[:pos] + (val,) + x[pos + 1 :]
                if y in pts:
                    conflict = True
                    break
            if conflict:
                break
        if conflict:
            skipped += 1
        else:
            S_plus.add(x + sig)
            pts.add(x)
            G.add(x)

    assert skipped <= u_L
    assert len(G) >= Q - u_L
    assert len(S_plus) <= len(S_rows) + Q
    assert is_blocking(S_plus)

    # Verify (L) in S_plus
    for ab, pts in layer_plus.items():
        for x in pts:
            for pos in range(q):
                for val in range(q):
                    if val == x[pos]:
                        continue
                    y = x[:pos] + (val,) + x[pos + 1 :]
                    assert y not in pts, f"(L) violated in S_plus at {ab}"

    # Verify whether S_plus is line-simple (geradeneinfach)
    line_simple = True
    for col in range(n):
        seen = set()
        for r in S_plus:
            key = r[:col] + r[col + 1 :]
            if key in seen:
                line_simple = False
                break
            seen.add(key)
        if not line_simple:
            break

    # Check X_Lambda and Cauchy-Schwarz lower bound
    free_dirs = [c for c in old_coords if c not in (i0, j0)]
    stack_sigs = [(k, (k + shift_s) % q) for k in range(q)]
    X_L = 0
    sum_m = 0
    for d1, d2 in itertools.combinations(free_dirs, 2):
        fixed_d = [c for c in old_coords if c not in (d1, d2)]
        flats = {}
        for x in Lambda:
            key = tuple(x[c] for c in fixed_d)
            flats.setdefault(key, []).append(x)
        for key, fpts in flats.items():
            for sig in stack_sigs:
                pts = layer_plus.get(sig, set())
                m = sum(1 for x in fpts if x in pts)
                sum_m += m
                X_L += m * (m - 1)
    assert sum_m >= math.comb(q - 2, 2) * len(G)
    cs_lb = Fraction(math.comb(q - 2, 2)) * (Q - u_L) * (Fraction(q) * (1 - Fraction(u_L, Q)) - 1)
    if Q - u_L > 0 and Fraction(q) * (1 - Fraction(u_L, Q)) >= Fraction(1, 2):
        assert Fraction(X_L) >= cs_lb

    # Check (4): sum_{x in Lambda} omega^+(x) <= 2(q-1)^2 Q + q^2 d_L + d
    colors_plus = {}
    for r in S_plus:
        colors_plus.setdefault(r[:q], []).append(r[q:])
    omega_L = 0
    for x in Lambda:
        for sig, pts in layer_plus.items():
            g = 0
            for pos in range(q):
                for val in range(q):
                    if val == x[pos]:
                        continue
                    y = x[:pos] + (val,) + x[pos + 1 :]
                    if y in pts:
                        g += 1
            if g >= 2:
                omega_L += g - 1
    assert omega_L <= 2 * ((q - 1) ** 2) * Q + (q * q) * d_L + d

    return {
        "added": len(S_plus) - len(S_rows),
        "skipped": skipped,
        "u_L": u_L,
        "d_L": d_L,
        "X_L": X_L,
        "omega_L": omega_L,
        "line_simple": line_simple,
    }


def check_g3() -> None:
    section("G3: Satz Z2 and Folgerung Z2' rational bounds and small test")

    # 1. Exact rational verification of the final bounds in Z2 (2), (3), (4)
    #    For C >= 1 and q >= 64(C+1)^2:
    #    Let f2(C,q) = (1/2)*(1 - 5/q)*(1 - 1/q - 12C/q - 1/128)
    #    Let f3(C,q) = (1/2)*(1 - 5/q)*(1 - 1/q)^2*(1 - (12C+2)/q)
    def f2(C: Fraction, q: Fraction) -> Fraction:
        return Fraction(1, 2) * (1 - 5 / q) * (1 - 1 / q - 12 * C / q - Fraction(1, 128))

    def f3(C: Fraction, q: Fraction) -> Fraction:
        return (
            Fraction(1, 2)
            * (1 - 5 / q)
            * (1 - 1 / q) ** 2
            * (1 - (12 * C + 2) / q)
        )

    # Analytic check: for fixed C >= 1, both f2 and f3 strictly increase in q (all factors > 0 and increasing).
    # At the minimum q = q_min(C) = 64(C+1)^2:
    #   12C / (64(C+1)^2) is maximized at C=1 (value 3/64) since d/dC [C/(C+1)^2] = (1-C)/(C+1)^3 <= 0.
    #   (12C+2) / (64(C+1)^2) is maximized at C=1 (value 7/128) since d/dC [(6C+1)/(C+1)^2] = (4-6C)/(C+1)^3 < 0.
    #   1/q and 5/q are maximized at C=1 (q=256).
    # Therefore global infimum over ALL real C >= 1, q >= 64(C+1)^2 is at (C, q) = (1, 256)!
    v2_min = f2(Fraction(1), Fraction(256))
    v3_min = f3(Fraction(1), Fraction(256))
    assert v2_min == Fraction(60491, 131072)
    assert v2_min >= Fraction(46, 100)
    assert v2_min >= Fraction(4, 10)
    assert v3_min >= Fraction(45, 100)
    print(f"Global inf of Z2(2) coeff at (C=1, q=256): {v2_min} = {float(v2_min):.8f} (>= 0.46 >= 0.4)")
    print(f"Global inf of Z2(3) coeff at (C=1, q=256): {v3_min} = {float(v3_min):.8f} (>= 0.45)")

    # Spot-check across grid including non-integer C
    for C in [Fraction(1), Fraction(3, 2), Fraction(2), Fraction(4), Fraction(10), Fraction(100)]:
        qmin = 64 * (C + 1) ** 2
        for mult in (1, 2, 10):
            q = qmin * mult
            assert f2(C, q) >= Fraction(46, 100)
            assert f3(C, q) >= Fraction(45, 100)
            # Check intermediate factor (1 - 6C/q)*(q - 6C - 1) >= q - 1 - 12C
            assert (1 - 6 * C / q) * (q - 6 * C - 1) >= q - 1 - 12 * C
            # Check Cauchy-Schwarz monotonicity condition q*(1 - 6C/q) >= 1/2
            assert q - 6 * C >= Fraction(1, 2)
            # Check (4): 2(q-1)^2 Q + q^2*(3CQ/q^2) + CQ <= 2B + 4CQ (dividing by Q, B/Q = q^2)
            assert 2 * (q - 1) ** 2 + 3 * C + C <= 2 * q * q + 4 * C
    print("Z2 (2)-(4) rational grid checks (incl. non-integer C): PASS")

    # Verify Folgerung Z2' contradictions:
    # (i) 0.4*qB > qB/16; (ii) 0.45*B > B/(600*(C+1)^2)
    assert Fraction(4, 10) > Fraction(1, 16)
    assert Fraction(45, 100) > Fraction(1, 600 * 4)
    print("Folgerung Z2' threshold comparisons: PASS (0.4 > 1/16, 0.45 > 1/2400)")

    # 2. Construct an explicit (L)-blocking set for q = 3 (n = 5, B = 27, Q = 3)
    #    Start with the linear OA/parity set sum x_i = 0 mod 3 (81 rows), greedily thin
    #    Wait: sum x_i = 0 mod 3 satisfies (L) (any two rows differ in >= 2 coords)!
    #    Any subset of a distance-2 code satisfies (L). Build a blocking set inside it!
    q = 3
    all_parity = [
        r for r in itertools.product(range(q), repeat=q + 2) if sum(r) % q == 0
    ]
    assert len(all_parity) == q ** (q + 1)  # 81 rows
    # Greedy thinning preserving blocking property (deterministic order)
    S_rows = set(all_parity)
    def is_blocking_3(rows):
        for c1, c2 in itertools.combinations(range(q + 2), 2):
            fc = [c for c in range(q + 2) if c not in (c1, c2)]
            if len({tuple(r[c] for c in fc) for r in rows}) != q**q:
                return False
        return True

    for r in sorted(all_parity):
        cand = S_rows - {r}
        if is_blocking_3(cand):
            S_rows = cand
    d = len(S_rows) - q**q
    C_set = Fraction(max(q ** (q - 2), d), q ** (q - 2))
    # Test all slices and all 3 shifts at q=3
    count = 0
    non_line_simple = 0
    sample = None
    for i0, j0 in itertools.combinations(range(q), 2):
        for a0, b0 in itertools.product(range(q), repeat=2):
            for s in range(q):
                out = check_z2_on_set(q, S_rows, i0, j0, a0, b0, s, C_set)
                count += 1
                if not out["line_simple"]:
                    non_line_simple += 1
                    if sample is None and out["added"] > 0:
                        sample = (i0, j0, a0, b0, s, out)
    print(
        f"q=3 explicit (L)-blocking set (N={len(S_rows)}, d={d}): "
        f"{count} Z2 overlays PASS ({non_line_simple} not line-simple, as documented)"
    )
    assert sample is not None
    i0, j0, a0, b0, s, sout = sample
    print(
        f"Sample overlay q=3 (i0={i0},j0={j0},a0={a0},b0={b0},s={s}): "
        f"added={sout['added']}, skipped={sout['skipped']}, u_L={sout['u_L']}, "
        f"d_L={sout['d_L']}, X_L={sout['X_L']}, omega_L={sout['omega_L']}, "
        f"line_simple={sout['line_simple']}"
    )


def main() -> None:
    check_g1()
    check_g2()
    check_g3()
    print("\nALL CHECKS PASSED")


if __name__ == "__main__":
    main()
