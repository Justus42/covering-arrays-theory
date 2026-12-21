"""Lineare MDS-Codes [k, n+1, k-n]_q bis auf Code-Äquivalenz: k-Bögen in PG(n, q), die den Standardrahmen
(e_0..e_n, (1,..,1)) enthalten (jeder Bogen mit k >= n+2 ist projektiv äquivalent zu einem solchen).
Klassen über die kanonische Form des Codes (nauty). Aufruf: python3 linear_arcs.py q n k."""
import sys, itertools
from planes import gf
from species import code_graph
from nautyutil import canon_hash

def setup(q):
    add, mul = gf(q)
    inv = [None] + [next(b for b in range(1, q) if mul[a][b] == 1) for a in range(1, q)]
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    return add, mul, inv, neg

def rank(vecs, q, F):
    add, mul, inv, neg = F
    M = [list(v) for v in vecs]
    r = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None: continue
        M[r], M[piv] = M[piv], M[r]
        iv = inv[M[r][c]]
        M[r] = [mul[iv][x] for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                f = neg[M[i][c]]
                M[i] = [add[a][mul[f][b]] for a, b in zip(M[i], M[r])]
        r += 1
    return r

def points(q, n):
    pts = []
    for v in itertools.product(range(q), repeat=n + 1):
        nz = next((x for x in v if x), None)
        if nz == 1: pts.append(v)
    return pts

def linear_classes(q, n, k, orbit_key=None):
    """orbit_key(arc_points) (optional): Bahnschlüssel unter einer Untergruppe des Rahmenstabilisators;
    Bögen mit schon gesehenem Schlüssel sind projektiv äquivalent und werden übersprungen."""
    F = setup(q)
    add, mul, inv, neg = F
    pts = points(q, n)
    N = len(pts)
    idx = {p: i for i, p in enumerate(pts)}
    def dot(h, p):
        s = 0
        for x, y in zip(h, p): s = add[s][mul[x][y]]
        return s
    # Hyperebenen = Punkte des Dualraums; Bitmasken
    hyp_pts = [0] * N          # Hyperebene -> Punktmaske
    pt_hyps = [0] * N          # Punkt -> Hyperebenenmaske
    for hi, h in enumerate(pts):
        for pi, p in enumerate(pts):
            if dot(h, p) == 0:
                hyp_pts[hi] |= 1 << pi
                pt_hyps[pi] |= 1 << hi
    def span_hyp(S):
        m = -1
        for p in S: m &= pt_hyps[p]
        assert m and m & (m - 1) == 0, "Punkte nicht unabhängig"
        return m.bit_length() - 1
    frame = [idx[tuple(1 if j == i else 0 for j in range(n + 1))] for i in range(n + 1)] + [idx[tuple([1] * (n + 1))]]
    forb = 0
    for S in itertools.combinations(frame, n):
        forb |= hyp_pts[span_hyp(S)]
    arcs = []
    def rec(arc, forb, start):
        if len(arc) == k:
            arcs.append([pts[i] for i in arc]); return
        for p in range(start, N):
            if forb >> p & 1: continue
            f2 = forb
            for S in itertools.combinations(arc, n - 1):
                f2 |= hyp_pts[span_hyp(tuple(S) + (p,))]
            rec(arc + [p], f2, p + 1)
    # Zusatzpunkte in aufsteigender Reihenfolge (Rahmenpunkte sind fest)
    rec(frame, forb | sum(1 << f for f in frame), 0)
    hashes = {}
    seen = set()
    for a in arcs:
        if orbit_key is not None:
            key = orbit_key(a)
            if key in seen: continue
            seen.add(key)
        code = []
        for msg in itertools.product(range(q), repeat=n + 1):
            w = []
            for c in a:
                s = 0
                for x, y in zip(msg, c): s = add[s][mul[x][y]]
                w.append(s)
            code.append(tuple(w))
        h = canon_hash(*code_graph(code, k, q))
        hashes.setdefault(h, code)
    return hashes, len(arcs)

if __name__ == "__main__":
    q, n, k = map(int, sys.argv[1:4])
    h, na = linear_classes(q, n, k)
    print(f"q={q}: {k}-Bögen in PG({n},{q}) mit Standardrahmen: {na}; Klassen linearer [{k},{n+1},{k-n}]_{q}-Codes: {len(h)}")
