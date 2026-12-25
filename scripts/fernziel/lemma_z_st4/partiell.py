#!/usr/bin/env python3
"""Grosse partielle Transversalen, die in keiner Transversal-Ebene liegen (Vermutung (V)).

Partielle Transversale: I in F_q^4 mit |I cap K| <= 1 fuer jede Nebenklasse K jeder Ebene U_st.
Satz V: liegt I nicht in der Transversale T, so ist |I cap T| <= (q^2 + 3q - 4)/2.
Hier: maximiere |I| unter "I liegt in keiner affinen Transversal-Ebene" (CP-SAT, 0 in I).
Bei Primzahl q sind die affinen Ebenen nach transversalen.py (q = 5, 7) alle Transversalen.
Aufruf: partiell.py q zeit threads [--out datei]"""
import sys, argparse
from ortools.sat.python import cp_model
import wlift, ebenen

ap = argparse.ArgumentParser()
ap.add_argument('q', type=int); ap.add_argument('zeit', type=float); ap.add_argument('threads', type=int)
ap.add_argument('--out', default=None)
a = ap.parse_args(); q = a.q
G = wlift.setup(q); N = len(G['pts']); A = G['A']; pts, idx = G['pts'], G['idx']
Ls, AA, MM = ebenen.linear_transversals(q)
planes = set()
for l1, l2 in Ls:
    L = ebenen.span_indices(q, AA, MM, l1, l2)
    for v in range(N):
        planes.add(frozenset(idx[tuple(A[x][y] for x, y in zip(pts[v], pts[t]))] for t in L))
md = cp_model.CpModel(); x = [md.NewBoolVar('') for _ in range(N)]
for cs in G['coset']:
    groups = [[] for _ in range(q * q)]
    for w in range(N): groups[cs[w]].append(w)
    for g in groups: md.AddAtMostOne([x[w] for w in g])
for T in planes:
    md.AddBoolOr([x[w] for w in range(N) if w not in T])
md.Add(x[0] == 1)
md.Maximize(sum(x))
s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = a.zeit; s.parameters.num_workers = a.threads
st = s.Solve(md)
I = [w for w in range(N) if s.Value(x[w])]
# Nachpruefung ohne Loeser
for cs in G['coset']:
    seen = set()
    for w in I: assert cs[w] not in seen; seen.add(cs[w])
best = max(len(T & set(I)) for T in planes)
assert best < len(I)
print(f"q={q}: {s.StatusName(st)} groesste ferne partielle Transversale |I|={len(I)} "
      f"(Schranke {int(s.BestObjectiveBound())}), max|I cap Ebene|={best}, Satz V: <= {(q*q+3*q-4)//2}, "
      f"q^2={q*q}")
if a.out: open(a.out, 'w').write(' '.join(map(str, I)) + '\n')
