#!/usr/bin/env python3
"""Entscheidung (SAT, CaDiCaL): gibt es W in F_q^4 (Normkurven-Spalten), |W| = q^2+delta, das jede
Nebenklasse jeder Ebene U_st trifft, mit M_W >= m?  Kodierung: m_{k,w} (w ueber Richtung k
gematcht), gerade Paritaet je Nebenklasse, sum_k m_{k,w} <= x_w; Nebenklassenbelegung <= 1+delta.
Aufruf: w_sat.py q delta m   (Zeitgrenze von aussen, z. B. timeout)"""
import sys, time
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import wlift

q, d, mt = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
T = float(sys.argv[4]) if len(sys.argv) > 4 else 600
G = wlift.setup(q); N = len(G['pts'])
pool = IDPool(start_from=N + 1); cl = []
X = lambda i: i + 1
def xor_even(lits):
    acc = lits[0]
    for l in lits[1:]:
        z = pool.id(); a = acc
        cl.extend([[-z, a, l], [-z, -a, -l], [z, -a, l], [z, a, -l]]); acc = z
    cl.append([-acc])
mw = [[] for _ in range(N)]; allm = []
for cs in G['coset']:
    cls = [[] for _ in range(q * q)]
    for w in range(N): cls[cs[w]].append(w)
    for K in cls:
        xs = [X(w) for w in K]
        cl.append(xs)
        cl.extend(CardEnc.atmost(xs, bound=1 + d, vpool=pool, encoding=EncType.seqcounter).clauses)
        ms = []
        for w in K:
            v = pool.id(); ms.append(v); mw[w].append(v); cl.append([-v, X(w)])
        xor_even(ms); allm.extend(ms)
for w in range(N):
    cl.extend(CardEnc.atmost(mw[w], bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
cl.extend(CardEnc.equals([X(w) for w in range(N)], bound=q * q + d, vpool=pool, encoding=EncType.totalizer).clauses)
cl.extend(CardEnc.atleast(allm, bound=2 * mt, vpool=pool, encoding=EncType.totalizer).clauses)
cl.append([X(0)])
t0 = time.time()
with Solver(name='cadical153', bootstrap_with=cl) as s:
    r = s.solve(); dt = time.time() - t0
    if r is True:
        md = set(v for v in s.get_model() if v > 0)
        W = [w for w in range(N) if X(w) in md]
        exc = wlift.check_layer(G, W); Mw, _ = wlift.w_matching(G, W)
        assert exc is not None and set(exc) == {d} and Mw >= mt
        fn = f"W_q{q}_d{d}_M{Mw}.txt"; open(fn, 'w').write(' '.join(map(str, W)) + '\n')
        print(f"q={q} delta={d} M_W>={mt}: SAT, Zeuge M_W={Mw} -> {fn} [{dt:.0f}s]")
    elif r is False:
        print(f"q={q} delta={d} M_W>={mt}: UNSAT [{dt:.0f}s]")
    else:
        print(f"q={q} delta={d} M_W>={mt}: offen nach {T:.0f}s")
