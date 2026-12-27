"""Satz P: Varianzidentitaet exakt, (P2)/(P3) als Zahlen, Korollar-Z0-Schwelle."""
import random
from fractions import Fraction as Fr
from math import comb, isqrt
from gf import Config


def check(C, name):
    p = C.p
    L0 = len(C.sec)
    N = p * p + p + 1
    s = list(C.s.values())
    assert sum(s) == (p + 1) * L0
    assert sum(x * x for x in s) == p * L0 + L0 * L0
    mu = Fr((p + 1) * L0, N)
    var = sum((x - mu) ** 2 for x in s)
    assert var == p * L0 * (1 - Fr(L0, N))
    low = sum(1 for x in s if x < mu / 2)
    assert low <= 4 * p * L0 / mu ** 2
    p2 = min(Fr(L0), Fr(4 * p * N * N, (p + 1) ** 2 * L0) + Fr(2 * N, p + 1))
    # (P3): p2 <= 6 p^{3/2}  <=>  p2^2 <= 36 p^3 (ganzzahlig, ohne Wurzel)
    assert p2 ** 2 <= 36 * p ** 3
    zl = max((sum(1 for z in C.Z if (l[0]*z[0]+l[1]*z[1]+l[2]*z[2]) % p == 0) for l in C.pts), default=0)
    return f"{name} p={p} L0={L0} |Z|={len(C.Z)} max|Z∩l|={zl} var ok, #s<mu/2={low}, P2/B_d={float(p2):.1f} <= 6p^1.5={6*p**1.5:.1f}"


def main():
    rng = random.Random(4711)
    for p in (5, 7, 11, 13, 17, 19, 23):
        Ks = [("kubik", [(1, t, t ** 3 % p) for t in range(p)]),
              ("kegel-1", [(1, t, t * t % p) for t in range(p)]),
              ("p-1+1", [(1, t, 0) for t in range(p - 1)] + [(0, 0, 1)]),
              ("2geraden", [(1, t, pow(t, (p + 1) // 2, p)) for t in range(p)])]
        for i in range(3):
            while True:
                K = [(1, x, rng.randrange(p)) for x in range(p)]
                try:
                    Ks.append((f"zufall{i}", K)); Config(K, p); break
                except AssertionError:
                    Ks.pop()
        for name, K in Ks:
            print(check(Config(K, p), name))
    # (P3) fuer alle L0 (nicht nur realisierte): Maximum ueber L0 des min{...}
    for p in range(3, 150):
        N = p * p + p + 1
        for L0 in range(1, N + 1):
            v = min(Fr(L0), Fr(4 * p * N * N, (p + 1) ** 2 * L0) + Fr(2 * N, p + 1))
            if v ** 2 > 36 * p ** 3:
                raise AssertionError((p, L0))
    print("(P3) min{...} <= 6 p^{3/2} fuer alle 3 <= p < 150 und alle 1 <= L0 <= N")
    # Korollar Z0: kleinste p mit C(p+d,2) > 6 B_d p^{3/2}, Vergleich mit (48 B_d)^2
    for d in (1, 2, 3, 4):
        B = comb(d + 1, 2)
        p = 2
        while not (comb(p + d, 2) ** 2 > 36 * B * B * p ** 3):
            p += 1
        print(f"Z0 d={d}: C(p+d,2) > 6B_d p^{3/2} erstmals bei p={p}; Dots hinreichende Schwelle (48B_d)^2={(48*B)**2}")


if __name__ == "__main__":
    main()
