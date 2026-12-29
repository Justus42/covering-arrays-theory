#!/usr/bin/env python3
"""Gegenlese Nachtrag 332, §2 (Satz J, Vierstrahlfamilie), unabhaengig von families.py.

(a) f_c(x) = x^(3j+1) + c x^(j+1), j = (p-1)/4: Kernmenge Z direkt im Graphchart
    (affiner Punkt in Z <=> p-1 verschiedene Steigungen zu den K-Punkten), alle c,
    p in {13, 17, 29, 37, 41, 53, 61}. Zaehlt affine Kernpunkte. Unabhaengig von (J).
(b) Nebenklassenzahlen N(C1, C2) = #{u : u in C1, 1-u in C2} fuer Index r = 3, 4, 6
    ueber diskrete Logarithmen, gegen die untere Schranke (J):
        r^2 N >= p - 2 - 3(r-1) - (r-1)(r-2) sqrt(p).
(c) Betrag der Jacobi-Summen numerisch (Kontrolle der Standardeingaenge): |J(chi,psi)|^2
    = p fuer chi, psi, chi psi nichttrivial; = 1 sonst (ausser beide trivial).
"""
import cmath
import math
from collections import Counter


def prim_root(p):
    for g in range(2, p):
        if all(pow(g, (p - 1) // q, p) != 1 for q in {q for q in range(2, p) if (p - 1) % q == 0
                                                      and all(q % r for r in range(2, int(q ** .5) + 1))}):
            return g


def affine_Z(f, p, inv):
    n = 0
    for x0 in range(p):
        for y0 in range(p):
            if y0 == f[x0]:
                continue
            seen = set()
            ok = True
            for x in range(p):
                if x == x0:
                    continue
                s = (f[x] - y0) * inv[(x - x0) % p] % p
                if s in seen:
                    ok = False
                    break
                seen.add(s)
            n += ok
    return n


def part_a():
    for p in (13, 17, 29, 37, 41, 53, 61):
        j = (p - 1) // 4
        inv = [0] + [pow(i, -1, p) for i in range(1, p)]
        hist = Counter()
        hits = []
        for c in range(p):
            f = [(pow(x, 3 * j + 1, p) + c * pow(x, j + 1, p)) % p for x in range(p)]
            for x in range(1, p):
                w = pow(x, j, p)
                assert f[x] == x * w * (w * w + c) % p
            n = affine_Z(f, p, inv)
            hist[n] += 1
            if n:
                hits.append((c, n))
        print(f"(a) p={p}: affine Kernpunkte je c {sorted(hist.items())}; c mit affinen Kernpunkten {hits}")


def part_b():
    for r in (3, 4, 6):
        for p in (13, 19, 31, 37, 43, 61, 67, 73, 97, 109, 139, 157, 181, 193, 241, 277, 313, 337, 397, 409):
            if (p - 1) % r:
                continue
            g = prim_root(p)
            lg = {}
            x = 1
            for e in range(p - 1):
                lg[x] = e
                x = x * g % p
            N = Counter()
            for u in range(2, p):
                N[lg[u] % r, lg[(1 - u) % p] % r] += 1
            mn = min(N.get((a, b), 0) for a in range(r) for b in range(r))
            bound = (p - 2 - 3 * (r - 1) - (r - 1) * (r - 2) * math.sqrt(p)) / r ** 2
            assert mn >= bound - 1e-9
            print(f"(b) r={r} p={p}: min N={mn}, Schranke (J)={bound:.3f}"
                  + ("  [(J) > 0]" if bound > 0 else ""))


def part_c():
    for p, r in ((13, 4), (37, 6), (61, 4), (97, 6)):
        g = prim_root(p)
        lg = {}
        x = 1
        for e in range(p - 1):
            lg[x] = e
            x = x * g % p
        z = cmath.exp(2j * math.pi / r)
        res = Counter()
        for a in range(r):
            for b in range(r):
                J = sum(z ** ((a * lg[u] + b * lg[(1 - u) % p]) % r) for u in range(2, p))
                if a == 0 and b == 0:
                    assert abs(J - (p - 2)) < 1e-6
                    continue
                m2 = abs(J) ** 2
                exp = p if (a and b and (a + b) % r) else 1
                assert abs(m2 - exp) < 1e-6
                res[exp] += 1
        print(f"(c) p={p} r={r}: Jacobi-Betraege bestaetigt, Anzahl |J|^2=p: {res[p]}, |J|=1: {res[1]}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
