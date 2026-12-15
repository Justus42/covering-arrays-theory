#!/usr/bin/env python3
"""Volle lineare Huelle L = {y in F_q^r : sum y = 0}: Punkte, Flaechen, 3-Flachs.

Gemeinsames Hilfsmodul fuer exakt.py und maxn.py.  Nur Standardbibliothek
(plus Koerpermodul aus scripts/fernziel/packung).
"""
import sys
from itertools import product, combinations

sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402


class Huelle:
    def __init__(self, q, r):
        K = Koerper(q)
        self.K, self.q, self.r = K, q, r
        pts = []
        for y in product(range(q), repeat=r - 1):
            s = 0
            for v in y:
                s = K.add[s][v]
            pts.append(y + (K.neg[s],))
        self.pts = pts
        self.idx = {p: i for i, p in enumerate(pts)}
        self.typen = list(combinations(range(r), 2))
        # Flaechen: (typ, rest) -> Liste der Punktindizes
        fl = {}
        for n, p in enumerate(pts):
            for t, (i, j) in enumerate(self.typen):
                key = (t,) + tuple(p[k] for k in range(r) if k not in (i, j))
                fl.setdefault(key, []).append(n)
        self.flaechen = list(fl.values())
        self.ftyp = [k[0] for k in fl]
        fid = {k: n for n, k in enumerate(fl)}
        # Flaeche je Punkt und Typ
        self.fdurch = [[fid[(t,) + tuple(p[k] for k in range(r) if k not in ij)]
                        for t, ij in enumerate(self.typen)] for p in pts]
        # aeussere Punkte: Kugeln B(a) als Listen von Punktindizes
        kug = {}
        for n, p in enumerate(pts):
            for i in range(r):
                for t in range(1, q):
                    a = p[:i] + (K.add[p[i]][t],) + p[i + 1:]
                    kug.setdefault(a, []).append(n)
        self.kugeln = list(kug.values())  # nur Kugeln mit >= 1 Punkt von L (alle)

    def schneiden(self, t, s):
        a, b = self.typen[t], self.typen[s]
        return t != s and len(set(a) & set(b)) == 1
