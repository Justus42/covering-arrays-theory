"""Lineare MDS-Codes [n, k, n-k+1]_9 bis auf Äquivalenz (Vertreter mit Wortliste).
k <= 4: n-Bögen in PG(k-1, 9) mit Standardrahmen (linear_arcs.py aus mds_q9_t7), Bahnreduktion wie lin7.py.
k >= 5: Dualcodes aller Bahnvertreter der Bögen für [n, n-k] (wie lin7.py; Dualraum hier per Kern über GF(9)).
Außerdem rs(k): doppelt erweiterter RS-Code (Polynome vom Grad < k auf GF(9) und Leitkoeffizient)."""
import itertools
import linear_arcs
from linear_arcs import setup
from species import code_graph
from nautyutil import canon_hash

q = 9
F = setup(q); ADD, MUL, INV, NEG = F
FROB = [MUL[MUL[x][x]][x] for x in range(q)]

def norm(p):
    nz = next(x for x in p if x); iv = INV[nz]
    return tuple(MUL[iv][x] for x in p)

def orbit_key(arc):
    n1 = len(arc[0]); best = None
    for perm in itertools.permutations(range(n1)):
        for fr in (False, True):
            img = tuple(sorted(norm(tuple((FROB[p[i]] if fr else p[i]) for i in perm)) for p in arc))
            if best is None or img < best: best = img
    return best

def words_from_gen(G):
    """Alle Wörter des von den Zeilen von G erzeugten Codes (Nachrichten in lexikographischer Ordnung)."""
    n = len(G[0]); out = []
    for msg in itertools.product(range(q), repeat=len(G)):
        w = [0] * n
        for a, row in zip(msg, G):
            if a:
                for i in range(n): w[i] = ADD[w[i]][MUL[a][row[i]]]
        out.append(tuple(w))
    return out

def nullspace(G):
    """Basis des Kerns {h : G h^T = 0} über GF(9)."""
    M = [list(r) for r in G]; n = len(M[0]); piv = []; r = 0
    for c in range(n):
        p = next((i for i in range(r, len(M)) if M[i][c]), None)
        if p is None: continue
        M[r], M[p] = M[p], M[r]; iv = INV[M[r][c]]; M[r] = [MUL[iv][x] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = NEG[M[i][c]]; M[i] = [ADD[a][MUL[f][b]] for a, b in zip(M[i], M[r])]
        piv.append(c); r += 1
    free = [c for c in range(n) if c not in piv]; B = []
    for fc in free:
        h = [0] * n; h[fc] = 1
        for i, pc in enumerate(piv): h[pc] = NEG[M[i][fc]]
        B.append(h)
    return B

def linear_reps(n, k):
    if k <= 4:
        h, na = linear_arcs.linear_classes(q, k - 1, n, orbit_key)
        return h
    kd = n - k   # Dualdimension
    store = []
    orig_h, orig_g = linear_arcs.canon_hash, linear_arcs.code_graph
    linear_arcs.canon_hash = lambda *a, _c=[0]: (_c.__setitem__(0, _c[0] + 1), _c[0])[1]
    linear_arcs.code_graph = lambda code, kk, qq: (store.append(code), 0, 0)
    try:
        linear_arcs.linear_classes(q, kd - 1, n, orbit_key)
    finally:
        linear_arcs.canon_hash, linear_arcs.code_graph = orig_h, orig_g
    res = {}
    for code in store:
        # Erzeugermatrix des Bogencodes: Bilder der Einheitsnachrichten
        G = [list(code[q ** (kd - 1 - i)]) for i in range(kd)]
        D = words_from_gen(nullspace(G))
        assert len(D) == q ** k and len(set(D)) == len(D)
        res.setdefault(canon_hash(*code_graph(D, n, q)), D)
    return res

def rs(k):
    """[10, k, 11-k]_9: (f(0), ..., f(8), Koeffizient von x^(k-1)) für deg f < k."""
    G = []
    for j in range(k):
        row = []
        for x in range(q):
            v = 1
            for _ in range(j): v = MUL[v][x]
            row.append(v)
        row.append(1 if j == k - 1 else 0)
        G.append(row)
    return words_from_gen(G)

def glynn():
    """Glynns 10-Bogen in PG(4,9): (1, x, x^2 + eta x^6, x^3, x^4), x in GF(9), und (0,0,0,0,1); eta^4 = -1."""
    pw = lambda a, e: 1 if e == 0 else MUL[a][pw(a, e - 1)]
    NEGONE = next(a for a in range(q) if ADD[a][1] == 0)
    for eta in range(2, q):
        if pw(eta, 4) != NEGONE: continue
        pts = [(1, x, ADD[pw(x, 2)][MUL[eta][pw(x, 6)]], pw(x, 3), pw(x, 4)) for x in range(q)] + [(0, 0, 0, 0, 1)]
        if all(linear_arcs.rank(list(S), q, F) == 5 for S in itertools.combinations(pts, 5)):
            G = [[p[i] for p in pts] for i in range(5)]
            return words_from_gen(G), eta
    return None, None
