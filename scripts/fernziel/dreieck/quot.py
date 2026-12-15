#!/usr/bin/env python3
"""Quotientenmodell psi: F_q^r -> F_q^c, u_i = psi(e_i) (Lemma Q, Kugel-Bericht §1).

Punkte von F_q^c in Produktreihenfolge (wie gen.py), Geraden je Richtung
u_i - u_j (projektiv zusammengefasst, mit der Menge der Paare {i,j}), Kopien
z - delta P.  Nur Standardbibliothek.
"""
import random
import sys
from itertools import product, combinations

sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402


def parse_P(spez, K, c, r, seed=0):
    q = K.q
    if spez == 'f2':          # Punkte von F_2^c (Bitmuster), die ersten r
        P = [tuple((n >> s) & 1 for s in range(c)) for n in range(2 ** c)]
        return P[:r]
    if spez.startswith('f2ohne'):   # F_2^c ohne die Punkte mit Nummern ...
        weg = set(int(v) for v in spez[6:].split(','))
        P = [tuple((n >> s) & 1 for s in range(c)) for n in range(2 ** c) if n not in weg]
        assert len(P) == r, (len(P), r)
        return P
    if spez == 'zufall':      # keine drei kollinear
        rnd = random.Random(seed)
        while True:
            P = [tuple(rnd.randrange(q) for _ in range(c)) for _ in range(r)]
            if len(set(P)) == r and keine_drei_kollinear(K, P):
                return P
    return [tuple(int(v) for v in t.split(',')) for t in spez.split(';')]


def sub(K, a, b):
    return tuple(K.add[x][K.neg[y]] for x, y in zip(a, b))


def normiere(K, d):
    for v in d:
        if v:
            iv = K.inv[v]
            return tuple(K.mul[iv][x] for x in d)
    raise ValueError("Nullrichtung")


def keine_drei_kollinear(K, P):
    for a, b, c in combinations(P, 3):
        if normiere(K, sub(K, b, a)) == normiere(K, sub(K, c, a)):
            return False
    return True


class Quot:
    def __init__(self, q, c, r, P):
        K = Koerper(q)
        self.K, self.q, self.c, self.r, self.P = K, q, c, r, P
        self.pts = list(product(range(q), repeat=c))
        self.idx = {p: n for n, p in enumerate(self.pts)}
        # Richtungen
        richt = {}
        for i, j in combinations(range(r), 2):
            d = normiere(K, sub(K, P[i], P[j]))
            richt.setdefault(d, []).append((i, j))
        self.richt = list(richt.items())   # [(d, [paare])]
        # Geraden je Richtung; gerade_durch[n][ri] = Geradennummer
        self.geraden, self.grichtung = [], []
        self.gdurch = [[None] * len(self.richt) for _ in self.pts]
        for ri, (d, _) in enumerate(self.richt):
            for n, p in enumerate(self.pts):
                if self.gdurch[n][ri] is not None:
                    continue
                g = []
                for t in range(q):
                    y = tuple(K.add[a][K.mul[t][b]] for a, b in zip(p, d))
                    g.append(self.idx[y])
                for m in g:
                    self.gdurch[m][ri] = len(self.geraden)
                self.geraden.append(g)
                self.grichtung.append(ri)
        # Kopien z - delta P
        self.kopien = []
        for z in self.pts:
            for dl in range(1, q):
                self.kopien.append([self.idx[sub(K, z, tuple(K.mul[dl][x] for x in u))]
                                    for u in P])

    def ist_matching(self, paare):
        ecken = [v for pr in paare for v in pr]
        return len(ecken) == len(set(ecken))

    def zaehle(self, C):
        Cs = set(C)
        unbedeckt = sum(1 for g in self.geraden if not any(m in Cs for m in g))
        from collections import Counter
        Nk = Counter(sum(m in Cs for m in k) for k in self.kopien)
        m = len(Cs) - self.q ** (self.c - 1)
        N2 = sum(v for k, v in Nk.items() if k >= 2)
        return dict(m=m, unbedeckt=unbedeckt, Nk=dict(sorted(Nk.items())), N2=N2,
                    ratio=(N2 / m if m else None))
