#!/usr/bin/env python3
"""Nahe W-Schicht als Startbelegung: erste lineare Transversal-Ebene L (ebenen.py, enthaelt 0)
plus delta zufaellige Punkte ausserhalb L.  Aufruf: nah_start.py q delta seed datei"""
import sys, random
import ebenen, wlift
q, d, seed, fn = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
res, A, M = ebenen.linear_transversals(q)
L = set(ebenen.span_indices(q, A, M, *res[0]))
rng = random.Random(seed)
E = rng.sample(sorted(set(range(q ** 4)) - L), d)
W = sorted(L | set(E))
G = wlift.setup(q)
exc = wlift.check_layer(G, W)
assert exc is not None and all(e == d for e in exc)
Mw, _ = wlift.w_matching(G, W)
open(fn, 'w').write(' '.join(map(str, W)) + '\n')
print(f"q={q} delta={d}: Startschicht L + {d} Punkte, M_W={Mw}")
