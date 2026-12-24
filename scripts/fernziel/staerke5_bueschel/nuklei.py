#!/usr/bin/env python3
"""nuklei.py -- Nuklei der Halbkoerper (Isotop mit Eins) fuer den Vergleich |A| = |N_m| (STAERKE5-BUESCHEL).

Aufruf:  python3 nuklei.py <name> ...   (Quasikoerper aus ebenen.QUASI mit beidseitig distributivem x*m)
Isotop mit Eins: x * y = R_e^{-1}(x) o L_e^{-1}(y) mit e = 1, Eins e o e.  Gezaehlt werden linker, mittlerer und
rechter Nukleus (alle Tripel geprueft).
"""
import sys
import ebenen

for nm in sys.argv[1:]:
    Q, add, mul = ebenen.QUASI[nm]()
    R = range(Q)
    assert all(mul[add[a][b]][c] == add[mul[a][c]][mul[b][c]] and mul[c][add[a][b]] == add[mul[c][a]][mul[c][b]]
               for a in R for b in R for c in R), nm + ' kein Halbkoerper'
    Ri, Li = [None] * Q, [None] * Q
    for x in R:
        Ri[mul[x][1]] = x
        Li[mul[1][x]] = x
    m = [[mul[Ri[x]][Li[y]] for y in R] for x in R]
    eins = mul[1][1]
    assert all(m[eins][y] == y and m[y][eins] == y for y in R)
    def assoc(a, b, c):
        return m[m[a][b]][c] == m[a][m[b][c]]
    L = sum(1 for a in R if all(assoc(a, b, c) for b in R for c in R))
    M = sum(1 for b in R if all(assoc(a, b, c) for a in R for c in R))
    N = sum(1 for c in R if all(assoc(a, b, c) for a in R for b in R))
    print('%s: Nuklei links %d, Mitte %d, rechts %d' % (nm, L, M, N))
