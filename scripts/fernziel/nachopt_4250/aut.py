"""Automorphismengruppe eines CA(N;t,k,v) mit pynauty.
Graph: Zeilenknoten (Farbe 0), Symbolknoten (j,s) (Farbe 1), Spaltenknoten j (Farbe 2).
Automorphismen = Spaltenpermutation x Symbolpermutationen je Spalte, die die Zeilenmenge erhalten.
Aufruf: python aut.py array.txt v  -> Gruppenordnung, Erzeuger, Zeilenbahnen (JSON nach stdout)"""
import sys, json
from collections import Counter
import pynauty

def main():
    fn, v = sys.argv[1], int(sys.argv[2])
    A = [tuple(map(int, l.split())) for l in open(fn) if l.strip()]
    N, k = len(A), len(A[0])
    sym = lambda j, s: N + j * v + s
    col = lambda j: N + k * v + j
    adj = {i: [] for i in range(N + k * v + k)}
    for r, row in enumerate(A):
        adj[r] = [sym(j, s) for j, s in enumerate(row)]
    for j in range(k):
        for s in range(v):
            adj[sym(j, s)].append(col(j))
    g = pynauty.Graph(N + k * v + k, directed=False, adjacency_dict=adj,
                      vertex_coloring=[set(range(N)), set(range(N, N + k * v)), set(range(N + k * v, N + k * v + k))])
    gens, grpsize1, grpsize2, orbits, numorb = pynauty.autgrp(g)
    order = round(grpsize1 * 10 ** grpsize2)
    rowfix = [o for o in orbits[:N]]
    orb_sizes = Counter(Counter(rowfix).values())
    colorb = [orbits[col(j)] for j in range(k)]
    gens_cols = []
    for p in gens:
        cperm = [p[col(j)] - (N + k * v) for j in range(k)]
        sperm = [[p[sym(j, s)] - N - cperm[j] * v for s in range(v)] for j in range(k)]
        gens_cols.append({"spalten": cperm, "symbole": sperm})
    print(json.dumps({"N": N, "ordnung": order, "zeilenbahnen_groesse_anzahl": dict(orb_sizes),
                      "spaltenbahnen": colorb, "erzeuger": gens_cols}, indent=1))

main()
