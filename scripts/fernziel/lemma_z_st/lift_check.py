#!/usr/bin/env python3
"""Unabhaengige Pruefung auf Schichtebene: S = Lambda^{-1}(W) in [q]^q aufbauen,
Schichteigenschaft (alle C(q,2) Projektionen surjektiv), c und M(S) exakt (networkx)."""
import sys, itertools
import networkx as nx
import gf

def lift(q, Wpts):
    A, M, neg, inv = gf.field(q)
    cols = [(1, t, M[t][t], M[M[t][t]][t]) for t in range(q)]
    Wset = set(Wpts); S = []
    for y in itertools.product(range(q), repeat=q):
        v = [0, 0, 0, 0]
        for t, yt in enumerate(y):
            if yt:
                for r in range(4): v[r] = A[v[r]][M[yt][cols[t][r]]]
        if tuple(v) in Wset: S.append(y)
    return S

def check(q, S):
    Q = q ** (q - 2); c = len(S) - Q
    assert len(set(S)) == len(S)
    Gr = nx.Graph(); Gr.add_nodes_from(range(len(S)))
    for I in itertools.combinations(range(q), 2):
        fib = {}
        for i, x in enumerate(S):
            fib.setdefault(tuple(x[j] for j in range(q) if j not in I), []).append(i)
        if len(fib) != Q: return c, None
        for lst in fib.values():
            for a, b in itertools.combinations(lst, 2): Gr.add_edge(a, b)
    return c, len(nx.max_weight_matching(Gr, maxcardinality=True))

if __name__ == "__main__":
    q = int(sys.argv[1])
    import wlift
    G = wlift.setup(q)
    W = [G['pts'][int(z)] for z in open(sys.argv[2]).read().split()]
    S = lift(q, W)
    c, Ms = check(q, S)
    print(f"  Lift q={q}: |S|={len(S)} c={c} Schicht={'ja' if Ms is not None else 'NEIN'} "
          f"M(S)={Ms} M(S)/(q^2 c)={Ms/(q*q*c):.4f}")
