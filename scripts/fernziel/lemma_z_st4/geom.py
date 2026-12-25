"""Korang-r-Lifts (r >= 4) auf der Normkurve v_t = (1, t, ..., t^{r-1}), t in GF(q).

Lambda_r: F_q^q -> F_q^r, S = Lambda_r^{-1}(W).  S ist genau dann eine Schicht, wenn W jede
Nebenklasse jeder Ebene U_st = <v_s, v_t> trifft (Beweis wie Satz L in LEMMA_Z_ST_OPUS.md);
dann c = delta_r * q^{q-r} mit delta_r = |W| - q^{r-2}.  Das Fenster c ~ Q/q^2 = q^{q-4} heisst
delta_r ~ q^{r-4}.  Fuer r = 4 stimmt setup(q, 4) mit wlift.setup(q) ueberein (gleiche Punktindizes).
coset[k][w] = Index der Nebenklasse von w modulo U_k (k-tes Paar), Werte 0 .. q^{r-2}-1."""
import itertools
import gf


def setup(q, r=4):
    A, M, neg, inv = gf.field(q)
    pts = list(itertools.product(range(q), repeat=r))
    idx = {p: i for i, p in enumerate(pts)}

    def pw(t, k):
        x = 1
        for _ in range(k): x = M[x][t]
        return x
    cols = [tuple(pw(t, k) for k in range(r)) for t in range(q)]

    def dot(a, b):
        s = 0
        for x, y in zip(a, b): s = A[s][M[x][y]]
        return s
    pairs = list(itertools.combinations(range(q), 2))
    coset = []
    for (s, t) in pairs:
        # Basis des Annihilators von U_st (Dimension r-2) per Gauss
        perp = _nullspace(q, A, M, neg, inv, [cols[s], cols[t]], r)
        assert len(perp) == r - 2
        coset.append([sum(dot(xi, p) * q ** i for i, xi in enumerate(perp)) for p in pts])
    return dict(q=q, r=r, A=A, M=M, neg=neg, inv=inv, pts=pts, idx=idx, cols=cols,
                pairs=pairs, coset=coset, dot=dot, ncos=q ** (r - 2))


def _nullspace(q, A, M, neg, inv, rows, n):
    rows = [list(v) for v in rows]; piv = []; rr = 0
    for c in range(n):
        p = next((i for i in range(rr, len(rows)) if rows[i][c]), None)
        if p is None: continue
        rows[rr], rows[p] = rows[p], rows[rr]
        iv = inv[rows[rr][c]]; rows[rr] = [M[iv][x] for x in rows[rr]]
        for i in range(len(rows)):
            if i != rr and rows[i][c]:
                f = rows[i][c]; rows[i] = [A[x][neg[M[f][y]]] for x, y in zip(rows[i], rows[rr])]
        piv.append(c); rr += 1
    free = [c for c in range(n) if c not in piv]
    basis = []
    for fc in free:
        v = [0] * n; v[fc] = 1
        for i, pc in enumerate(piv): v[pc] = neg[rows[i][fc]]
        basis.append(tuple(v))
    return basis


def check_layer(G, W):
    exc = []
    for cs in G['coset']:
        cnt = [0] * G['ncos']
        for w in W: cnt[cs[w]] += 1
        if min(cnt) < 1: return None
        exc.append(sum(cnt) - G['ncos'])
    return exc


def w_matching(G, W):
    import networkx as nx
    Gr = nx.Graph(); Gr.add_nodes_from(W)
    for cs in G['coset']:
        cl = {}
        for w in W: cl.setdefault(cs[w], []).append(w)
        for lst in cl.values():
            for a, b in itertools.combinations(lst, 2): Gr.add_edge(a, b)
    return len(nx.max_weight_matching(Gr, maxcardinality=True)), Gr
