"""Gemeinsame Geometrie fuer Korang-4-Lifts.

Spalten v_t (t in GF(q)) auf der Normkurve (1,t,t^2,t^3) in F_q^4.
Lambda: F_q^q -> F_q^4, y -> sum_t y_t v_t.  S = Lambda^{-1}(W).
Richtungen: Paare {s,t}; U_st = <v_s, v_t>.  coset[k][w] = Nebenklasse von w modulo U_k.
"""
import itertools
import gf

def setup(q, cols=None):
    A, M, neg, inv = gf.field(q)
    pts = list(itertools.product(range(q), repeat=4))
    idx = {p: i for i, p in enumerate(pts)}
    if cols is None:
        cols = [(1, t, M[t][t], M[M[t][t]][t]) for t in range(q)]
    def dot(a, b):
        s = 0
        for x, y in zip(a, b): s = A[s][M[x][y]]
        return s
    def add(a, b): return tuple(A[x][y] for x, y in zip(a, b))
    def smul(l, a): return tuple(M[l][x] for x in a)
    pairs = list(itertools.combinations(range(len(cols)), 2))
    coset = []
    for (s, t) in pairs:
        perp = [xi for xi in pts if dot(xi, cols[s]) == 0 and dot(xi, cols[t]) == 0]
        assert len(perp) == q * q, "Spalten nicht paarweise unabhaengig"
        xi1 = next(x for x in perp if any(x))
        xi2 = next(x for x in perp if any(x) and all(x != smul(l, xi1) for l in range(q)))
        coset.append([dot(xi1, p) * q + dot(xi2, p) for p in pts])
    return dict(q=q, A=A, M=M, neg=neg, inv=inv, pts=pts, idx=idx, cols=cols,
                pairs=pairs, coset=coset, dot=dot, add=add, smul=smul)

def check_layer(G, W):
    """Prueft: W trifft jede Nebenklasse jeder U_st; gibt Ueberschuss je Richtung."""
    q = G['q']; exc = []
    for cs in G['coset']:
        cnt = [0] * (q * q)
        for w in W: cnt[cs[w]] += 1
        if min(cnt) < 1: return None
        exc.append(sum(cnt) - q * q)
    return exc

def w_matching(G, W):
    """Exaktes Matching im Konfliktgraphen von W (Differenz in einem U_st)."""
    import networkx as nx
    Gr = nx.Graph(); Gr.add_nodes_from(W)
    for cs in G['coset']:
        cl = {}
        for w in W: cl.setdefault(cs[w], []).append(w)
        for lst in cl.values():
            for a, b in itertools.combinations(lst, 2): Gr.add_edge(a, b)
    return len(nx.max_weight_matching(Gr, maxcardinality=True)), Gr
