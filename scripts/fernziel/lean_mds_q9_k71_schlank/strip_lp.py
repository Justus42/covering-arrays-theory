#!/usr/bin/env python3
"""LP-Relaxation des Streifentests und ganzzahlige Farkas-Zertifikate.

Aufruf: strip_lp.py <repo> <ids-Datei> <i> <a> <ausgabe-dir> [--labels]
Fuer jede Spezies X: Streifen S(i,a) normiert, Kandidaten (verschiedene Eintraege, <= 2 Uebereinstimmungen mit jedem
Aussenwort von X), Matrix A: Zeilen = 720 Paare (j<k, u != v), Spalten = Kandidaten (je 10 Einsen).
Ein Streifen liefert x in {0,1}^N mit A x = 1. Farkas: gibt es y (ganzzahlig) mit A^T y <= 0 und 1^T y > 0, so hat
A x = 1, x >= 0 keine Loesung, also gibt es keinen Streifen.
--labels: zusaetzlich die Labelgleichungen (Label s = 1..8 hat in Spalte j das Symbol v genau einmal; Variablen
(w, s); Symmetriebrechung wie strip_joint.c: Wort mit w_0 = 0 nur mit Label s = w_1).
Suche: LP max t  u.d.N.  A^T y + t <= 0, 1^T y = 1, t <= 1 (HiGHS). Bei t* > 0 wird y skaliert und gerundet, und
die ganzzahlige Bedingung wird exakt geprueft. Zertifikat: <ausgabe-dir>/<id>.json mit y als ganze Zahlen je Zeile.
"""
import sys, gzip, json, itertools, pathlib
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

repo, idsf, I, A_, outd = pathlib.Path(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), pathlib.Path(sys.argv[5])
labels = '--labels' in sys.argv
outd.mkdir(parents=True, exist_ok=True)
PAIRS = list(itertools.combinations(range(5), 2))

def strip_data(cid):
    X = [tuple(map(int, l.split())) for l in gzip.open(repo / f'data/mds_q9/codes/{cid}.txt.gz', 'rt').read().splitlines()]
    J = [c for c in range(6) if c != I]
    f = [dict() for _ in J]
    for b, x in enumerate([x for x in X if x[I] == A_]):
        for k, c in enumerate(J): f[k][x[c]] = b
    outer = np.array([[f[k][x[c]] for k, c in enumerate(J)] for x in X if x[I] != A_])
    cands = [w for w in itertools.permutations(range(9), 5) if (np.array(w) == outer).sum(1).max() <= 2]
    return cands

def rows_of(w):
    r = []
    for p, (j, k) in enumerate(PAIRS):
        u, v = w[j], w[k]
        r.append(p * 72 + u * 8 + (v if v < u else v - 1))
    return r

def build(cands):
    cols = []
    if not labels:
        for w in cands: cols.append(rows_of(w))
        nrows = 720
    else:
        for w in cands:
            for s in range(1, 9):
                if w[0] == 0 and s != w[1]: continue
                cols.append(rows_of(w) + [720 + (s - 1) * 45 + j * 9 + w[j] for j in range(5)])
        nrows = 1080
    return cols, nrows

def farkas(cols, nrows):
    N = len(cols)
    # Variablen: y (nrows, frei), t; Ziel max t -> min -t
    data, ri, ci = [], [], []
    for c, rs in enumerate(cols):
        for r in rs: data.append(1.0); ri.append(c); ci.append(r)
        data.append(1.0); ri.append(c); ci.append(nrows)
    Aub = csr_matrix((data, (ri, ci)), shape=(N, nrows + 1))
    Aeq = csr_matrix((np.ones(nrows), (np.zeros(nrows, int), np.arange(nrows))), shape=(1, nrows + 1))
    cobj = np.zeros(nrows + 1); cobj[-1] = -1.0
    bounds = [(-1e4, 1e4)] * nrows + [(None, 1.0)]
    res = linprog(cobj, A_ub=Aub, b_ub=np.zeros(N), A_eq=Aeq, b_eq=[1.0], bounds=bounds, method='highs')
    if res.status != 0: return None, res.status, None
    t = -res.fun
    if t <= 1e-9: return None, 0, t
    y = res.x[:nrows]
    for D in (10 ** 3, 10 ** 4, 10 ** 5, 10 ** 6, 10 ** 7):
        yi = [int(round(v * D)) for v in y]
        if sum(yi) > 0 and all(sum(yi[r] for r in rs) <= 0 for rs in cols):
            return yi, 0, t
    return None, 0, t

ids = open(idsf).read().split()
for cid in ids:
    cands = strip_data(cid)
    cols, nrows = build(cands)
    yi, st, t = farkas(cols, nrows)
    if yi is not None:
        nz = sum(1 for v in yi if v); mx = max(abs(v) for v in yi)
        json.dump({'id': cid, 'i': I, 'a': A_, 'labels': labels, 'kandidaten': len(cands), 'zeilen': nrows,
                   'y': yi}, open(outd / f'{cid}.json', 'w'))
        print(f'{cid}\tFARKAS\tKandidaten {len(cands)}\tSpalten {len(cols)}\tt*={t:.4g}\tnichtnull {nz}\tmax|y| {mx}', flush=True)
    else:
        print(f'{cid}\tKEIN-ZERTIFIKAT\tKandidaten {len(cands)}\tSpalten {len(cols)}\tstatus {st}\tt*={t}', flush=True)
