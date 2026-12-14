#!/usr/bin/env python3
"""zeuge.py cnf kissat_ausgabe q r: Belegung -> Punktliste (Zeilen 'x_1 ... x_r', Elemente als Zahlen 0..q-1)."""
import sys
sys.path.insert(0, __import__('os').path.dirname(__file__))
from defekt_cnf import punkte
cnf, aus, q, r = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
P, _, _ = punkte(q, r)
wahr = set()
for z in open(aus):
    if z.startswith('v '):
        wahr.update(int(t) for t in z.split()[1:] if int(t) > 0)
for v in sorted(wahr):
    print(" ".join(map(str, P[v - 1])))
