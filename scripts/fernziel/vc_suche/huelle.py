#!/usr/bin/env python3
"""Lineare lateinische Huelle L = {x in F_q^r : sum x_i = 0} mit 2-Flaechen.

Eigenstaendig (nur Standardbibliothek); unabhaengig von stufe4/kugel.py.
Flaeche vom Typ {i, j} durch x: die q Punkte von L, die ausserhalb von
i, j mit x uebereinstimmen.
"""
from itertools import combinations, product


def koerper(q):
    """Additions- und Multiplikationstafel von F_q, q in {2,3,4,5,7,8,9,11}."""
    if all(q % d for d in range(2, q)):
        return ([[(a + b) % q for b in range(q)] for a in range(q)],
                [[(a * b) % q for b in range(q)] for a in range(q)])
    p, h, mod = {4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 9: (3, 2, [1, 0])}[q]
    # Element = Ziffern (a0, a1, ...) zur Basis p; Reduktion x^h = -(mod)
    # mod: x^2 = x + 1 (q=4), x^3 = x + 1 (q=8), x^2 = -1 (q=9)
    def zif(a):
        return [(a // p ** i) % p for i in range(h)]

    def zahl(v):
        return sum(c * p ** i for i, c in enumerate(v))

    red = {4: [1, 1], 8: [1, 1, 0], 9: [p - 1, 0]}[q]  # x^h = sum red_i x^i

    def m(a, b):
        A, B = zif(a), zif(b)
        c = [0] * (2 * h - 1)
        for i in range(h):
            for j in range(h):
                c[i + j] = (c[i + j] + A[i] * B[j]) % p
        for k in range(2 * h - 2, h - 1, -1):
            t, c[k] = c[k], 0
            for i in range(h):
                c[k - h + i] = (c[k - h + i] + t * red[i]) % p
        return zahl(c[:h])

    add = [[zahl([(x + y) % p for x, y in zip(zif(a), zif(b))])
            for b in range(q)] for a in range(q)]
    mul = [[m(a, b) for b in range(q)] for a in range(q)]
    return add, mul


class Huelle:
    def __init__(self, q, r):
        self.q, self.r = q, r
        self.add, self.mul = koerper(q)
        add = self.add
        self.neg = [add[a].index(0) for a in range(q)]
        L = []
        for x in product(range(q), repeat=r):
            t = 0
            for c in x:
                t = add[t][c]
            if t == 0:
                L.append(x)
        self.L = L
        self.idx = {x: n for n, x in enumerate(L)}
        self.typen = list(combinations(range(r), 2))
        self.flaechen = []          # Liste von Punktlisten
        self.ftyp = []              # Typindex je Flaeche
        self.fl_von = [[None] * len(self.typen) for _ in L]
        for t, (i, j) in enumerate(self.typen):
            seen = {}
            for n, x in enumerate(L):
                key = tuple(c for k, c in enumerate(x) if k not in (i, j))
                if key not in seen:
                    seen[key] = len(self.flaechen)
                    self.flaechen.append([])
                    self.ftyp.append(t)
                f = seen[key]
                self.flaechen[f].append(n)
                self.fl_von[n][t] = f
        assert all(len(F) == q for F in self.flaechen)
        assert len(self.flaechen) == len(self.typen) * q ** (r - 2)

    def summe(self, x):
        t = 0
        for c in x:
            t = self.add[t][c]
        return t

    def nachbarn_aussen(self, c):
        """B(c) fuer c ausserhalb von L: die r Punkte von L im Abstand 1."""
        s = self.summe(c)
        B = []
        for i in range(self.r):
            y = list(c)
            y[i] = self.add[y[i]][self.neg[s]]
            B.append(self.idx[tuple(y)])
        return B

    def ist_ueberdeckung(self, S):
        S = set(S)
        return all(any(n in S for n in F) for F in self.flaechen)

    def e(self, S):
        return len(set(S)) - self.q ** (self.r - 2)


def schreibe(pfad, H, S, kopf=""):
    with open(pfad, "w") as f:
        f.write(f"# q={H.q} r={H.r} |S|={len(S)} e={H.e(S)} {kopf}\n")
        for n in sorted(S):
            f.write(" ".join(map(str, H.L[n])) + "\n")


def lies(pfad):
    pts, q, r = [], None, None
    for z in open(pfad):
        if z.startswith("#"):
            for w in z.split():
                if w.startswith("q="):
                    q = int(w[2:])
                if w.startswith("r="):
                    r = int(w[2:])
            continue
        if z.strip():
            pts.append(tuple(map(int, z.split())))
    return q, r, pts
