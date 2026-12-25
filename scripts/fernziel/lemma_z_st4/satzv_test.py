#!/usr/bin/env python3
"""Stichprobentest Satz V (lokale Vervollstaendigung): zufaellige maximale partielle Transversalen
(gierig, mit Startstueck einer Ebene) gegen alle affinen Transversal-Ebenen T:
I in T oder |I cap T| <= (q^2+3q-4)/2.  Aufruf: satzv_test.py q anzahl saat"""
import sys, random
import wlift, ebenen
q, n, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
G = wlift.setup(q); N = len(G['pts']); A = G['A']; pts, idx = G['pts'], G['idx']
Ls, AA, MM = ebenen.linear_transversals(q)
planes = set()
for l1, l2 in Ls:
    L = ebenen.span_indices(q, AA, MM, l1, l2)
    for v in range(N):
        planes.add(frozenset(idx[tuple(A[x][y] for x, y in zip(pts[v], pts[t]))] for t in L))
planes = list(planes); rnd = random.Random(seed); bound = (q * q + 3 * q - 4) // 2
worst = 0; sizes = []
for it in range(n):
    T0 = rnd.choice(planes); keep = rnd.randint(0, q * q)
    I = rnd.sample(sorted(T0), keep); used = [set() for _ in G['coset']]
    for w in I:
        for k, cs in enumerate(G['coset']): used[k].add(cs[w])
    order = list(range(N)); rnd.shuffle(order)
    for w in order:
        if all(cs[w] not in used[k] for k, cs in enumerate(G['coset'])):
            I.append(w)
            for k, cs in enumerate(G['coset']): used[k].add(cs[w])
    S = set(I); sizes.append(len(I))
    for T in planes:
        c = len(T & S)
        if c < len(S) and c > bound: print("VERLETZT", len(S), c); sys.exit(1)
        if c < len(S): worst = max(worst, c)
print(f"q={q}: {n} maximale partielle Transversalen, Groessen {min(sizes)}..{max(sizes)}, "
      f"max |I cap T| fuer I nicht in T = {worst} <= {bound}: Satz V bestaetigt")
