#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026) zu R3_TQ_M4_CHATGPT.md (Auftrag E). Nach dem Text neu implementiert.

E1: OOOO-Konstruktion S = R x T (q = 9, 15, 21): jede achsenparallele 2-Ebene in [q]^4 hat q+1 Punkte
    mit Projektionen (2r, 2r); |S| = q^2(q+1); Ueberschuss q^2 je 3-Schnitt.
E2: Hilfsbaustein A4/A5 (Paarindex 4/5, volle Dreierprojektionen).
E3: Zertifikat E9 bei q = 9 (Intervallinstanz): Maximum ueber zulaessige Tripel und Summenschranke 42.
E4: Paritaetslemma: Restklassenmuster zulaessiger Tripel (vollstaendig fuer q = 9, 15, 21).
"""
from collections import Counter, defaultdict
from itertools import combinations, combinations_with_replacement, product

A4 = {tuple(map(int, w)) for w in """0001 0012 0020 0022 0100 0102 0111 0121 0200 0210 0211 0222
1000 1002 1011 1020 1101 1110 1112 1122 1201 1212 1220 1221
2002 2010 2011 2021 2101 2110 2120 2122 2200 2202 2212 2221""".split()}
A5 = set(product(range(3), repeat=4)) - A4
I2 = list(combinations(range(4), 2))
I3 = list(combinations(range(4), 3))


def check_inner(T, r, idx):
    ok = len(T) == r * r * idx
    for I in I2:
        c = Counter(tuple(w[i] for i in I) for w in T)
        ok &= len(c) == r * r and set(c.values()) == {idx}
    for I in I3:
        ok &= len({tuple(w[i] for i in I) for w in T}) == r ** 3
    return ok


def inner(r):
    if r % 3:  # Fall 3 teilt r nicht: K = Z/r, c = 3
        H = {(x, y, z, (-2 * x - y + 3 * z) % r) for x, y, z in product(range(r), repeat=3)}
        J = set()
        for e in range(1, (r + 1) // 2 + 1):
            J |= {(x, y, (x + y) % r, (x + 2 * y + e) % r) for x, y in product(range(r), repeat=2)}
        assert not H & J
        return H | J
    s = r // 3
    assert s % 3
    T = set()
    for d, x, y in product(range(s), repeat=3):
        b = (x, y, (x + y + d) % s, (x + 2 * y + 3 * d) % s)
        for a in (A5 if d < (s + 1) // 2 else A4):
            T.add(tuple(a[i] * s + b[i] for i in range(4)))
    return T


def ooooo(q):
    r = q // 3
    R = {w for w in product(range(3), repeat=4) if sorted(Counter(w).values()) == [2, 2]}
    T = inner(r)
    okT = check_inner(T, r, (3 * r + 1) // 2)
    S = {tuple(r * a[i] + b[i] for i in range(4)) for a in R for b in T}
    ok = okT and len(R) == 18 and len(S) == q * q * (q + 1)
    for I in I2:
        J = [i for i in range(4) if i not in I]
        B = defaultdict(list)
        for w in S:
            B[tuple(w[i] for i in I)].append(tuple(w[j] for j in J))
        for v in product(range(q), repeat=2):
            L = B[v]
            ok &= (len(L), len({x for x, _ in L}), len({y for _, y in L})) == (q + 1, 2 * r, 2 * r)
    for i in range(4):
        c = Counter(w[i] for w in S)
        ok &= set(c.values()) == {q * (q + 1)}  # 3-Schnitt: q(q+1) Punkte, Ueberschuss q^2
    return ok


def cert9():
    g = [-8, 4, 4, 4, -2, -2, 4, 4, 4]
    h = {(1, 1): -12, (8, 8): -12, (3, 4): -6, (5, 6): -6, (0, 0): 8, (4, 5): 3}
    B = {0, 1, 2, 7, 8}
    vals = []
    for w in combinations_with_replacement(range(9), 3):
        if all((w[i] + w[j]) % 9 in B for i, j in combinations(range(3), 2)):
            vals.append(sum(g[x] for x in w) + sum(h.get((w[i], w[j]), 0) for i, j in combinations(range(3), 2)))
    allowed_pairs = all((u + v) % 9 in B for u, v in h)
    lower = 24 * sum(g) + 6 * (-12) * 2 + 12 * (-6) * 2 + 3 * 8 + 6 * 3
    return len(vals), max(vals), lower, allowed_pairs


def parity(q):
    A2 = {x for x in range(q) if x % 3 == 0} | {1}
    allowed = [w for w in product(range(q), repeat=3)
               if all((w[i] + w[j]) % q not in A2 for i, j in combinations(range(3), 2))]
    pats = Counter(tuple(sorted(x % 3 for x in w)) for w in allowed)
    return len(allowed), sorted(pats)


if __name__ == "__main__":
    out = []
    out.append(f"E2 A4/A5: Paarindex 4 bzw. 5 und volle Dreierprojektionen: "
               f"{check_inner(A4, 3, 4) and check_inner(A5, 3, 5)}")
    for q in (9, 15, 21):
        out.append(f"E1 OOOO q={q}: alle 6 q^2 Ebenen (q+1, 2r, 2r), |S| = q^2(q+1), 3-Schnitte q(q+1): {ooooo(q)}")
    n, mx, lower, ap = cert9()
    out.append(f"E3 Zertifikat q=9: {n} zulaessige Tripel, Maximum {mx} (<= 0 verlangt), Summenschranke {lower} (> 0), "
               f"Paare zulaessig: {ap}")
    for q in (9, 15, 21):
        na, pats = parity(q)
        out.append(f"E4 q={q} (A2 = Restklasse 0 und Wert 1, s = 0): {na} zulaessige Tripel, Restklassenmuster {pats}")
    print("\n".join(out))
