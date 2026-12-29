"""Lemma T bei Ueberschuss delta (Normkurve, Korang 4). Nur Standardbibliothek.

(a) Bilanz (5) gegen das Budget p(Sigma m^2 - p) mit Sigma m^2 <= p^2+delta+delta^2,
    durch Aufzaehlung aller Formen u mit u(k_0)=0, fuer alle Primzahlen 5..61.
    Ausgabe: Minimum (5), Budgets fuer delta=1, 2 (scharf: p^2+6, ohne
    Ausnahmespalte: p^2+4) und das groesste delta, fuer das (5) das Budget schlaegt.
(b) Asymptotik: (p-1)p(p^2-1)/32 > p^3-p^2+(d^2+d)p fuer d = floor(sqrt p)
    und alle Primzahlen 37 <= p < 5000; groesstes zulaessiges d bei einigen p.
(c) p = 13, Ausnahmefall (i) (z1 != z2, z1-z2 auf der Spaltenachse a, keine
    W-Punkte auf der Achse): volle Varianz ueber P(E*) mit M_{p-1} = C * N_a.
"""
from itertools import product
from math import isqrt


def primes(lo, hi):
    return [n for n in range(max(lo, 2), hi)
            if all(n % d for d in range(2, isqrt(n) + 1))]


def F(x, p):
    x %= p
    return x * (p - x)


def dist_H0(p):
    """Verteilung von prod_{b!=0} f_u(b) ueber P(H_0)."""
    dist = {}
    for u1, u2, u3 in product(range(p), repeat=3):
        if (u1, u2, u3) == (0, 0, 0):
            continue
        pr = 1
        for b in range(1, p):
            pr = pr * ((u1*b + u2*b*b + u3*b*b*b) % p) % p
        dist[pr] = dist.get(pr, 0) + 1
    assert all(v % (p - 1) == 0 for v in dist.values())
    return {k: v // (p - 1) for k, v in dist.items() if k}


def part_a():
    print("(a) Bilanz (5) gegen Budget p(Sigma m^2 - p), alle Formen in H_0")
    print("    p | min(5) | B(d=1) | B(d=2,+4) | B(d=2,+6) | d_max")
    for p in primes(5, 62):
        nz = dist_H0(p)
        assert sum(nz.values()) == 3 + p*(p - 1)//2
        best = min(sum(c * F(C*k, p) for k, c in nz.items()) for C in range(1, p))
        B = lambda s: p*(p*p + s - p)       # s = Sigma m^2 - p^2
        dmax = -1
        d = 0
        while best > B(d + d*d):
            dmax = d
            d += 1
        flag = []
        flag.append("T1" if best > B(2) else "-")
        flag.append("T2" if best > B(6) else ("T2*" if best > B(4) else "-"))
        print(f"   {p:3d} | {best:7d} | {B(2):7d} | {B(4):7d} | {B(6):7d} | {dmax:4d}  {' '.join(flag)}")


def part_b():
    bad = []
    for p in primes(37, 5000):
        d = isqrt(p)
        lhs = (p - 1) * p * (p*p - 1)
        if not lhs > 32 * (p**3 - p*p + (d*d + d)*p):
            bad.append(p)
    print(f"(b) grobe Schranke mit d=floor(sqrt p), 37<=p<5000: Ausnahmen {bad}")
    for p in (37, 101, 1009, 4999):
        lhs = (p - 1) * p * (p*p - 1)
        d = 0
        while lhs > 32 * (p**3 - p*p + ((d+1)**2 + d + 1)*p):
            d += 1
        print(f"    p={p}: groesstes d mit grober Schranke = {d} (sqrt p = {p**0.5:.1f})")


def part_c():
    p = 13
    dist = {}
    for u in product(range(p), repeat=4):
        if not any(u):
            continue
        pr = 1
        for b in range(1, p):
            pr = pr * ((u[0] + u[1]*b + u[2]*b*b + u[3]*b**3) % p) % p
        dist[pr] = dist.get(pr, 0) + 1
    assert all(v % (p - 1) == 0 for v in dist.values())
    nz = {k: v // (p - 1) for k, v in dist.items() if k}
    best = min(sum(c * F(C*k, p) for k, c in nz.items()) for C in range(1, p))
    budget = p*p*(p*p + 4 - 1)
    print(f"(c) p=13 Ausnahmefall (i): min_C Sum_[u] F(C N_0(u)) = {best}, "
          f"Budget p^2(Sigma mu^2 - 1) = {budget}: "
          f"{'Widerspruch' if best > budget else 'kein Widerspruch'}")
    budget2 = p*p*(p*p + 6 - 1)
    print(f"    dieselbe Summe gegen Budget bei z1=z2 (Sigma mu^2 = p^2+6): {budget2}: "
          f"{'Widerspruch' if best > budget2 else 'kein Widerspruch'} (nur |A|=1)")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
