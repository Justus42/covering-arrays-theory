#!/usr/bin/env python3
"""Ebenen und Lagen fuer STAERKE5-LOKALFORM (nur Standardbibliothek).

Aufruf: ebenen_lf.py NAME DATEI     schreibt die Geradenliste (Format "n k", dann n Geraden) und gibt
                                    auf stdout die Lage "V A B" (Punkt, zwei Geraden) aus.
        ebenen_lf.py tabellen NAME DATEI   Koerpertabellen und f fuer klasse.c (NAME = pgQ, cm81).
        ebenen_lf.py skalierung NAME D DATEI   Skalierung (x, y) -> (u x, u^e y), u der Ordnung D, als
                                    Punktpermutation (fuer lagenboegen.c invariant).
        ebenen_lf.py frobenius NAME J DATEI    (x, y) -> (x^(p^J), y^(p^J)) als Punktpermutation.
        ebenen_lf.py verschiebung NAME S DATEI (x, y) -> (x + S, y) als Punktpermutation (Lagenbahn).

Ebenen:
  pg5, pg7, pg8, pg9, pg27  PG(2,q) in eigenen Koordinaten (Ebene der planaren Funktion x^2 fuer q
                            ungerade; fuer q = 8 homogene Koordinaten).  Lage: ((unendlich),
                            {Ferngerade, [x = 0]}); in PG(2,q) sind alle Lagen gleichwertig.
  tw27, tw27d               Halbkoerper-Ebene ../staerke5_ohne_e/ebenen.py (unveraendert) und ihre duale
                            Ebene; Lage: der Translationspunkt bzw. die duale Entsprechung, Zusatzgeraden
                            wie in der Schichtenkarte (Bahn 5 von ../staerke5_schicht/output.txt):
                            V = Punkt 756, A = Gerade 1, B = Gerade 756 (tw27) bzw. A = 729, B = 756 (tw27d).
  cm81                      Ebene Pi(f) der Coulter-Matthews-Funktion f(x) = x^14 ueber GF(81): Punkte (x, y),
                            (a), (unendlich); Geraden y = f(x - a) + b, x = c, Ferngerade.  Eigener Bau
                            (eigene Koerperarithmetik), nicht aus ../staerke5_schicht/planar.py.
                            Lage: ((unendlich), {Ferngerade, [x = 0]}).
  pg81                      dasselbe mit f(x) = x^2 (Kontrolle: PG(2,81)).
  dk81                      Ebene der Dickson-Halbkoerper-Funktion (optional, siehe klasse.py).
Jede Ebene wird vollstaendig auf die Axiome geprueft.
"""
import os
import sys

HIER = os.path.dirname(os.path.abspath(__file__))


class Koerper:
    """GF(p^h): Elemente 0..q-1 als Koeffizientenvektoren zur Basis p; Reduktion mit einem Polynom
    x^h = sum c_i x^i.  Prueft Koerpereigenschaft durch Existenz der Inversen."""

    def __init__(self, p, h, red):
        self.p, self.h, self.q = p, h, p ** h
        q = self.q

        def vek(a):
            return [(a // p ** i) % p for i in range(h)]

        def zahl(v):
            return sum((v[i] % p) * p ** i for i in range(h))

        def mal(a, b):
            va, vb = vek(a), vek(b)
            r = [0] * (2 * h)
            for i in range(h):
                for j in range(h):
                    r[i + j] += va[i] * vb[j]
            for t in range(2 * h - 1, h - 1, -1):
                c, r[t] = r[t], 0
                for i in range(h):
                    r[t - h + i] += c * red[i]
            return zahl(r[:h])
        self.plus = [[zahl([x + y for x, y in zip(vek(a), vek(b))]) for b in range(q)] for a in range(q)]
        self.mal = [[mal(a, b) for b in range(q)] for a in range(q)]
        self.minus = [zahl([-x for x in vek(a)]) for a in range(q)]
        inv = [0] * q
        for a in range(1, q):
            t = [b for b in range(1, q) if self.mal[a][b] == 1]
            if len(t) != 1:
                raise ValueError('kein Koerper')
            inv[a] = t[0]
        self.inv = inv
        # Assoziativitaet stichprobenfrei fuer kleine q, sonst an Erzeugern geprueft
        R = range(q)
        gen = range(q) if q <= 27 else [1, p, p * p, p + 1, q - 1]
        assert all(self.mal[self.mal[a][b]][c] == self.mal[a][self.mal[b][c]] for a in R for b in gen for c in gen)
        assert all(self.mal[a][self.plus[b][c]] == self.plus[self.mal[a][b]][self.mal[a][c]] for a in R for b in gen for c in R)

    def pot(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mal[r][a]
        return r


KOERPER = {5: (5, 1, [2]), 7: (7, 1, [3]), 9: (3, 2, [1, 2]), 27: (3, 3, [1, 1, 0]), 81: (3, 4, [1, 2, 0, 0]),
           8: (2, 3, [1, 1, 0])}


def koerper(q):
    p, h, red = KOERPER[q]
    return Koerper(p, h, red)


def axiome(geraden, q):
    n = q * q + q + 1
    assert len(geraden) == n and all(len(g) == q + 1 and len(set(g)) == q + 1 for g in geraden)
    gesehen = bytearray(n * n)
    for g in geraden:
        for i in range(q + 1):
            a = g[i] * n
            for j in range(q + 1):
                if i != j:
                    assert not gesehen[a + g[j]], 'Punktpaar doppelt'
                    gesehen[a + g[j]] = 1
    assert sum(gesehen) == n * (n - 1), 'Punktpaar ohne Gerade'


def planar_ebene(F, f):
    """Pi(f): Punkte (x, y) -> x + q y, (a) -> q^2 + a, (unendlich) -> q^2 + q.
    Geraden in fester Reihenfolge: y = f(x - a) + b (Nummer a q + b), x = c (q^2 + c), Ferngerade (q^2 + q)."""
    q = F.q
    P, M = F.plus, F.minus
    geraden = []
    for a in range(q):
        for b in range(q):
            geraden.append([x + q * P[f[P[x][M[a]]]][b] for x in range(q)] + [q * q + a])
    for c in range(q):
        geraden.append([c + q * y for y in range(q)] + [q * q + q])
    geraden.append([q * q + a for a in range(q + 1)])
    return geraden


def pg8():
    F = koerper(8)
    pts = [(x, y, 1) for x in range(8) for y in range(8)] + [(x, 1, 0) for x in range(8)] + [(1, 0, 0)]
    idx = {p: i for i, p in enumerate(pts)}
    P, M = F.plus, F.mal
    g = []
    for (a, b, c) in pts:
        g.append([idx[t] for t in pts if P[P[M[a][t[0]]][M[b][t[1]]]][M[c][t[2]]] == 0])
    # Lage: V = (1,0,0), A = Ferngerade z = 0, B = die erste weitere Gerade durch V
    V = idx[(1, 0, 0)]
    A = next(i for i, L in enumerate(g) if all(pts[t][2] == 0 for t in L))
    B = next(i for i, L in enumerate(g) if V in L and i != A)
    return g, 8, (V, A, B)


def baue(name):
    if name == 'pg8':
        return pg8()
    if name in ('pg5', 'pg7', 'pg9', 'pg27', 'pg81', 'cm81'):
        q = int(name[2:])
        F = koerper(q)
        e = 14 if name == 'cm81' else 2
        f = [F.pot(x, e) for x in range(q)]
        g = planar_ebene(F, f)
        return g, q, (q * q + q, q * q + q, q * q)        # V = (unendlich), A = Ferngerade, B = [x = 0]
    if name in ('tw27', 'tw27d'):
        sys.path.insert(0, os.path.join(HIER, '..', 'staerke5_ohne_e'))
        import ebenen
        g, q = ebenen.ebene(name)
        return g, q, ((756, 1, 756) if name == 'tw27' else (756, 729, 756))
    raise ValueError(name)


def schreibe(g, q, pfad):
    with open(pfad, 'w') as f:
        f.write('%d %d\n' % (len(g), q + 1))
        for L in g:
            f.write(' '.join(map(str, L)) + '\n')


def tabellen(name, pfad):
    """q, plus, mal, f fuer klasse.c (Ebenen Pi(f) aus baue())."""
    q = int(name[2:])
    F = koerper(q)
    e = 14 if name == 'cm81' else 2
    with open(pfad, 'w') as d:
        d.write('%d\n' % q)
        for T in (F.plus, F.mal):
            for z in T:
                d.write(' '.join(map(str, z)) + '\n')
        d.write(' '.join(str(F.pot(x, e)) for x in range(q)) + '\n')


def primitiv(F):
    for w in range(2, F.q):
        x, o = w, 1
        while x != 1:
            x, o = F.mal[x][w], o + 1
        if o == F.q - 1:
            return w
    raise ValueError


def skalierung(name, d, pfad):
    """Punktpermutation (x, y) -> (u x, u^e y), (a) -> (u a), (unendlich) fest, mit u der Ordnung d
    (e = 14 fuer cm81, 2 fuer pgQ).  In Pi(x^e) eine Kollineation (y = f(x - a) + b geht auf
    y = f(x - u a) + u^e b); geprueft wird das in lagenboegen.c an der Geradenliste."""
    q = int(name[2:])
    F = koerper(q)
    e = 14 if name == 'cm81' else 2
    assert (q - 1) % d == 0
    u = F.pot(primitiv(F), (q - 1) // d)
    ue = F.pot(u, e)
    perm = [0] * (q * q + q + 1)
    for x in range(q):
        for y in range(q):
            perm[x + q * y] = F.mal[u][x] + q * F.mal[ue][y]
    for a in range(q):
        perm[q * q + a] = q * q + F.mal[u][a]
    perm[q * q + q] = q * q + q
    with open(pfad, 'w') as f:
        f.write(' '.join(map(str, perm)) + '\n')
    return u


def frobenius(name, j, pfad):
    """Punktpermutation (x, y) -> (x^(p^j), y^(p^j)), (a) -> (a^(p^j)); in Pi(x^e) eine Kollineation, da f
    Koeffizienten im Primkoerper hat.  Geprueft in lagenboegen.c."""
    q = int(name[2:])
    F = koerper(q)
    s = F.p ** j
    fr = [F.pot(x, s) for x in range(q)]
    perm = [0] * (q * q + q + 1)
    for x in range(q):
        for y in range(q):
            perm[x + q * y] = fr[x] + q * fr[y]
    for a in range(q):
        perm[q * q + a] = q * q + fr[a]
    perm[q * q + q] = q * q + q
    with open(pfad, 'w') as f:
        f.write(' '.join(map(str, perm)) + '\n')


def verschiebung(name, s, pfad):
    """Punktpermutation (x, y) -> (x + s, y), (a) -> (a + s): in Pi(f) eine Kollineation, die V und die
    Ferngerade festhaelt und [x = c] auf [x = c + s] abbildet."""
    q = int(name[2:])
    F = koerper(q)
    perm = [0] * (q * q + q + 1)
    for x in range(q):
        for y in range(q):
            perm[x + q * y] = F.plus[x][s] + q * y
    for a in range(q):
        perm[q * q + a] = q * q + F.plus[a][s]
    perm[q * q + q] = q * q + q
    with open(pfad, 'w') as f:
        f.write(' '.join(map(str, perm)) + '\n')


if __name__ == '__main__':
    if sys.argv[1] == 'frobenius':
        frobenius(sys.argv[2], int(sys.argv[3]), sys.argv[4])
        sys.exit(0)
    if sys.argv[1] == 'verschiebung':
        verschiebung(sys.argv[2], int(sys.argv[3]), sys.argv[4])
        sys.exit(0)
    if sys.argv[1] == 'skalierung':
        print(skalierung(sys.argv[2], int(sys.argv[3]), sys.argv[4]))
        sys.exit(0)
    if sys.argv[1] == 'tabellen':
        tabellen(sys.argv[2], sys.argv[3])
        sys.exit(0)
    g, q, lage = baue(sys.argv[1])
    axiome(g, q)
    V, A, B = lage
    assert V in g[A] and V in g[B] and A != B
    schreibe(g, q, sys.argv[2])
    print('%d %d %d' % lage)
