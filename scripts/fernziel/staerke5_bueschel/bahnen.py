#!/usr/bin/env python3
"""bahnen.py -- Autotopismen der Halbkoerperebenen tw27, tw27op (STAERKE5-BUESCHEL).

Prueft fuer jedes b in GF(27)^*: (x, y) -> (a x, a b y) mit a = b^-4 (tw27: x*m = x m + x^3 m^9) bzw.
a^8 b^2 = 1 (tw27op: x*m = m x + m^3 x^9) bildet jede Komponente auf eine Komponente ab, fixiert C_inf und C_0
und schickt C_m nach C_(b m).  Damit liegen alle endlichen Steigungen m != 0 in einer Bahn, und es genuegt,
das Bueschel an P = inf, 0, 1 zu rechnen.
"""
import ebenen


def pruefe(name):
    Q, add, mul = ebenen.QUASI[name]()
    F = ebenen.GF(27)
    comps = {'inf': frozenset((0, y) for y in range(Q))}
    for m in range(Q):
        comps[m] = frozenset((x, mul[x][m]) for x in range(Q))
    inv = {v: k for k, v in comps.items()}
    bilder = set()
    for b in range(1, Q):
        if name == 'tw27':
            a = F.inv[F.pw(b, 4)]
        else:
            a = next(a for a in range(1, Q) if F.mul[F.pw(a, 8)][F.pw(b, 2)] == 1)
        ab = F.mul[a][b]
        for k, c in comps.items():
            bild = frozenset((F.mul[a][x], F.mul[ab][y]) for x, y in c)
            assert bild in inv
            ziel = inv[bild]
            if k in ('inf', 0):
                assert ziel == k
            else:
                assert ziel == F.mul[b][k]
        bilder.add(inv[frozenset((F.mul[a][x], F.mul[ab][y]) for x, y in comps[1])])
    assert bilder == set(range(1, Q))
    print('%s: 26 Autotopismen geprueft, (1) -> (b) fuer alle b != 0' % name)


for name in ('tw27', 'tw27op'):
    pruefe(name)
