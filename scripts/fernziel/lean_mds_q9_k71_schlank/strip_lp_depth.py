#!/usr/bin/env python3
"""Teilbaum-Farkas fuer den Streifentest: Suchbaum (Regel wie ecTo: erstes zulaessiges offenes Paar mit den wenigsten
verfuegbaren Kandidaten, alle als Kinder) bis Tiefe d; an jedem Knoten der Tiefe d das LP der Restaufgabe
(A_rest x = 1, x >= 0 ueber verfuegbare Kandidaten) loesen. Gezaehlt: Knoten je Tiefe, davon LP-unzulaessig.
Aufruf: strip_lp_depth.py <repo> <id> <i> <a> <d> [<max LPs je Tiefe>]
"""
import sys, gzip, itertools, pathlib, random
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

repo, cid, I, A_, dmax = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5])
maxlp = int(sys.argv[6]) if len(sys.argv) > 6 else 10 ** 9
X = [tuple(map(int, l.split())) for l in gzip.open(repo / f'data/mds_q9/codes/{cid}.txt.gz', 'rt').read().splitlines()]
J = [c for c in range(6) if c != I]
f = [dict() for _ in J]
for b, x in enumerate([x for x in X if x[I] == A_]):
    for k, c in enumerate(J): f[k][x[c]] = b
outer = np.array([[f[k][x[c]] for k, c in enumerate(J)] for x in X if x[I] != A_])
C = np.array([w for w in itertools.permutations(range(9), 5) if (np.array(w) == outer).sum(1).max() <= 2])
N = len(C)
PAIRS = list(itertools.combinations(range(5), 2))
PID = np.stack([p * 81 + C[:, j] * 9 + C[:, k] for p, (j, k) in enumerate(PAIRS)], axis=1)
adm = np.ones(810, bool)
for p in range(10):
    for u in range(9): adm[p * 81 + u * 10] = False
agree = (C[:, None, :] == C[None, :, :]).sum(2)   # N x N
conflict = agree >= 2

def lp_infeasible(avail, hit):
    rows = np.nonzero(adm & ~hit)[0]
    idx = {r: i for i, r in enumerate(rows)}
    cs = np.nonzero(avail)[0]
    data, ri, ci = [], [], []
    for jj, c in enumerate(cs):
        for r in PID[c]:
            if r in idx: data.append(1.0); ri.append(idx[r]); ci.append(jj)
    if len(cs) == 0: return True
    Aeq = csr_matrix((data, (ri, ci)), shape=(len(rows), len(cs)))
    res = linprog(np.zeros(len(cs)), A_eq=Aeq, b_eq=np.ones(len(rows)), bounds=(0, None), method='highs')
    return res.status == 2

def children(avail, hit):
    cnt = np.zeros(810, np.int64)
    np.add.at(cnt, PID[avail].ravel(), 1)
    m = np.where(adm & ~hit, cnt, 1 << 40); i = int(np.argmin(m))
    if m[i] == 1 << 40: return None            # alles gedeckt (Loesung)
    return [int(u) for u in np.nonzero(avail & (PID == i).any(1))[0]]

level = [(np.ones(N, bool), np.zeros(810, bool))]
print(f'{cid} S({I},{A_}): {N} Kandidaten')
for d in range(dmax + 1):
    sample = level if len(level) <= maxlp else random.Random(1).sample(level, maxlp)
    inf = sum(lp_infeasible(av, h) for av, h in sample)
    print(f'Tiefe {d}: Knoten {len(level)}, LP gerechnet {len(sample)}, davon unzulaessig {inf}', flush=True)
    if d == dmax: break
    nxt = []
    for av, h in level:
        ch = children(av, h)
        if ch is None: continue
        for u in ch:
            av2 = av & ~conflict[u]; h2 = h.copy(); h2[PID[u]] = True
            nxt.append((av2, h2))
    level = nxt
