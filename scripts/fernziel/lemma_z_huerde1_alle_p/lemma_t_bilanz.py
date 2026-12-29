"""Lemma T (Astra, Nachtrag 345, §2.3) for both residue classes of p mod 3.

Python 3.9+, standard library only, deterministic.

(c) For every projective form u with u(k_0) = 0 (u0 = 0) compute
    P(u) = prod_{b != 0} f_u(b) directly (no case distinction), then
    min over C != 0 of  sum_{[u]} F(C * P(u)),  F(r) = r (p - r) for the least
    non-negative residue r, and compare with the budget (4): p^2 (p-1) + 2p.
    Lemma T follows iff the minimum exceeds the budget.
(d) The analytic bound of §2.3, (p-1) * p * s (s+1) / 8 with s = (p-1)/2,
    against the budget, for all primes 37 <= p < 20000.
"""
from itertools import product


def primes(lo, hi):
    return [n for n in range(max(lo, 2), hi)
            if all(n % d for d in range(2, int(n ** 0.5) + 1))]


def balance(p):
    prods = []
    for u1, u2, u3 in product(range(p), repeat=3):
        v = (u1, u2, u3)
        if v == (0, 0, 0):
            continue
        lead = next(x for x in v if x)
        if lead != 1:
            continue  # one representative per projective class
        pr = 1
        for b in range(1, p):
            pr = pr * ((u1 * b + u2 * b * b + u3 * b ** 3) % p) % p
            if pr == 0:
                break
        if pr:
            prods.append(pr)
    best = None
    for C in range(1, p):
        tot = 0
        for pr in prods:
            r = C * pr % p
            tot += r * (p - r)
        best = tot if best is None else min(best, tot)
    budget = p * p * (p - 1) + 2 * p
    return len(prods), best, budget


def main():
    print("(c) Bilanz (5) gegen Budget (4), alle Formen in H_0 aufgezaehlt")
    print(" p  p%3  beitragende Formen  min(5)  Budget(4)  T folgt")
    for p in [5, 7, 11, 13, 17, 19, 23, 29, 31]:
        n, best, budget = balance(p)
        exp = 3 + p * (p - 1) // 2
        assert n == exp, (p, n, exp)
        print(f"{p:2d}  {p % 3}   {n:6d}  {best:8d}  {budget:8d}  "
              f"{'ja' if best > budget else 'nein'}")
    bad = []
    ps = primes(37, 20000)
    for p in ps:
        s = (p - 1) // 2
        # analytic lower bound: (p-1) * p s (s+1) / 8, compared via 8x
        if (p - 1) * p * s * (s + 1) <= 8 * (p * p * (p - 1) + 2 * p):
            bad.append(p)
    n2 = sum(1 for p in ps if p % 3 == 2)
    print(f"(d) grobe Schranke fuer {len(ps)} Primzahlen 37 <= p < 20000 "
          f"(davon {n2} mit p = 2 mod 3): "
          f"{'gilt ueberall' if not bad else 'verletzt bei ' + str(bad)}")


if __name__ == "__main__":
    main()
