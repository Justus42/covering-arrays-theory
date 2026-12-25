#!/usr/bin/env python3
"""Max. Matchingzahl M_W fuer W in F_q^4, |W| = q^2 + delta, W trifft jede Nebenklasse
jeder Ebene U_st = <v_s,v_t> (v_t Normkurve).  Lift S = Lambda^{-1}(W) ist eine Schicht
mit c = delta*Q/q^2 und q^(q-4) M_W <= M(S) <= q^(q-4) tau_W <= 2 q^(q-4) M_W.

Aufruf: w_cpsat.py q delta zeit threads seed [--P i,j,...] [--out datei] [--hint datei]
  (--hint ergaenzt gegenueber scripts/fernziel/lemma_z_st/w_cpsat.py: Startbelegung fuer x)
  --P: vorgeschriebenes Korrekturmultiset (Punktindizes); dann Belegung jeder
       Nebenklasse K genau 1 + |P cap K|  (Phantomfall, wenn P nicht in W).
  --nichtP: zusaetzlich P disjunkt zu W erzwingen.
"""
import sys, argparse
from ortools.sat.python import cp_model
import wlift

ap = argparse.ArgumentParser()
ap.add_argument('q', type=int); ap.add_argument('delta', type=int)
ap.add_argument('zeit', type=float); ap.add_argument('threads', type=int)
ap.add_argument('seed', type=int)
ap.add_argument('--P', default=None); ap.add_argument('--nichtP', action='store_true')
ap.add_argument('--out', default=None)
ap.add_argument('--hint', default=None)  # Datei mit Punktindizes einer Startschicht (z. B. Ebene + delta Punkte)
a = ap.parse_args()
q, d = a.q, a.delta
G = wlift.setup(q)
N = len(G['pts'])
P = [int(z) for z in a.P.split(',')] if a.P else None
md = cp_model.CpModel()
x = [md.NewBoolVar('') for _ in range(N)]
mvars = [[] for _ in range(N)]
nm = 0
for k, cs in enumerate(G['coset']):
    cl = [[] for _ in range(q * q)]
    for w in range(N): cl[cs[w]].append(w)
    pc = [0] * (q * q)
    if P:
        for p in P: pc[cs[p]] += 1
    es = []
    for K, lst in enumerate(cl):
        if P is not None:
            md.Add(sum(x[w] for w in lst) == 1 + pc[K]); emax = pc[K]
        else:
            e = md.NewIntVar(0, d, ''); es.append(e); emax = d
            md.Add(sum(x[w] for w in lst) == 1 + e)
        if emax == 0: continue
        ms = []
        for w in lst:
            v = md.NewBoolVar(''); ms.append(v); mvars[w].append(v); nm += 1
        kk = md.NewIntVar(0, emax, '')
        md.Add(sum(ms) == 2 * kk)
        if P is None: md.Add(kk <= e)
    if P is None: md.Add(sum(es) == d)
for w in range(N):
    if mvars[w]: md.Add(sum(mvars[w]) <= x[w])
md.Add(sum(x) == q * q + d)
if P is None:
    md.Add(x[0] == 1)          # Translation
if P and a.nichtP:
    for p in set(P): md.Add(x[p] == 0)
if a.hint:
    H = {int(z) for z in open(a.hint).read().split()}
    for w in range(N): md.AddHint(x[w], w in H)
obj = sum(v for l in mvars for v in l)
md.Maximize(obj)
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = a.zeit
s.parameters.num_workers = a.threads
s.parameters.random_seed = a.seed
st = s.Solve(md)
name = s.StatusName(st)
if name in ('OPTIMAL', 'FEASIBLE'):
    W = [w for w in range(N) if s.Value(x[w])]
    exc = wlift.check_layer(G, W)
    assert exc is not None and all(e == d for e in exc)
    Mw, _ = wlift.w_matching(G, W)
    print(f"q={q} delta={d} P={P} nichtP={a.nichtP}: {name} M_W={Mw} "
          f"(Modell {int(round(s.ObjectiveValue()))//2}, Schranke {int(s.BestObjectiveBound())//2}) "
          f"M_W/(q^2 delta)={Mw/(q*q*d):.4f} C(q,2)delta={q*(q-1)//2*d}")
    if a.out:
        with open(a.out, 'w') as f: f.write(' '.join(map(str, W)) + '\n')
else:
    print(f"q={q} delta={d} P={P} nichtP={a.nichtP}: {name} (Schranke {s.BestObjectiveBound()})")
