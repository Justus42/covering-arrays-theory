"""k4: Independent checks of section 7 (rank-8 scaling and 3x4 Hankel matrix)
and exact constant-dependence checks for sections 1-6.
"""
from fractions import Fraction
from itertools import combinations, product
from math import ceil

from feld_gf import PrimeField, curve_pt, det, rank, vec_comb


def check_scaling_table():
    """Verify exact exponents in §7 for r = 6, 7, 8, 9 (n = r - 2)."""
    print("k4_scaling_table:")
    for r in (6, 7, 8, 9):
        n = r - 2
        exp_N = n - 2                 # total weight DN = D q^{n-2}
        exp_E_one_eq = n * (n - 5)    # Astra's 1-eq-per-y_j bound: (q^{n-2})^n / (q^3)^n = q^{n(n-5)}
        c = max(1, n - 4)             # codimension of affine secant cone {s v_k + t v_l}
        t_min = ceil(n / c)           # min pairs to reach n equations
        exp_E_codim = t_min * (n - 5) # best codim bound: (q^{n-2})^t / (q^3)^t = q^{t(n-5)}
        exp_sec5_per_pair = n - 3     # avg heavy lines per (i,j) in §5: qN / q^2 = q^{n-3}
        print(
            f"  r={r} n={n} exp_DN={exp_N} exp_E_1eq={exp_E_one_eq} "
            f"codim={c} t_min={t_min} exp_E_codim={exp_E_codim} exp_sec5_pair={exp_sec5_per_pair}"
        )
        if r == 7:
            assert exp_N == 3 and exp_E_one_eq == 0 and exp_sec5_per_pair == 2
        if r == 8:
            assert exp_N == 4 and exp_E_one_eq == 6 and exp_E_codim == 3 and exp_sec5_per_pair == 3


def check_rank8_hankel_3x4(q):
    """In F_q^6 (r=8, n=6), check that the 3x4 Hankel matrix on s*v(k)+t*v(l) has rank 2
    and all 4 maximal 3x3 minors vanish.
    """
    F = PrimeField(q)
    for k, l in combinations(range(q), 2):
        vk = curve_pt(F, k, 6)
        vl = curve_pt(F, l, 6)
        for s, t in [(1, 1), (1, q - 1), (2, 3)]:
            x = vec_comb(F, s, vk, t, vl)
            H = [
                [x[0], x[1], x[2], x[3]],
                [x[1], x[2], x[3], x[4]],
                [x[2], x[3], x[4], x[5]],
            ]
            assert rank(F, H) == 2
            for cols3 in combinations(range(4), 3):
                sub = [[H[i][j] for j in cols3] for i in range(3)]
                assert det(F, sub) == 0
    print(f"k4_rank8_hankel3x4 q={q} rank_always_2=True all_4_minors_zero=True")


def check_exact_rational_constants():
    """Verify §3-§5 exact constant inequalities depend only on C and a (not q)."""
    for a in [Fraction(1, 2), Fraction(1, 10), Fraction(1, 100)]:
        b = a / 2
        eps0 = a / 10  # Astra takes 0 < eps0 < a/10
        # §3: w(L) >= aq => w(M) >= w(L) - eps*q > bq
        assert a - eps0 > b
        # §3: two heavy lines (>= bq) give R_j >= bq > eps0*q
        assert b > eps0
        # §4: Zentrenlemma threshold b^2/8 (from b^2/4 - 1/q)
        eps_z = (b * b) / 8
        assert eps_z > 0
        # §5: parallel kl-plane contradiction: 2m - 2*eps*q >= m + 2*eps*q + a*q/4 for m >= a*q
        # <=> m >= 4*eps*q + a*q/4, holds since a - (4*eps0 + a/4) = (3/4 - 4/10)*a = 7/20 * a > 0
        assert a > 4 * eps0 + a / 4
        # §5: beta = 1/20, |K_L| >= 9/10 q => deg_avg <= 2*(1/20)/(9/10) = 1/9,
        # so at least (9/10 - 1/9) q = 71/90 q > q/2 lines meet at one point.
        assert Fraction(9, 10) - (2 * Fraction(1, 20)) / Fraction(9, 10) > Fraction(1, 2)
    # §6: explicit exception bound 4^5 * (2D / (alpha*beta))^5
    for C, alpha, beta in [(Fraction(1, 1), Fraction(1, 4), Fraction(1, 20))]:
        D = 2 * C
        bound = (4 ** 5) * (2 * D / (alpha * beta)) ** 5
        assert bound > 0
    print(f"k4_constants_ok=True sample_lemmaR_bound={int(bound)}")


def main():
    check_scaling_table()
    for q in (7, 11):
        check_rank8_hankel_3x4(q)
    check_exact_rational_constants()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
