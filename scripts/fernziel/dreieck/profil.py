#!/usr/bin/env python3
"""Profil eines Designs in der vollen Huelle: schwere Typen je Punkt und
Translationsstabilisator.  Aufruf: profil.py datei q r w  (Zeile 'S idx...')"""
import sys
from collections import Counter
from huelle import Huelle

q, r, w = map(int, sys.argv[2:5])
H = Huelle(q, r)
K = H.K
z = [l for l in open(sys.argv[1]) if l.startswith('S ')][0].split()[1:]
S = set(int(v) for v in z)
prof = Counter()
for n in S:
    ht = tuple(H.typen[t] for t in range(len(H.typen))
               if sum(m in S for m in H.flaechen[H.fdurch[n][t]]) == w)
    prof[ht] += 1
P = set(H.pts[n] for n in S)
stab = [v for v in H.pts
        if all(tuple(K.add[a][b] for a, b in zip(p, v)) in P for p in P)]
print("Profil (schwere Typen je Punkt -> Anzahl):", dict(prof))
print("Translationsstabilisator: Ordnung", len(stab))
