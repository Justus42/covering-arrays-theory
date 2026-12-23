#!/usr/bin/env python3
"""Zentralkollineationen einer projektiven Ebene aus der Geradenliste (STAERKE5-SCHICHT).

Eine Ebene ist eine Liste von Geraden (Punktlisten).  Fuer einen Punkt V werden alle
Zentralkollineationen mit Zentrum V bestimmt: Elationen (Achse durch V) und Homologien (Achse
nicht durch V).  Jede Kandidatenabbildung wird aus Zentrum, Achse und einem Punktpaar P -> P'
konstruiert und danach an allen Geraden als Kollineation geprueft.  Nur Standardbibliothek.
"""
from array import array


class Ebene:
    def __init__(self, geraden):
        self.g = [list(x) for x in geraden]
        self.n = n = len(geraden)
        self.q = len(geraden[0]) - 1
        self.lin = [array('i', [-1]) * n for _ in range(n)]   # array statt Liste: Ordnung 81 braucht sonst GB
        for L, pts in enumerate(self.g):
            for a in pts:
                row = self.lin[a]
                for b in pts:
                    if a != b:
                        assert row[b] == -1
                        row[b] = L
        self.auf = [set(x) for x in self.g]
        self.durch = [[] for _ in range(n)]
        for L, pts in enumerate(self.g):
            for a in pts:
                self.durch[a].append(L)
        self.sch = [array('i', [-1]) * n for _ in range(n)]   # Schnittpunkt zweier Geraden
        for p in range(n):
            d = self.durch[p]
            for L in d:
                row = self.sch[L]
                for M in d:
                    if L != M:
                        row[M] = p
        self.nr = {tuple(sorted(x)): i for i, x in enumerate(self.g)}

    def zentral(self, V, achse, P, P1):
        """Zentralkollineation mit Zentrum V, Achse achse, P -> P1; None, wenn es keine gibt."""
        n, lin, sch, auf = self.n, self.lin, self.sch, self.auf
        ax = auf[achse]
        VP = lin[V][P]
        bild = [-1] * n
        for X in range(n):
            if X == V or X in ax:
                bild[X] = X
        Y = Y1 = None
        onVP = auf[VP]
        for X in range(n):
            if bild[X] >= 0 or X in onVP:
                continue
            S = sch[lin[P][X]][achse]
            X1 = sch[lin[P1][S]][lin[V][X]]
            bild[X] = X1
            if Y is None:
                Y, Y1 = X, X1
        for X in self.g[VP]:
            if bild[X] >= 0:
                continue
            S = sch[lin[Y][X]][achse]
            bild[X] = sch[lin[Y1][S]][VP]
        if sorted(bild) != list(range(n)):
            return None
        for pts in self.g:
            M = lin[bild[pts[0]]][bild[pts[1]]]
            aM = auf[M]
            for a in pts[2:]:
                if bild[a] not in aM:
                    return None
        return bild

    def elationen(self, V):
        """Alle nichttrivialen Elationen mit Zentrum V: Liste (Achse, Punktpermutation)."""
        out = []
        for achse in self.durch[V]:
            P = next(X for X in range(self.n) if X not in self.auf[achse])
            for P1 in self.g[self.lin[V][P]]:
                if P1 in (V, P):
                    continue
                b = self.zentral(V, achse, P, P1)
                if b is not None:
                    out.append((achse, b))
        return out

    def homologien(self, V, zaehle_nur=True):
        """Nichttriviale Homologien mit Zentrum V; Zahl oder Liste (Achse, Punktpermutation)."""
        out = []
        z = 0
        for achse in range(self.n):
            if V in self.auf[achse]:
                continue
            P = next(X for X in range(self.n) if X != V and X not in self.auf[achse])
            VP = self.lin[V][P]
            for P1 in self.g[VP]:
                if P1 in (V, P) or P1 in self.auf[achse]:
                    continue
                b = self.zentral(V, achse, P, P1)
                if b is not None:
                    z += 1
                    if not zaehle_nur:
                        out.append((achse, b))
        return z if zaehle_nur else out


if __name__ == '__main__':
    import os
    import sys
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'staerke5_ohne_e'))
    import ebenen
    for name in sys.argv[1:]:
        geraden, q = ebenen.ebene(name)
        E = Ebene(geraden)
        hist = {}
        for V in range(E.n):
            e = len(E.elationen(V)) + 1
            h = E.homologien(V)
            hist[(e, h)] = hist.get((e, h), 0) + 1
        print('%-8s q=%d  (|E_V|, Homologien mit Zentrum V) -> Zahl der Punkte V: %s' %
              (name, q, ', '.join('(%d, %d): %d' % (e, h, c) for (e, h), c in sorted(hist.items()))))
