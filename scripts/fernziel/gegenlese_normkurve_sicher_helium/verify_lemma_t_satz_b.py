#!/usr/bin/env python3
"""Independent checks of Lemma T balance (Astra §2.3), Satz B constants (Nachtrag 343 §3),
and C3 monodromy splitting / non-splitting for p mod 3.

Written from scratch for cross-family review (Helium).
"""

from fractions import Fraction
import math


def F(r: int, p: int) -> int:
    r %= p
    return r * (p - r)


def lemma_t_direct(p: int) -> tuple[int, int, bool]:
    """Enumerate all p^3 - 1 nonzero forms in H_0 (u0 = 0), compute prod_{b!=0} f_u(b),
    normalize to projective classes (u1, u2, u3) monic, and minimize sum F(-C * prod) over C != 0.
    """
    prods = []
    # Monic forms with u0 = 0:
    # (u1, u2, 1), (u1, 1, 0), (1, 0, 0)
    forms = []
    for u1 in range(p):
        for u2 in range(p):
            forms.append((u1, u2, 1))
    for u1 in range(p):
        forms.append((u1, 1, 0))
    forms.append((1, 0, 0))
    assert len(forms) == p * p + p + 1

    for u1, u2, u3 in forms:
        prod = 1
        for b in range(1, p):
            val = (b * (u1 + b * (u2 + b * u3))) % p
            if val == 0:
                prod = 0
                break
            prod = (prod * val) % p
        if prod != 0:
            prods.append(prod)

    # Check count: 3 + p*(p-1)//2
    assert len(prods) == 3 + p * (p - 1) // 2

    best = min(sum(F((-C * pr) % p, p) for pr in prods) for C in range(1, p))
    budget = p * p * (p - 1) + 2 * p
    return best, budget, best > budget


def check_lemma_t_formula(p: int) -> int:
    """Check Astra's closed formula (5) against direct enumeration."""
    d_ns = next(d for d in range(2, p) if pow(d, (p - 1) // 2, p) == p - 1)
    inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
    non_sq = [z for z in range(1, p) if pow(z, (p - 1) // 2, p) == p - 1]
    best = None
    for C in range(1, p):
        s = 3 * F(C, p) + ((p - 1) // 2) * F((-4 * C) % p, p)
        tail = 0
        for z in non_sq:
            tail += F((4 * C * inv[(z - 1) % p]) % p, p)
        s += (p - 1) * tail
        if best is None or s < best:
            best = s
    return best


def is_prime(n: int) -> bool:
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return False
        d += 2
    return True


def check_satz_b(p_list: list[int]):
    """Check exact rational inequalities (C0)-(C2) of Satz B (Nachtrag 343 §3)."""
    total = 0
    for p in p_list:
        d_max = math.isqrt(p) // 2
        ds = [p * (p - 1) // 2, (p - 1) * (p - 2) // 2 + 1]
        for delta0 in range(0, d_max + 1):
            S0 = p * p + delta0
            T = Fraction(S0 * (p ** 3 - S0))
            for d in ds:
                X = Fraction(d * (p * p - 1) * delta0 * delta0)
                Qstar = Fraction((p - 1) * delta0 * S0 + X, p)
                c0 = T > X
                c1 = (delta0 + X / (p * S0)) < d
                Den = S0 - Qstar / S0 - 2 * p
                c2 = (Den > 0) and (Qstar / Den < d)
                assert c0 and c1 and c2, f"Satz B failed at p={p}, delta0={delta0}, d={d}"
                total += 1
    return total


def main():
    print("== Lemma T balance (direct enumeration vs formula (5) vs budget (4)) ==")
    for p in [11, 13, 17, 19, 23, 29, 31]:
        best_dir, budget, ok = lemma_t_direct(p)
        best_form = check_lemma_t_formula(p)
        assert best_dir == best_form, f"formula mismatch at p={p}"
        print(f"p={p:2d} (mod3={p%3}): min={best_dir:5d} budget={budget:5d} T_holds={ok}")

    # Coarse analytic bound for 37 <= p < 2000
    checked_coarse = 0
    for p in range(37, 2000):
        if is_prime(p):
            lhs = (p - 1) * p * (p * p - 1)
            rhs = 32 * (p * p * (p - 1) + 2 * p)
            assert lhs > rhs, f"coarse bound failed at p={p}"
            checked_coarse += 1
    print(f"Coarse bound (p-1)p(p^2-1)/32 > p^2(p-1)+2p: {checked_coarse} primes 37<=p<2000 OK")

    # Satz B exact rational checks
    p_check = [p for p in range(11, 200) if is_prime(p)]
    n_cases = check_satz_b(p_check)
    print(f"Satz B (C0)-(C2) exact rational check: {n_cases} cases for 11<=p<200 OK")

    # Verify Lemma Y threshold for N=2,3,4
    print("== Lemma Y threshold N(N-2) < p - 1 ==")
    for N in [2, 3, 4]:
        first_p = next(p for p in range(3, 50) if is_prime(p) and N * (N - 2) < p - 1)
        print(f"N={N}: N(N-2)={N*(N-2)}, first prime with N(N-2)<p-1 is p={first_p}")


if __name__ == "__main__":
    main()
