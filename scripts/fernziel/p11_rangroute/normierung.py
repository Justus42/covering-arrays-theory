#!/usr/bin/env python3
"""Sind alle zyklenfreien Netze vom Translationstyp bei p = 11 vom Typ Z(11)?

Z(11) wird als Menge von Abbildungen f_g: F_p -> F_p geschrieben (Punkte (x, y), Klassen y - f_g(x)).
Alle Normierungen (Wahl von f_i -> 0, f_j -> id, des Basispunkts x0 und des Erzeugers der Translationsgruppe)
von Z(11) und seinen 4-Teilnetzen werden erzeugt und mit den
Listen aus translation.py (132 normierte 4-Netze, 44 normierte 5-Netze) verglichen.
"""
import itertools
import numpy as np
import translation as T

p = 11


def z_maps():
    """Z(11) als Abbildungen: die p Punkte von S werden beliebig mit x = 0..p-1 nummeriert (s_0 = 0),
    f_g(x) = -lambda_g(s_x). Die Klasse c_g = tau + lambda_g(s) ist dann y - f_g(x) mit y = tau."""
    import familie_z as Z
    cls, S = Z.family(p)
    Q = sorted({x * x % p for x in range(1, p)})
    assert S[0] == (0, 0)
    return [tuple((-(g * u + pow(g, -1, p) * w)) % p for (u, w) in S) for g in Q]


def normalizations(F):
    out = set()
    for i, j in itertools.permutations(range(len(F)), 2):
        for x0 in range(p):
            h = [tuple((f[(x + x0) % p] - F[i][(x + x0) % p] - f[x0] + F[i][x0]) % p for x in range(p)) for f in F]
            g = h[j]                                   # Permutation mit g(0) = 0
            if len(set(g)) != p:
                return None
            ginv = [0] * p
            for x in range(p):
                ginv[g[x]] = x
            hh = [tuple(f[ginv[x]] for x in range(p)) for f in h]
            assert hh[i] == tuple([0] * p) and hh[j] == tuple(range(p))
            for u in range(1, p):                      # Wahl des Erzeugers der Translationsgruppe: f -> u f(x/u)
                ui = pow(u, -1, p)
                out.add(frozenset(tuple(u * f[ui * x % p] % p for x in range(p)) for t, f in enumerate(hh) if t not in (i, j)))
    return out


def enumerated(k):
    orth = T.orthomorphisms(p)
    A = np.array(orth, dtype=np.int16)
    adj = [set() for _ in orth]
    for i in range(len(orth)):
        D = (A[i + 1:] - A[i]) % p
        good = np.nonzero((np.sort(D, axis=1) == np.arange(p)).all(axis=1))[0]
        for j in good:
            adj[i].add(i + 1 + int(j)); adj[i + 1 + int(j)].add(i)
    zero = tuple([0] * p); ident = tuple(range(p))
    cl = [(i,) for i in range(len(orth))]
    for _ in range(k - 3):
        cl = [c + (j,) for c in cl for j in set.intersection(*(adj[i] for i in c)) if j > c[-1]]
    res = set()
    for c in cl:
        F = [zero, ident] + [orth[i] for i in c]
        if not any(T.collinear(F[a], F[b], F[d], p) for a, b, d in itertools.combinations(range(len(F)), 3)):
            res.add(frozenset(orth[i] for i in c))
    return res


def main():
    F = z_maps()
    n5 = normalizations(F)
    n4 = set()
    for Tt in itertools.combinations(range(5), 4):
        n4 |= normalizations([F[t] for t in Tt])
    e5, e4 = enumerated(5), enumerated(4)
    print(f"p = 11: Normierungen von Z(11): {len(n5)}; aufgezaehlte zyklenfreie 5-Netze: {len(e5)}; gleich: {n5 == e5}")
    print(f"p = 11: Normierungen der 4-Teilnetze von Z(11): {len(n4)}; aufgezaehlte zyklenfreie 4-Netze: {len(e4)}; gleich: {n4 == e4}")
    assert n5 == e5 and n4 == e4


if __name__ == "__main__":
    main()
