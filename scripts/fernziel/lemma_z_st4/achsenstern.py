#!/usr/bin/env python3
"""Achsenstern: W = (L minus {0}) cup {v_t : t in A}, L erste lineare Transversal-Ebene (ebenen.py),
A = alle q Achsen (delta = q - 1) oder q - 1 Achsen (delta = q - 2).  Schreibt die Schicht nach datei.
Aufruf: achsenstern.py q anzahl_achsen datei"""
import sys
import ebenen, geom
q, a, fn = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
res, A, M = ebenen.linear_transversals(q)
L = set(ebenen.span_indices(q, A, M, *res[0]))
G = geom.setup(q, 4)
E = {G['idx'][G['cols'][t]] for t in range(a)}
assert not (E & L)
W = sorted((L - {0}) | E)
exc = geom.check_layer(G, W)
assert exc is not None and len(set(exc)) == 1
open(fn, 'w').write(' '.join(map(str, W)) + '\n')
print(f"q={q}: Achsenstern mit {a} Achsen, delta={exc[0]}")
