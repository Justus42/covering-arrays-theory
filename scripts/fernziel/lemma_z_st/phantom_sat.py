#!/usr/bin/env python3
"""Reine W-Phantome (SAT, CaDiCaL): gibt es W in F_q^4 mit |W cap K| = 1 + |P cap K| fuer jede
Nebenklasse K jeder Ebene U_st und W cap P = leer?  P: delta Zentren (pick_P, Saat).
Aufruf: phantom_sat.py q delta saat   (Zeitgrenze von aussen, z. B. timeout; CaDiCaL kennt keinen Abbruch)"""
import sys, time
from pysat.card import CardEnc, EncType
from pysat.formula import CNF, IDPool
from pysat.solvers import Solver
import wlift, pick_P

q, d, seed = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3])
T = float(sys.argv[4]) if len(sys.argv) > 4 else 600
G = wlift.setup(q); N = len(G['pts'])
P = pick_P.pick(q, d, seed)
pool = IDPool(start_from=N + 1)
cnf = CNF()
for p in P: cnf.append([-(p + 1)])
for cs in G['coset']:
    cl = [[] for _ in range(q * q)]
    for w in range(N): cl[cs[w]].append(w + 1)
    pc = [0] * (q * q)
    for p in P: pc[cs[p]] += 1
    for K in range(q * q):
        enc = CardEnc.equals(lits=cl[K], bound=1 + pc[K], vpool=pool, encoding=EncType.seqcounter)
        cnf.extend(enc.clauses)
t0 = time.time()
with Solver(name='cadical153', bootstrap_with=cnf.clauses) as s:
    r = s.solve()
    dt = time.time() - t0
    if r is True:
        W = [v - 1 for v in s.get_model() if 0 < v <= N]
        exc = wlift.check_layer(G, W)
        Mw, _ = wlift.w_matching(G, W)
        print(f"q={q} delta={d} saat={seed} P={P}: REINES PHANTOM gefunden |W|={len(W)} exc={set(exc)} M_W={Mw}")
        with open(f"phantom_q{q}_d{d}_s{seed}.txt", "w") as f: f.write(' '.join(map(str, W)) + '\n')
    elif r is False:
        print(f"q={q} delta={d} saat={seed} P={P}: UNSAT (kein reines Phantom) [{dt:.0f}s]")
    else:
        print(f"q={q} delta={d} saat={seed} P={P}: offen nach {T:.0f}s")
