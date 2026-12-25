#!/usr/bin/env python3
"""Ferne W-Schichten (SAT): gibt es W in F_q^4 (Normkurve) mit |W| = q^2 + delta, das jede Nebenklasse
jeder Ebene U_st trifft und KEINE Transversale aus der Liste enthaelt?

Nach Satz S (Schattenzaehlung) gilt fuer delta < q/2 - 1: eine W-Schicht enthaelt eine Transversale T
ganz (dann W = T + delta Punkte, M_W <= tau_W <= delta) oder verfehlt von jeder Transversale mindestens
rho_2 ~ q^2/2 Punkte ("fern").  UNSAT hier heisst: bei diesem q und delta gibt es keine ferne W-Schicht,
sofern die Liste alle Transversalen enthaelt (bei Primzahl q sind das nach transversalen.py, q = 5, 7,
die affinen Ebenen; bei q = 8, 9 wird die volle Liste aus transversalen.py --liste verwendet).

Aufruf: timeout T fern.py q delta [--liste datei] [--solver cadical195]   (Exit 124 = offen)
  ohne --liste: alle affinen Translate aller linearen Transversalen (naehe.linear_transversals)."""
import sys, time, argparse, threading, itertools
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import wlift, naehe

ap = argparse.ArgumentParser()
ap.add_argument('q', type=int); ap.add_argument('delta', type=int)
ap.add_argument('--zeit', type=float, default=None)  # ohne Wirkung; Zeitgrenze von aussen (timeout)
ap.add_argument('--liste', default=None)
ap.add_argument('--solver', default='cadical195')
a = ap.parse_args()
q, d = a.q, a.delta
G = wlift.setup(q); N = len(G['pts']); A = G['A']; pts, idx = G['pts'], G['idx']

# Transversalen durch 0 (als Punktmengen), dann alle Translate
if a.liste:
    T0 = [frozenset(int(z) for z in line.split()) for line in open(a.liste) if line.strip()]
else:
    T0 = [frozenset(L) for L in naehe.linear_transversals(G)]
trans = set()
for T in T0:
    Tl = sorted(T)
    for v in range(N):
        trans.add(frozenset(idx[tuple(A[x][y] for x, y in zip(pts[v], pts[t]))] for t in Tl))
trans = list(trans)

pool = IDPool(start_from=N + 1); cl = []
for cs in G['coset']:
    groups = [[] for _ in range(q * q)]
    for w in range(N): groups[cs[w]].append(w + 1)
    for g in groups:
        cl.append(g)                                    # trifft jede Nebenklasse
        if d < len(g) - 1:                              # redundant: hoechstens 1 + delta
            cl.extend(CardEnc.atmost(lits=g, bound=1 + d, vpool=pool, encoding=EncType.seqcounter).clauses)
cl.extend(CardEnc.equals(lits=list(range(1, N + 1)), bound=q * q + d, vpool=pool,
                         encoding=EncType.seqcounter).clauses)
# Ueberschuss je Richtung genau d folgt aus |W| = q^2 + d und Treffen jeder Nebenklasse.
for T in trans: cl.append([-(t + 1) for t in T])       # enthaelt T nicht
cl.append([1])                                          # Translation: 0 in W
t0 = time.time()
with Solver(name=a.solver, bootstrap_with=cl) as s:
    r = s.solve()
    dt = time.time() - t0
    tag = f"q={q} delta={d} Transversalen={len(trans)} ({len(T0)} durch 0)"
    if r is True:
        W = [v - 1 for v in s.get_model() if 0 < v <= N]
        exc = wlift.check_layer(G, W); assert exc is not None and all(e == d for e in exc)
        assert not any(T <= set(W) for T in trans)
        Mw, _ = wlift.w_matching(G, W)
        fn = f"fern_q{q}_d{d}.txt"; open(fn, 'w').write(' '.join(map(str, W)) + '\n')
        print(f"{tag}: FERNE W-SCHICHT gefunden, M_W={Mw} -> {fn} [{dt:.0f}s]")
    elif r is False:
        print(f"{tag}: UNSAT (jede W-Schicht enthaelt eine Transversale der Liste) [{dt:.0f}s]")
    else:
        print(f"{tag}: offen nach {dt:.0f}s")
