#!/usr/bin/env python3
"""Prueft eine Schicht-Datei (eine Zeile je Wort): Schichteigenschaft, c, M(S) (networkx), tau(S) (CP-SAT)."""
import sys, itertools
import networkx as nx
from ortools.sat.python import cp_model
q = int(sys.argv[1]); S = [tuple(map(int, l.split())) for l in open(sys.argv[2]) if l.strip()]
n = len(S[0]); Q = q ** (n - 2); c = len(S) - Q
assert n == q and len(set(S)) == len(S)
Gr = nx.Graph(); Gr.add_nodes_from(range(len(S))); ok = True
for I in itertools.combinations(range(n), 2):
    fb = {}
    for k, x in enumerate(S): fb.setdefault(tuple(x[j] for j in range(n) if j not in I), []).append(k)
    ok &= len(fb) == Q
    for l in fb.values():
        for a, b in itertools.combinations(l, 2): Gr.add_edge(a, b)
M = len(nx.max_weight_matching(Gr, maxcardinality=True))
md = cp_model.CpModel(); y = [md.NewBoolVar('') for _ in S]
for a, b in Gr.edges(): md.AddBoolOr([y[a], y[b]])
md.Minimize(sum(y)); s = cp_model.CpSolver(); s.parameters.num_workers = 1; s.Solve(md)
print(f"  {sys.argv[2]}: q={q} |S|={len(S)} c={c} Schicht={'ja' if ok else 'NEIN'} M={M} tau={int(s.ObjectiveValue())} "
      f"M/(q^2 c)={M/(q*q*c):.4f}")
