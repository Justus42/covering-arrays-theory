#!/usr/bin/env python3
"""Elationen aus der Geradenliste und Bahnergaenzung von Bogenlisten (STAERKE5-LOKALFORM).

Aufruf:
  elationen.py bahn EBENE V A B PAARWOERTER AUSGABE
      Bestimmt alle Elationen mit Zentrum V (alle Achsen durch V) direkt aus der Geradenliste und
      prueft, dass sie auf den q^2 Punktpaaren der sichtbaren Geraden 0 und 1 regulaer wirken.  Dann
      ist jeder Bogen der Form Bild genau eines Bogens durch das feste Paar (Position 0 auf Gerade 0,
      Position 0 auf Gerade 1); AUSGABE erhaelt alle Bilder der Woerter aus PAARWOERTER (Zeilen "W ...").
  elationen.py perm_bahn EBENE V A B PERM...
      Prueft die Punktpermutationen PERM als Kollineationen mit V, A fest und gibt die Bahn von B aus.
  elationen.py lagen EBENE V A B
      Bestimmt die Elationen mit Achse A und Zentrum auf A (ungleich V) und gibt die Bahn der Lage
      (V, {A, B}) unter der von ihnen erzeugten Gruppe aus (Zahl der Lagen (V, {A, B'})).

Elation mit Zentrum C und Achse l (C auf l), P nicht auf l, P' auf CP (P' != P, C): X' = CX geschnitten
mit P'R, R = PX geschnitten mit l; fuer X auf CP ueber einen Hilfspunkt.  Jede so gebaute Abbildung
wird an allen Geraden geprueft (Bild jeder Geraden ist eine Gerade); nur gepruefte werden benutzt.
Eigenes Programm, nicht aus ../staerke5_schicht/zentral.py abgeleitet.  Nur Standardbibliothek.
"""
import sys


def lies(pfad):
    with open(pfad) as f:
        n, k = map(int, f.readline().split())
        g = [list(map(int, f.readline().split())) for _ in range(n)]
    return g, k - 1


class Ebene:
    def __init__(self, g, q):
        self.g, self.q, self.n = g, q, len(g)
        self.durch = [[] for _ in range(self.n)]
        for L, pts in enumerate(g):
            for p in pts:
                self.durch[p].append(L)
        self.gset = [frozenset(x) for x in g]
        self.nummer = {s: i for i, s in enumerate(self.gset)}

    def gerade(self, p, r):
        s = set(self.durch[p])
        for L in self.durch[r]:
            if L in s:
                return L
        raise ValueError

    def schnitt(self, L, M):
        t = self.gset[L] & self.gset[M]
        assert len(t) == 1
        return next(iter(t))

    def elation(self, C, l, P, P2):
        """Liefert die Punktpermutation oder None (keine Kollineation)."""
        n, g = self.n, self.g
        bild = [None] * n
        for X in g[l]:
            bild[X] = X
        CP = self.gerade(C, P)

        def abb(X, P, P2):
            R = self.schnitt(self.gerade(P, X), l)
            return self.schnitt(self.gerade(C, X), self.gerade(P2, R))
        for X in range(n):
            if bild[X] is None and X not in self.gset[CP]:
                bild[X] = abb(X, P, P2)
        # Hilfspunkt Q nicht auf l, CP
        Q = next(X for X in range(n) if X not in self.gset[l] and X not in self.gset[CP])
        Q2 = bild[Q]
        for X in g[CP]:
            if bild[X] is None:
                bild[X] = abb(X, Q, Q2)
        if sorted(bild) != list(range(n)):
            return None
        for pts in g:
            if frozenset(bild[x] for x in pts) not in self.nummer:
                return None
        return bild

    def elationen(self, C, achsen):
        res = []
        for l in achsen:
            P = next(X for X in range(self.n) if X not in self.gset[l])
            CP = self.gerade(C, P)
            for P2 in self.g[CP]:
                if P2 in (C, P):
                    continue
                b = self.elation(C, l, P, P2)
                if b is not None:
                    res.append(b)
        return res


def sichtbar(E, V, A, B):
    sg = sorted(L for L in E.durch[V] if L not in (A, B))
    gp = [sorted(x for x in E.g[L] if x != V) for L in sg]
    return sg, gp


def bahn(pfad, V, A, B, paarw, aus):
    g, q = lies(pfad)
    E = Ebene(g, q)
    el = E.elationen(V, E.durch[V])
    gruppe = [list(range(E.n))] + el
    sg, gp = sichtbar(E, V, A, B)
    pos = {}
    for i, pts in enumerate(gp):
        for j, p in enumerate(pts):
            pos[p] = (i, j)
    # Elationen mit Zentrum V lassen jede Gerade durch V fest; Paarbahn auf den Geraden 0, 1
    for b in gruppe:
        assert all(b[V] == V for _ in [0]) and all(frozenset(b[x] for x in E.g[L]) == E.gset[L] for L in E.durch[V])
    paare = set((pos[b[gp[0][0]]][1], pos[b[gp[1][0]]][1]) for b in gruppe)
    regulaer = len(gruppe) == q * q and len(paare) == q * q
    woerter = []
    with open(paarw) as f:
        for z in f:
            if z.startswith('W '):
                woerter.append(list(map(int, z.split()[1:])))
    for w in woerter:
        assert w[0] == 0 and w[1] == 0
    bilder = set()
    for b in gruppe:
        for w in woerter:
            bilder.add(tuple(pos[b[gp[i][w[i]]]][1] for i in range(q - 1)))
    with open(aus, 'w') as f:
        for w in sorted(bilder):
            f.write('W ' + ' '.join(map(str, w)) + '\n')
    print('  |E_V| aus der Geradenliste = %d (q^2 = %d); Bahn des Paares (0,0) auf den sichtbaren Geraden 0, 1: %d Paare; '
          'regulaer: %s' % (len(gruppe), q * q, len(paare), 'ja' if regulaer else 'NEIN'))
    print('  Boegen durch das Paar: %d; Bilder unter E_V: %d (soll %d)' % (len(woerter), len(bilder), q * q * len(woerter)))
    return 0 if regulaer and len(bilder) == q * q * len(woerter) else 1


def lagen(pfad, V, A, B):
    g, q = lies(pfad)
    E = Ebene(g, q)
    el = []
    for C in E.g[A]:
        if C != V:
            el += E.elationen(C, [A])
    bahnB = {B}
    rand = [B]
    while rand:
        L = rand.pop()
        for b in el:
            M = E.nummer[frozenset(b[x] for x in E.g[L])]
            if M not in bahnB:
                bahnB.add(M)
                rand.append(M)
    # alle Bilder halten V und A fest
    assert all(b[V] == V for b in el)
    print('  Elationen mit Achse A und Zentrum auf A (ohne V): %d; Bahn von B: %d Geraden durch V; Lagen (V, {A, B\'}) in '
          'einer Bahn: %d' % (len(el), len(bahnB), len(bahnB)))
    return 0


def perm_bahn(pfad, V, A, B, permdateien):
    """Prueft, dass jede Permutation eine Kollineation ist, die V und A festhaelt, und gibt die Bahn von B
    unter der erzeugten Gruppe aus."""
    g, q = lies(pfad)
    E = Ebene(g, q)
    perms = []
    for d in permdateien:
        with open(d) as f:
            b = list(map(int, f.read().split()))
        assert sorted(b) == list(range(E.n))
        bild = [E.nummer.get(frozenset(b[x] for x in pts)) for pts in g]
        assert None not in bild, 'keine Kollineation'
        assert b[V] == V and bild[A] == A
        perms.append(bild)
    bahnB, rand = {B}, [B]
    while rand:
        L = rand.pop()
        for bild in perms:
            if bild[L] not in bahnB:
                bahnB.add(bild[L])
                rand.append(bild[L])
    assert all(V in E.gset[L] for L in bahnB)
    print('  %d Kollineationen geprueft (V, A fest); Bahn von B: %d Geraden durch V, also %d Lagen (V, {A, B\'}) in einer Bahn'
          % (len(perms), len(bahnB), len(bahnB)))
    return 0


if __name__ == '__main__':
    a = sys.argv
    if a[1] == 'perm_bahn':
        sys.exit(perm_bahn(a[2], int(a[3]), int(a[4]), int(a[5]), a[6:]))
    if a[1] == 'bahn':
        sys.exit(bahn(a[2], int(a[3]), int(a[4]), int(a[5]), a[6], a[7]))
    if a[1] == 'lagen':
        sys.exit(lagen(a[2], int(a[3]), int(a[4]), int(a[5])))
    sys.exit(2)
