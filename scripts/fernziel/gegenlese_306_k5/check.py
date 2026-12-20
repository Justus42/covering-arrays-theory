#!/usr/bin/env python3
"""Pruefer zur Abnahme der Gegenlese Nr. 306 / K5 (Nachtrag 115). Nur Standardbibliothek.

A: Nr. 306 Par. 1 und Lochbilanz am q=4-Array von Dot, unabhaengig ueber rohe Paarabstaende gezaehlt
   (inkl. der in nahpaarmasse/check.py fehlenden Einzelpruefungen; Heliums Zahlen N_v, n_uv, n_2).
B: Heliums Umformung der Lochbilanz und die Folgerung d/Q >= 2(q-1)/(q+1+2/q^2), exakt in Q.
C: Schwellen aus K6 (Satz 3b-Ungleichung, Nr. 287, q >= 6).
"""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def drop(x, J):
    return tuple(a for i, a in enumerate(x) if i not in J)


def build():
    q = 4
    L = ((0, 1, 2, 3), (1, 0, 3, 2), (2, 3, 1, 0), (3, 2, 0, 1))

    def colour(x):
        h = x[0]
        for a in x[1:]:
            h = L[h][a]
        return h
    S = {x for x in product(range(q), repeat=q + 2) if colour(x) == 0 and sum(map(bool, x)) > 1}
    masks = list(combinations(range(q + 2), 2))
    G = {J: Counter(drop(x, J) for x in S) for J in masks}
    for x in sorted(S):
        if all(G[J][drop(x, J)] > 1 for J in masks):
            S.remove(x)
            for J in masks:
                G[J][drop(x, J)] -= 1

    def holes(T):
        cov = set()
        for x in T:
            cov.add(x)
            for i in range(q + 2):
                for v in range(q):
                    cov.add(x[:i] + (v,) + x[i + 1:])
        return [x for x in product(range(q), repeat=q + 2) if x not in cov]
    H = holes(S)
    T = S | {x for x in H if x[:3] == (0, 0, 0) and colour(x) == 0}
    return q, S, T, holes


def measure(q, S, H0):
    B, Q, d = q**q, q**(q - 2), len(S) - q**q
    u, v = q, q + 1
    n = Counter()
    for x, y in combinations(S, 2):
        D = tuple(i for i in range(q + 2) if x[i] != y[i])
        assert len(D) > 1                       # geradeneinfach
        if len(D) == 2:
            n[D] += 1
    n2 = sum(n.values())
    Nv = sum(c for D, c in n.items() if v in D and u not in D)
    nuv = n[(u, v)]
    w = {x: c - 1 for x, c in Counter(x[:q] for x in S).items() if c > 1}
    D = Counter()
    for x, a in w.items():
        for y, b in w.items():
            D[sum(s != t for s, t in zip(x, y))] += a * b
    assert D[0] == 2 * nuv - d
    assert q * D[0] + D[1] <= q * (2 * Nv - q * d)
    assert 2 * Nv <= q * q * d
    assert 2 * D[2] <= q * q * (q - 1) * (2 * Nv - q * d)
    assert D[2] <= comb(q, 2) * (q - 1) ** 2 * D[0]
    for k, coeff in ((2, lambda r: comb(q - r, 2 - r) if r <= 2 else 0),
                     (4, lambda r: comb(q - r, 4 - r) if r <= 4 else 0)):
        tot = lin = 0
        for J in combinations(range(q), k):
            f = Counter()
            for x, a in w.items():
                f[drop(x, J)] += a
            tot += sum(c * c for c in f.values())
            lin += sum(f.values())
        assert tot == sum(coeff(r) * D[r] for r in range(q + 1)) and lin == comb(q, k) * d
    assert 2 * n2 <= q * comb(q + 2, 2) * d
    slack = 2 * n2 - (q - 1) * B - (q * q + q - 1) * d
    assert 0 <= H0 <= slack
    print(f"  N={len(S)} H_0={H0} N_v={Nv} n_uv={nuv} n_2={n2} d/Q={d / Q:.3f}")


print("A: q=4, vorher / nachher")
q, S, T, holes = build()
for X in (S, T):
    measure(q, X, len(holes(X)))

print("B: Lochbilanz")
for q in range(3, 200):
    for C in (F(1), F(2), F(7, 3), F(50)):
        B = F(q) ** q
        d = C * B / q**2
        lhs = q * comb(q + 2, 2) * d - (q - 1) * B - (q * q + q - 1) * d
        assert lhs == ((C - 2) / 2 * q + (C + 2) / 2 + C / q**2) * B
    Cmin = F(2 * (q - 1)) / (q + 1 + F(2, q * q))
    assert (Cmin - 2) / 2 * q + (Cmin + 2) / 2 + Cmin / q**2 == 0
    if q in (3, 4, 5, 6, 10, 50, 199):
        print(f"  q={q}: d/Q >= {float(Cmin):.4f}")
    assert Cmin > F(1, 2**11)                    # Nachtrag 114: kleines K braucht C < 2^-11

print("C: Schwellen fuer K5")


def box(q, c):                                  # True: fehlende Zeile ausgeschlossen (Satz 3b)
    M = comb(c, 2) if c >= 3 else 2
    return q * (q - 1) * (q - 2 - (c - 1) ** 2) > 6 * M * (q - 2)


for c in range(2, 400):
    thr = {2: 6, 3: 8}.get(c, (c - 1) ** 2 + 6)
    assert all(box(q, c) for q in range(thr, thr + 300))
    assert thr >= c + c.bit_length() - 1 + 2 and thr >= 6
    assert (c - 1) ** 2 + 6 >= c + max(5, c.bit_length() + 1)
    if c <= 5:
        print(f"  c={c}: benutzte Schwelle {thr}, Box-Ungleichung ab q={min(q for q in range(4, 99) if all(box(r, c) for r in range(q, 400)))}")
print("ALLES OK")
