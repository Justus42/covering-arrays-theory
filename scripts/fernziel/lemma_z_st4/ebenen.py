#!/usr/bin/env python3
"""Lineare Transversalen in F_q^4 (Normkurve): 2-dim Unterraeume L mit L cap U_st = 0 fuer alle s < t,
d.h. det(l1, l2, v_s, v_t) != 0.  Aufzaehlung ueber die reduzierte Zeilenstufenform (2x4).
Aufruf: ebenen.py q [--liste datei]   (--liste: je Zeile die Punktindizes von L, fuer fern.py)"""
import sys, itertools
import gf


def det4(A, M, neg, m):
    # Laplace-freie Gauss-Elimination ueber GF(q)
    m = [list(r) for r in m]; n = 4; d = 1
    inv = [None] + [next(b for b in range(len(A)) if M[a][b] == 1) for a in range(1, len(A))]
    for c in range(n):
        p = next((i for i in range(c, n) if m[i][c]), None)
        if p is None: return 0
        if p != c: m[c], m[p] = m[p], m[c]; d = neg[d]
        d = M[d][m[c][c]]; iv = inv[m[c][c]]
        for i in range(c + 1, n):
            if m[i][c]:
                f = M[m[i][c]][iv]
                m[i] = [A[x][neg[M[f][y]]] for x, y in zip(m[i], m[c])]
    return d


def rref_planes(q):
    R = range(q)
    for a, b, c, d in itertools.product(R, R, R, R): yield ((1, 0, a, b), (0, 1, c, d))
    for a, b, c in itertools.product(R, R, R): yield ((1, a, 0, b), (0, 0, 1, c))
    for a, b in itertools.product(R, R): yield ((1, a, b, 0), (0, 0, 0, 1))
    for a, b in itertools.product(R, R): yield ((0, 1, 0, a), (0, 0, 1, b))
    for a in R: yield ((0, 1, a, 0), (0, 0, 0, 1))
    yield ((0, 0, 1, 0), (0, 0, 0, 1))


def linear_transversals(q):
    A, M, neg, inv = gf.field(q)
    cols = [(1, t, M[t][t], M[M[t][t]][t]) for t in range(q)]
    pairs = list(itertools.combinations(range(q), 2))
    res = []
    for l1, l2 in rref_planes(q):
        if all(det4(A, M, neg, [l1, l2, cols[s], cols[t]]) for s, t in pairs):
            res.append((l1, l2))
    return res, A, M


def span_indices(q, A, M, l1, l2):
    out = []
    for x, y in itertools.product(range(q), repeat=2):
        v = tuple(A[M[x][u]][M[y][w]] for u, w in zip(l1, l2))
        out.append(sum(c * q ** (3 - i) for i, c in enumerate(v)))   # gleiche Indizes wie wlift
    return out


if __name__ == "__main__":
    q = int(sys.argv[1])
    res, A, M = linear_transversals(q)
    print(f"q={q}: lineare Transversalen (2-dim Unterraeume) = {len(res)}")
    if '--liste' in sys.argv:
        fn = sys.argv[sys.argv.index('--liste') + 1]
        with open(fn, 'w') as f:
            for l1, l2 in res: f.write(' '.join(map(str, sorted(span_indices(q, A, M, l1, l2)))) + '\n')
