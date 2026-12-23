#!/usr/bin/env python3
"""Alle Schichten (Netze aus Boegen der Form) einer Lage als exakte Ueberdeckungen (STAERKE5-SCHICHT).

Aufruf: netze.py UEBERDECKUNG-BINARY pg Q [Q ...]
        netze.py UEBERDECKUNG-BINARY PAARBOEGEN-BINARY ARBEITSVERZEICHNIS tw27

pg:   PG(2,q), q ungerade, Lage ((unendlich), Ferngerade, x = 0).  Die Boegen der Form sind nach
      Segre die Graphen von c x^2 + m x + t und c / x + m x + t (c != 0) auf x != 0; fuer
      q <= 13 ist die Anzahl 2 q^2 (q - 1) in staerke5_bz gerechnet.  Gezaehlt werden alle
      Mengen von q^2 Boegen, die jedes Punktpaar genau einmal ueberdecken, und verglichen mit
      den 2 (q - 1) Bahnen der Elationsgruppe (c fest).
tw27: die 1458 Boegen der Lage am Translationspunkt (aus paarboegen ueber die Elationsgruppe
      ausgerollt); gezaehlt werden alle Schichten, auch gemischte.
"""
import os
import subprocess
import sys

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'staerke5_ohne_e'))


def koerper(q):
    p = next(d for d in range(2, q + 1) if q % d == 0)
    if p == q:
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
    else:
        import halbkoerper
        h = 0
        while p ** h < q:
            h += 1
        F = halbkoerper.GF(p, h)
        add = F.addtab()
        mul = [[F.mul(a, b) for b in range(q)] for a in range(q)]
    inv = [None] + [next(b for b in range(1, q) if mul[a][b] == 1) for a in range(1, q)]
    return add, mul, inv


def ueberdeckungen(binary, woerter, grenze=None):
    """woerter: Liste von Tupeln (ein Symbol je Spalte).  Liefert Liste der Loesungen (Zeilenmengen)."""
    col = {}
    rows = []
    for w in woerter:
        r = []
        for i in range(len(w)):
            for j in range(i + 1, len(w)):
                r.append(col.setdefault((i, w[i], j, w[j]), len(col)))
        rows.append(r)
    ein = '%d %d %d\n' % (len(col), len(rows), len(rows[0])) + '\n'.join(' '.join(map(str, r)) for r in rows) + '\n'
    out = subprocess.run([binary], input=ein, capture_output=True, text=True, check=True).stdout.splitlines()
    assert out[-1].startswith('ANZAHL')
    knoten = int(out[-1].split()[3])
    return [frozenset(map(int, z.split()[1:])) for z in out[:-1]], len(col), knoten


def teil_pg(binary, qs):
    fehler = 0
    print('  q | Boegen | Punktpaare | Schichten | davon Elationsbahnen | soll 2(q-1) | Suchknoten')
    for q in qs:
        add, mul, inv = koerper(q)
        X = list(range(1, q))
        woerter = []
        bahn = {}
        for typ in (0, 1):
            for c in range(1, q):
                ids = []
                for m in range(q):
                    for t in range(q):
                        if typ == 0:
                            w = tuple(add[add[mul[c][mul[x][x]]][mul[m][x]]][t] for x in X)
                        else:
                            w = tuple(add[add[mul[c][inv[x]]][mul[m][x]]][t] for x in X)
                        ids.append(len(woerter))
                        woerter.append(w)
                bahn[frozenset(ids)] = (typ, c)
        if len(set(woerter)) != 2 * q * q * (q - 1):
            fehler += 1
        lsg, paare, knoten = ueberdeckungen(binary, woerter)
        el = sum(1 for s in lsg if s in bahn)
        if len(lsg) != 2 * (q - 1) or el != len(lsg) or paare != q * q * (q - 1) * (q - 2) // 2:
            fehler += 1
        print('  %2d | %6d | %7d | %3d | %3d | %3d | %d' % (q, len(woerter), paare, len(lsg), el, 2 * (q - 1), knoten))
    print('  Fehler %d' % fehler)
    return fehler


def teil_tw27(binary, paarboegen, work):
    import ebenen
    import zentral
    (geraden, F, mul) = ebenen.twist27()
    ebenen.axiome(geraden, 27)
    E = zentral.Ebene(geraden)
    q = 27
    V = q * q + q
    fern = next(L for L, g in enumerate(geraden) if all(p >= q * q for p in g))
    x0 = next(L for L, g in enumerate(geraden) if V in g and 0 in g)
    pfad = '%s/tw27.txt' % work
    ebenen.schreibe(geraden, q, pfad)
    sicht = [L for L in E.durch[V] if L not in (fern, x0)]
    p1 = min(p for p in geraden[sicht[0]] if p != V)
    p2 = min(p for p in geraden[sicht[1]] if p != V)
    r = subprocess.run([paarboegen, '-b', pfad], input='P %d %d %d %d %d\n' % (V, fern, x0, p1, p2),
                       capture_output=True, text=True, check=True)
    start = [tuple(map(int, z.split()[1:])) for z in r.stdout.split('\n') if z.startswith('B')]
    el = E.elationen(V)
    gruppe = [list(range(E.n))] + [b for _, b in el]
    woerter = []
    bahnen = []
    for K in start:
        ids = []
        for b in gruppe:
            ids.append(len(woerter))
            woerter.append(tuple(b[p] for p in K))
        bahnen.append(frozenset(ids))
    # Formel: y = +-x^4 + x*m + b auf x != 0 (x*m = x m + x^3 m^9; x * x^3 = 2 x^4 ist der kommutative Isotop)
    A = F.add
    neg = [next(b for b in range(q) if A[a][b] == 0) for a in range(q)]
    formel = set()
    for vz in (0, 1):
        for m in range(q):
            for b in range(q):
                pts = []
                for x in range(1, q):
                    g = F.pw(x, 4)
                    if vz:
                        g = neg[g]
                    pts.append(x + q * A[A[g][mul[x][m]]][b])
                formel.add(frozenset(pts))
    gleich = formel == set(frozenset(w) for w in woerter)
    lsg, paare, knoten = ueberdeckungen(binary, woerter)
    el_n = sum(1 for s in lsg if s in bahnen)
    print('  tw27: die Boegen der Lage sind genau die Graphen von +-x^4 + x*m + b (x != 0): %s' % gleich)
    fehler = 0 if (gleich and len(gruppe) == q * q and len(set(woerter)) == len(woerter) and el_n == len(lsg) == len(start)) else 1
    print('  tw27, Lage ((unendlich), Ferngerade, x = 0): Boegen durch ein Paar %d, Boegen der Lage %d, '
          'Punktpaare %d, Schichten %d, davon Elationsbahnen %d, Suchknoten %d, Fehler %d' %
          (len(start), len(woerter), paare, len(lsg), el_n, knoten, fehler))
    return fehler


if __name__ == '__main__':
    if sys.argv[2] == 'pg':
        sys.exit(1 if teil_pg(sys.argv[1], [int(a) for a in sys.argv[3:]]) else 0)
    sys.exit(1 if teil_tw27(sys.argv[1], sys.argv[2], sys.argv[3]) else 0)
