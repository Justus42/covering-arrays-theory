#!/usr/bin/env python3
"""koord.py -- Koordinaten einer Translationsebene fuer ptsuche.c (STAERKE5-BUESCHEL).

Aufruf:  python3 koord.py <name> <P> <j> <datei> [m*]
  mit m*: druckt "x* y*" mit x* = Element 1 von S0 und y* = phi_{m*}(x*), also den Punkt von C_{m*} ueber x*
  <name>  Quasikoerper aus ebenen.QUASI (x*m additiv in x: Translationsebene mit Ferngerade)
  <P>     Punkt der Ferngeraden: 'inf' oder eine Steigung m (0..q-1) des Quasikoerpers
  <j>     Komponente fuer die neue x-Achse S0 (Tangente im Ursprung): 'inf' oder m, verschieden von P
Spreizung in V = Q x Q: C_inf = {(0,y)}, C_m = {(x, x*m)}.  Neue Koordinaten: V = S0 + C_P,
Komponente C_k (k != P) ist Graph einer additiven Abbildung phi_k: S0 -> C_P.  Ausgabe:
  q, dann addS (q x q), addP (q x q), dann q Zeilen phi_k (zuerst k = j, also phi = 0).
Element 0 von S0 und von C_P ist der Nullvektor.  Geprueft: Zerlegung eindeutig, phi_k additiv,
phi_k - phi_l injektiv fuer k != l (Spreizung).
"""
import sys
import ebenen


def koordinaten(name, P, j):
    Q, add, mul = ebenen.QUASI[name]()
    zero = 0

    def vadd(v, w):
        return (add[v[0]][w[0]], add[v[1]][w[1]])
    comps = {}
    comps['inf'] = [(0, y) for y in range(Q)]
    for m in range(Q):
        comps[m] = [(x, mul[x][m]) for x in range(Q)]
    for c in comps.values():
        assert c[0] == (zero, zero) or (0, 0) in c
    S0 = sorted(comps[j], key=lambda v: (v != (0, 0), v))
    CP = sorted(comps[P], key=lambda v: (v != (0, 0), v))
    assert S0[0] == (0, 0) and CP[0] == (0, 0)
    dec = {}
    for s, a in enumerate(S0):
        for p, b in enumerate(CP):
            w = vadd(a, b)
            assert w not in dec
            dec[w] = (s, p)
    assert len(dec) == Q * Q
    iS = {v: i for i, v in enumerate(S0)}
    iP = {v: i for i, v in enumerate(CP)}
    addS = [[iS[vadd(a, b)] for b in S0] for a in S0]
    addP = [[iP[vadd(a, b)] for b in CP] for a in CP]
    keys = [j] + [k for k in ['inf'] + list(range(Q)) if k != j and k != P]
    assert len(keys) == Q
    phis = []
    for k in keys:
        ph = [None] * Q
        for w in comps[k]:
            s, p = dec[w]
            assert ph[s] is None
            ph[s] = p
        assert all(ph[addS[a][b]] == addP[ph[a]][ph[b]] for a in range(Q) for b in range(Q))
        phis.append(ph)
    assert all(x == 0 for x in phis[0])
    subP = [[next(c for c in range(Q) if addP[c][b] == a) for b in range(Q)] for a in range(Q)]
    for i in range(Q):
        for l in range(i):
            assert len({subP[phis[i][x]][phis[l][x]] for x in range(Q)}) == Q
    return Q, addS, addP, phis, keys


if __name__ == '__main__':
    name = sys.argv[1]
    P = sys.argv[2] if sys.argv[2] == 'inf' else int(sys.argv[2])
    j = sys.argv[3] if sys.argv[3] == 'inf' else int(sys.argv[3])
    Q, addS, addP, phis, keys = koordinaten(name, P, j)
    if len(sys.argv) > 5:
        ms = sys.argv[5] if sys.argv[5] == 'inf' else int(sys.argv[5])
        print(1, phis[keys.index(ms)][1])
    with open(sys.argv[4], 'w') as f:
        f.write('%d\n' % Q)
        for T in (addS, addP, phis):
            for row in T:
                f.write(' '.join(map(str, row)) + '\n')
