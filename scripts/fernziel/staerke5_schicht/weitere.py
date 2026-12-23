#!/usr/bin/env python3
"""Weitere duale Translationsebenen: Boegen der Form am Translationspunkt (STAERKE5-SCHICHT).

Aufruf: weitere.py PAARBOEGEN-BINARY ARBEITSVERZEICHNIS NAME [JOBS]

Gebaut wird eine Translationsebene pi der Ordnung Q aus einem Quasikoerper (Geraden y = x*m + b,
x = c, Ferngerade), vollstaendig auf die Axiome geprueft, und dualisiert.  In der dualen Ebene ist
V (die Ferngerade von pi) ein Translationspunkt; das wird aus der Geradenliste nachgerechnet
(|E_V| = Q^2).  Die Lagen an V sind die Paare von Fernpunkten von pi.  Ihre Bahnen werden unter
geprueften Kollineationen (x, y) -> (f(x), g(y)) gebildet.  Je Bahn zaehlt paarboegen alle Boegen
der Form durch ein Punktpaar; nach Satz E ist N_Form = Q^2 * Anzahl exakt.

Namen:
  inf25      irregulaerer Fastkoerper der Ordnung 25 (Gruppe SL(2,3) in GL(2,5))
  andre25    Andre-Ebene der Ordnung 25, x*m = x^5 m fuer Norm(m) in {1, 2}, sonst x m
  andre27a   Andre-Ebene der Ordnung 27, x*m = x^3 m fuer Norm(m) = -1, sonst x m
  andre27b   wie andre27a mit x^9
  nf25       regulaerer Fastkoerper der Ordnung 25 (Kontrolle gegen schichtkarte.py nf25d)
  tw27       Halbkoerper x*m = x m + x^3 m^9 (Kontrolle gegen schichtkarte.py tw27d)
"""
import itertools
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'staerke5_ohne_e'))
import bahnen      # noqa: E402
import ebenen      # noqa: E402
import zentral     # noqa: E402
import schichtkarte  # noqa: E402


def bau(name):
    """Liefert (Q, add, mul, Liste von Kandidaten (fx, gy)); mul[x][m] = x*m."""
    if name == 'inf25':
        Q, p = 25, 5
        vec = [(a % 5, a // 5) for a in range(25)]
        code = {v: a for a, v in enumerate(vec)}
        add = [[code[((vec[a][0] + vec[b][0]) % 5, (vec[a][1] + vec[b][1]) % 5)] for b in range(25)] for a in range(25)]

        def mm(X, Y):
            return tuple(tuple(sum(X[i][k] * Y[k][j] for k in range(2)) % 5 for j in range(2)) for i in range(2))
        # SL(2,3) in SL(2,5): Quaternionengruppe und ein Element der Ordnung 3, das sie normalisiert
        sl = [((a, b), (c, d)) for a, b, c, d in itertools.product(range(5), repeat=4) if (a * d - b * c) % 5 == 1]
        eins = ((1, 0), (0, 1))

        def ordnung(X):
            Y, o = X, 1
            while Y != eins:
                Y, o = mm(Y, X), o + 1
            return o

        def erzeuge(gens):
            G = {eins}
            rand = [eins]
            while rand:
                neu = []
                for X in rand:
                    for g in gens:
                        Y = mm(X, g)
                        if Y not in G:
                            G.add(Y)
                            neu.append(Y)
                rand = neu
            return G
        G = None
        i4 = ((0, 4), (1, 0))
        for X in sl:
            if ordnung(X) == 3:
                H = erzeuge([i4, X])
                if len(H) == 24:
                    G = H
                    break
        assert G is not None and all(ordnung(X) in (1, 2, 3, 4, 6) for X in G)

        def wirk(v, X):
            return ((v[0] * X[0][0] + v[1] * X[1][0]) % 5, (v[0] * X[0][1] + v[1] * X[1][1]) % 5)
        zu = {}
        for X in G:
            m = code[wirk((1, 0), X)]
            assert m not in zu
            zu[m] = X
        assert len(zu) == 24 and 0 not in zu
        mul = [[0 if m == 0 else code[wirk(vec[x], zu[m])] for m in range(25)] for x in range(25)]
        perms = [[code[wirk(v, X)] for v in vec] for X in G]
        kand = [(f, g) for f in perms for g in perms]
        return Q, add, mul, kand
    if name in ('andre25', 'nf25'):
        F = ebenen.gf(25)
        Q, p = 25, 5
        norm = [F.pw(a, 6) for a in range(Q)]
        menge = (1, 2) if name == 'andre25' else (2, 3)
        fr = [[a for a in range(Q)], [F.pw(a, 5) for a in range(Q)]]
        mul = [[0 if m == 0 else F.mul[fr[1 if norm[m] in menge else 0][x]][m] for m in range(Q)] for x in range(Q)]
    elif name in ('andre27a', 'andre27b', 'tw27'):
        F = ebenen.gf(27)
        Q, p = 27, 3
        fr = [[a for a in range(Q)], [F.pw(a, 3) for a in range(Q)], [F.pw(a, 9) for a in range(Q)]]
        if name == 'tw27':
            mul = [[F.add[F.mul[x][m]][F.mul[fr[1][x]][fr[2][m]]] for m in range(Q)] for x in range(Q)]
        else:
            norm = [F.pw(a, 13) for a in range(Q)]
            e = 1 if name == 'andre27a' else 2
            mul = [[0 if m == 0 else F.mul[fr[e if norm[m] != 1 else 0][x]][m] for m in range(Q)] for x in range(Q)]
    else:
        raise ValueError(name)
    kand = []
    for i in range(len(fr)):
        for j in range(len(fr)):
            for a in range(1, Q):
                fx = [F.mul[a][fr[i][x]] for x in range(Q)]
                for b in range(1, Q):
                    kand.append((fx, [F.mul[b][fr[j][y]] for y in range(Q)]))
    return Q, F.add, mul, kand


def kollineationen(geraden, Q, mul, kand):
    """Filtert die Kandidaten (x, y) -> (f(x), g(y)), die Geraden durch den Ursprung auf solche abbilden,
    und prueft jede vollstaendig als Kollineation.  Liefert Liste (Punktperm, Geradenperm)."""
    teil = [dict((mul[x][m], m) for m in range(Q)) for x in range(Q)]     # teil[x][y] = m mit x*m = y
    out = []
    gesehen = set()
    for fx, gy in kand:
        bild = []
        ok = True
        for m in range(Q):
            m1 = teil[fx[1]].get(gy[mul[1][m]])
            if m1 is None or any(mul[fx[x]][m1] != gy[mul[x][m]] for x in range(2, Q)):
                ok = False
                break
            bild.append(m1)
        if not ok or tuple(bild) in gesehen:
            continue
        gesehen.add(tuple(bild))
        perm = [fx[pt % Q] + Q * gy[pt // Q] for pt in range(Q * Q)] + [Q * Q + m1 for m1 in bild] + [Q * Q + Q]
        lp = bahnen.als_kollineation(geraden, perm)
        if lp is not None:
            out.append((perm, lp))
    return out


def main():
    binary, work, name = sys.argv[1], sys.argv[2], sys.argv[3]
    jobs = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    Q, add, mul, kand = bau(name)
    geraden = ebenen.translationsebene(Q, add, mul)
    ebenen.axiome(geraden, Q)
    des = ebenen.desargues_verletzungen(geraden, Q, 300, 1)
    # translationsebene normalisiert die Geradenliste nicht um: Punkte x + Q y, Q^2 + m, Q^2 + Q
    gens = kollineationen(geraden, Q, mul, kand)
    gd = ebenen.dual(geraden)
    ebenen.axiome(gd, Q)
    V = next(L for L, g in enumerate(geraden) if all(pt >= Q * Q for pt in g))     # Ferngerade von pi
    fern = list(range(Q * Q, Q * Q + Q + 1))          # Geraden der dualen Ebene durch V
    E = zentral.Ebene(gd)
    assert sorted(E.durch[V]) == fern
    el = E.elationen(V)
    hom = E.homologien(V)
    eV, gV = len(el) + 1, len(el) + 1 + hom
    # Bahnen der Paare von Fernpunkten
    paare = list(itertools.combinations(fern, 2))
    nr = {pr: i for i, pr in enumerate(paare)}
    par = list(range(len(paare)))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x
    for perm, _ in gens:
        for i, (a, b) in enumerate(paare):
            a1, b1 = sorted((perm[a], perm[b]))
            ri, rj = find(i), find(nr[(a1, b1)])
            if ri != rj:
                par[max(ri, rj)] = min(ri, rj)
    groesse = {}
    for i in range(len(paare)):
        groesse[find(i)] = groesse.get(find(i), 0) + 1
    bb = [(paare[r], c) for r, c in sorted(groesse.items())]
    pfad = '%s/%s_dual.txt' % (work, name)
    ebenen.schreibe(gd, Q, pfad)

    def eins(lage):
        (A, B), _ = lage
        sicht = [L for L in E.durch[V] if L not in (A, B)]
        p1 = min(x for x in gd[sicht[0]] if x != V)
        p2 = min(x for x in gd[sicht[1]] if x != V)
        a, kn, bg = schichtkarte.lauf(binary, pfad, 'P %d %d %d %d %d' % (V, A, B, p1, p2), True)
        return (p1, p2), a, kn, bg
    with ThreadPoolExecutor(jobs) as ex:
        res = list(ex.map(eins, bb))
    print('Ebene %s (dual), q = %d, Desargues-Verletzungen %d/300, gepruefte Kollineationen %d, |E_V| = %d, |G_V| = %d, '
          'Bahnen der Lagen an V: %d (Summe %d, soll %d)' %
          (name, Q, des, len(gens), eV, gV, len(bb), sum(c for _, c in bb), Q * (Q + 1) // 2))
    fehler = 0 if eV == Q * Q else 1
    knoten = 0
    mit = 0
    print('  Bahn Laenge   A   B | Boegen durch ein Paar | N_Form | Schichten (direkt geprueft), vertraegliche Paare')
    for i, (((A, B), laenge), (pp, a, kn, bg)) in enumerate(zip(bb, res)):
        ns, vertr, f = schichtkarte.pruefe_schichten(E, V, A, B, el, bg)
        fehler += f + (0 if ns == a else 1)
        knoten += kn
        if a:
            mit += laenge
        print('  %4d %6d %3d %3d | %3d | %6d | %d, %d von %d' % (i, laenge, A, B, a, a * Q * Q, ns, vertr, ns * (ns - 1) // 2))
    print('  Lagen an V mit Schicht: %d von %d; Suchknoten %d; Fehler %d' % (mit, Q * (Q + 1) // 2, knoten, fehler))
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
