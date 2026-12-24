#!/usr/bin/env python3
"""tw27netze.py -- schreibt die Parabeln der zwei bekannten Netze von tw27 an der Fahne ((unendlich), Ferngerade):
Graphen von e*x^4 + x*m + t (e = +1, -1; x*m = x m + x^3 m^9), Punktnummern wie ebenen.py (x + 27 y)."""
import sys
from ebenen import GF
F = GF(27)
mul = [[F.add[F.mul[x][m]][F.mul[F.pw(x, 3)][F.pw(m, 9)]] for m in range(27)] for x in range(27)]
x4 = [F.pw(x, 4) for x in range(27)]
with open(sys.argv[1], 'w') as f:
    for e in (1, F.neg[1]):
        for m in range(27):
            for t in range(27):
                f.write(' '.join(str(x + 27 * F.add[F.add[F.mul[e][x4[x]]][mul[x][m]]][t]) for x in range(27)) + '\n')
