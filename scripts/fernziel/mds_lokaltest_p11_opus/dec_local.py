#!/usr/bin/env python3
"""Liest Kissat-Ausgabe (stdin) und Variablenkarte (argv[1]) von enc_local.py und
schreibt die Woerter im Format von check_local.py."""
import json, sys
mp = json.load(open(sys.argv[1]))
true = set()
for line in sys.stdin:
    if line.startswith('v'):
        true |= {int(x) for x in line.split()[1:] if int(x) > 0}
TR = [tuple(T) for T in mp['TR']]
for n, T in enumerate(TR):
    Pm, Cm = mp['P'][n], mp['C'][n]
    q = len(Pm)
    for s in range(q):
        t = [x for x in range(q) if Pm[s][x] in true]
        cs = [[c for c in range(q) if Cm[str(i)][s][c] in true] for i in T]
        assert len(t) == 1 and all(len(c) == 1 for c in cs)
        print(*T, s, t[0], *(c[0] for c in cs))
