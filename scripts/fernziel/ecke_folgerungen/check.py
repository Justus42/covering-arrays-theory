"""Exact rational checks for explicit thresholds (Part A) and R2 > 2 (Part B)."""

from fractions import Fraction as F
from math import comb, isqrt


def ceil_div(a, b):
    return (a + b - 1) // b


def ceil_frac(x):
    return ceil_div(x.numerator, x.denominator)


def sqrt_ub(x, scale=10**15):
    """Exact rational upper bound on sqrt(x) for x >= 0."""
    assert x >= 0
    num = x.numerator * scale * scale
    den = x.denominator
    k = isqrt(num // den)
    if k * k * den < num:
        k += 1
    return F(k, scale)


def P(q, t):
    return comb(t + 2, 2) * (F(q, 2) + F(8 * (q - 1), t))


def f315(q, t):
    return F((q - 1) * (t + 1 - q), P(q, t) + t + 1)


def g313(q, t):
    n = t + 2
    return F(105 * (q - 1) * (n - q - 1), 104 * q * comb(n, 2) + 105 * (n - 1))


def Q4(q, t):
    """Exact value of 4 * (2*q*(q-1)*(t+1-q) - (P(q,t) + t + 1))."""
    return 4 * (2 * q * (q - 1) * (t + 1 - q) - (P(q, t) + t + 1))


def poly_4tQ(a, b):
    """Exact polynomial in q for 4*t*Q(q, t) with t = a*q + b."""
    def add(p, r):
        m = max(len(p), len(r))
        return [(p[i] if i < len(p) else F(0)) + (r[i] if i < len(r) else F(0)) for i in range(m)]

    def sub(p, r):
        return add(p, [-c for c in r])

    def mul(p, r):
        res = [F(0)] * (len(p) + len(r) - 1)
        for i, x in enumerate(p):
            for j, y in enumerate(r):
                res[i + j] += x * y
        return res

    q_p = [F(0), F(1)]
    qm1 = [F(-1), F(1)]
    t_p = [F(b), F(a)]
    tp1 = add(t_p, [F(1)])
    tp2 = add(t_p, [F(2)])
    tp3 = add(t_p, [F(3)])
    inner = sub(
        sub(
            sub(
                mul([F(8)], mul(q_p, mul(qm1, sub(tp1, q_p)))),
                mul(q_p, mul(tp2, tp1)),
            ),
            mul([F(16)], mul(qm1, tp3)),
        ),
        mul([F(4)], tp1),
    )
    return sub(mul(t_p, inner), mul([F(32)], qm1))


def shift_poly(poly, h):
    return [
        sum(c * comb(j, i) * h**(j - i) for j, c in enumerate(poly) if j >= i)
        for i in range(len(poly))
    ]


def verify_part_a():
    # 1. Algebraic identities and explicit error term
    for q in range(2, 30):
        t2 = 2 * q - 2
        assert Q4(q, t2) == 4 * q**3 - 46 * q**2 + 16 * q + 4
        for t in range(q, 3 * q + 1):
            den4 = 4 * (P(q, t) + t + 1)
            assert den4 == q * t**2 + 19 * q * t + 50 * q - 12 * t - 44 + F(32 * (q - 1), t)
            beta = F(t, q)
            assert Q4(q, t) == (
                q**3 * (8 * (beta - 1) - beta**2)
                - q**2 * (27 * beta - 16)
                - q * (58 - 12 * beta)
                + 44
                - F(32 * (q - 1), t)
            )
            # Explicit error bound on q * f315(q, t) without o(1)
            main = 4 * (beta - 1) / (beta * beta)
            lb1 = main * (1 - F(1, q) - F(19, beta * q) - F(50, beta * beta * q * q))
            lb2 = main - F(20, q) - F(50, q * q)
            assert q * f315(q, t) >= lb1 >= lb2

    # 2. Check t = 2q - 2 exact threshold q = 12
    assert Q4(11, 20) == -62 < 0
    assert Q4(12, 22) == 484 > 0
    assert all(Q4(q, 2 * q - 2) > 0 for q in range(12, 200))
    # Special case: q = 10, t = 21 and q = 11, t = 21 (for alpha = 11/6, 15/8)
    assert 2 * 11 * f315(11, 21) == F(9240, 9077) > 1
    assert 2 * 10 * f315(10, 19) < 1
    assert 2 * 10 * f315(10, 21) > 1

    print("Part A: identities and error bounds OK")
    print("alpha | decimal | q0 | h_poly | q0_cf | q0_check_prev")

    # 3. Verify explicit (alpha, q0) pairs for Delta(t, t+2, q) >= (1/2)*q^{t-1}, all t >= ceil(alpha*q), q >= q0
    pairs = [
        (F(15, 8), 11),   # Nr. 313: q0 = 283
        (F(11, 6), 11),   # Nr. 313: q0 = 1129
        (F(3, 2), 15),
        (F(4, 3), 25),
        (F(13, 10), 27),
        (F(5, 4), 41),
        (F(6, 5), 106),
        (F(59, 50), 323),
        (F(47, 40), 801),
        (F(293, 250), 6437),
    ]
    for a, q0 in pairs:
        p0 = poly_4tQ(a, 0)
        p2 = poly_4tQ(F(2), -2)
        c_end = ceil_frac(F(2) / (2 - a))
        # Find minimal shift h >= max(12, c_end) with strictly positive coeffs for both endpoints
        lo, hi = max(12, c_end), 100000
        while lo < hi:
            mid = (lo + hi) // 2
            if all(c > 0 for poly in (p0, p2) for c in shift_poly(poly, mid)):
                hi = mid
            else:
                lo = mid + 1
        h = lo
        assert all(c > 0 for poly in (p0, p2) for c in shift_poly(poly, h))

        # Check closed-form q0_cf: h(a) - (27a - 16)/q - (58 - 12a)/q^2 >= 0 and q >= max(12, c_end)
        ha = 8 * (a - 1) - a * a
        c1 = 27 * a - 16
        c2 = 58 - 12 * a
        q_cf = max(12, c_end)
        while ha - F(c1, q_cf) - F(c2, q_cf * q_cf) < 0:
            q_cf += 1
        assert h <= q_cf

        # Exact verification for every integer q in [q0, h - 1]
        for q in range(q0, h):
            t0 = ceil_frac(a * q)
            t_hi = max(t0, 2 * q - 2)
            assert 2 * q * f315(q, t0) >= 1, (a, q, t0)
            assert 2 * q * f315(q, t_hi) >= 1, (a, q, t_hi)
            # If t0 > 2q - 2, slicing from t0 works since 2q*f315(q, t0) >= 1

        # Verify minimality: q0 - 1 fails at ceil(a*(q0-1)) or at 2*(q0-1)-2
        qp = q0 - 1
        t0p = ceil_frac(a * qp)
        val_prev = min(2 * qp * f315(qp, t0p), 2 * qp * f315(qp, max(t0p, 2 * qp - 2)))
        assert val_prev < 1, (a, qp, float(val_prev))

        # Verify a wide sample of q >= h directly (in addition to exact concavity + shift proof)
        for q in (h, h + 1, 2 * h, 10 * h, 100001):
            if q >= h:
                t0 = ceil_frac(a * q)
                assert 2 * q * f315(q, t0) >= 1
                assert 2 * q * f315(q, 2 * q - 2) >= 1

        print(f"{str(a):>7s} | {float(a):.5f} | {q0:4d} | {h:6d} | {q_cf:5d} | {float(val_prev):.6f}")

    # 4. Direct comparison with Nr. 313
    print("\nComparison Nr. 315 vs Nr. 313 (value of 2*q*bound at t = ceil(alpha*q)):")
    for a, q_list in [
        (F(15, 8), [11, 12, 282, 283, 1001]),
        (F(11, 6), [11, 12, 1128, 1129, 2001]),
        (F(6, 5), [105, 106, 1129, 10001]),
    ]:
        for q in q_list:
            t = ceil_frac(a * q)
            v315 = 2 * q * f315(q, t)
            v313 = 2 * q * g313(q, t)
            print(f"  a={str(a):>4s}, q={q:5d}, t={t:5d}: 315={float(v315):.6f}, 313={float(v313):.6f}")

    # 5. Also check threshold for t = ceil(alpha*q) at q0 = 12 (what smallest alpha works at q = 12?)
    t_min_12 = min(t for t in range(12, 25) if 2 * 12 * f315(12, t) >= 1)
    assert t_min_12 == 21
    print(f"\nSmallest t with 2q*f315(q,t) >= 1 at q = 12: t = {t_min_12} (t/q = {float(F(t_min_12, 12)):.4f})")
    # Check at q = 10001, t = ceil(1.1716 * q)
    assert 2 * 100001 * f315(100001, ceil_frac(F(11716, 10000) * 100001)) > 1


def verify_part_b_case(d1, d2, c, q0):
    """Exact rational proof check of Theorem B for given (d1, d2, c, q0)."""
    M = max(F(4) / d1, F(1) / d2)
    eps_q = F(1, q0)

    # 1. Global Markov contradiction for all odd q >= q0
    markov_ub = M * (c / (2 + c) + F(20, q0) + F(4, q0 * q0))
    assert markov_ub < 1, (c, q0, float(markov_ub))

    # 2. Local parameters
    eta = 6 * d2 / (1 - d1)
    assert 0 < eta < F(3, 2)

    # Case A: kappa_C <= 1 (Typ 1)
    rho1 = sqrt_ub(eta / 2)
    tau1 = 6 * eta + rho1 + eps_q
    a1_min = F(1, 2) - tau1 - rho1 / 2
    a1_max = F(1, 2) + rho1 + tau1 / 2
    assert a1_min > 0
    mu1_min = 1 - eta / a1_min
    assert mu1_min > F(1, 2)
    sigma1 = 2 * eta / a1_min
    assert a1_min - sigma1 > 0
    assert 4 * (a1_min - sigma1) - eps_q > 1
    denom_k1 = 1 - 2 * eta / (3 * a1_min)
    assert denom_k1 > 0
    t1_hi = (F(1, 2) + 3 * sigma1) / denom_k1
    assert t1_hi <= 1

    # Case B: kappa_C > 1 (Typ 2)
    k_max = 2 / (1 - F(2, 3) * eta)
    rho2 = sqrt_ub(eta * k_max / 2)
    tau2 = 6 * eta + rho2 + eps_q
    a2_min = F(1, 2) - tau2 - rho2 / 2
    a2_max = F(1, 2) + rho2 + tau2 / 2
    assert a2_min > 0
    mu2_min = 1 - eta / a2_min
    assert mu2_min > F(1, 2)
    sigma2 = 2 * eta * k_max / a2_min
    z2_max = eta * k_max / a2_min
    assert a2_min - sigma2 > 0
    assert (a2_max + 3 * sigma2 + z2_max) / mu2_min < 1
    t2_lo = 4 * (a2_min - sigma2) - eps_q

    # 3. Separation of Typ 1 and Typ 2 across all four projections of Q
    assert t1_hi < (1 - d1) * t2_lo

    # 4. Typ 1 contradiction
    kQ_max_1 = t1_hi / (1 - d1)
    gsum_min = F(3, 2) - 3 * eta - 3 * sigma1 - F(3, 2) * eps_q
    assert a1_min - sigma1 - d1 * kQ_max_1 > F(1, 2) * kQ_max_1 + eps_q
    t1_outside = 4 * (1 + kQ_max_1 - gsum_min) + d1 * kQ_max_1
    assert t1_outside < 1 - 3 * eps_q

    # 5. Typ 2 contradiction (using L'_x, L'_y, L'_z avoiding (x0, y0, z0))
    missing_lines = 6 * eta + 6 * sigma2 + 2 * (eta / a2_min) * k_max + 3 * eps_q
    kQ_max_2 = k_max / (1 - d1)
    t2_lhs = (1 - mu2_min * (1 - d1)) * kQ_max_2
    t2_rhs = 2 * (1 - missing_lines - d1 * kQ_max_2) - 2 * eps_q
    assert t2_lhs < t2_rhs

    print(
        f"Part B OK: c={c} ({float(c):.4f}), d1={d1}, d2={d2}, q0={q0} | "
        f"markov={float(markov_ub):.6f}, t1_hi={float(t1_hi):.5f}, t2_lo_s={float((1-d1)*t2_lo):.5f}, "
        f"t1_out={float(t1_outside):.5f}<{float(1-3*eps_q):.5f}, "
        f"t2={float(t2_lhs):.5f}<{float(t2_rhs):.5f}"
    )


def verify_part_b():
    print("\nPart B: checking global Markov inequality and exact certificates")
    # Verify algebraic bound on E[A/4 + B] for q = 3..200 and all c in {1/1000, 1/500}
    for c in (F(1, 1000), F(1, 500)):
        for q in range(3, 201):
            n = q + 2
            b = 1 + n * (q - 1)
            K = 2 * comb(q + 1, 2) * (F(q, 2) + 8) + q
            exact_ub = F(2 * (n * K + F(b, q)), n * q**2 * (q + 1)) - F(
                2 * (q**3 - b), n * q * (q + 1) * (2 + c)
            )
            simple_ub = c / (2 + c) + F(20, q) + F(4, q * q)
            assert exact_ub <= simple_ub
            # Also check exact K > q^2*(q+1)/2
            assert 2 * K > q**2 * (q + 1)
            # And exact q^3 - b = (q - 1)^2 * (q + 1) > 0
            assert q**3 - b == (q - 1)**2 * (q + 1) > 0

    # Two certified parameter sets (all inequalities checked with exact Fractions + sqrt_ub):
    verify_part_b_case(F(1, 200), F(1, 1200), F(1, 1000), 60001)
    verify_part_b_case(F(1, 250), F(1, 1000), F(1, 500), 21000001)


def main():
    verify_part_a()
    verify_part_b()
    print("\nALL EXACT RATIONAL CHECKS PASSED")


if __name__ == "__main__":
    main()
