#!/usr/bin/env python3
"""Direkte Suche im Quotienten (CP-SAT): maximiere N_{>=2} - lam * m.

C ⊆ F_q^c trifft jede Gerade mit Richtung u_i - u_j (Ueberdeckung),
m = |C| - q^{c-1} in [1, mmax], N_{>=2} = #{Kopien z - dP mit >= 2 Punkten}.
Ein Zielwert > 0 ist eine Ueberdeckung mit N_{>=2}/e > lam (Lemma Q).
Startloesung (Hinweis): eine Ebene ohne Richtung aus D plus ein Punkt,
falls vorhanden.  Aufruf: maxn.py q c r P lam mmax [zeit_s] [threads] [seed]
"""
import sys
import time
from ortools.sat.python import cp_model
from quot import Quot, parse_P
from koerper import Koerper

q, c, r = map(int, sys.argv[1:4])
spez = sys.argv[4]
lam, mmax = float(sys.argv[5]), int(sys.argv[6])
zeit = float(sys.argv[7]) if len(sys.argv) > 7 else 600
thr = int(sys.argv[8]) if len(sys.argv) > 8 else 2
seed = int(sys.argv[9]) if len(sys.argv) > 9 else 0
P = parse_P(spez, Koerper(q), c, r, seed)
Q = Quot(q, c, r, P)
m = cp_model.CpModel()
x = [m.NewBoolVar("") for _ in Q.pts]
for g in Q.geraden:
    m.AddBoolOr([x[n] for n in g])
b0 = q ** (c - 1)
m.Add(sum(x) >= b0 + 1)
m.Add(sum(x) <= b0 + mmax)
z = []
for k in Q.kopien:
    v = m.NewBoolVar("")
    m.Add(sum(x[n] for n in k) >= 2).OnlyEnforceIf(v)
    z.append(v)
skal = 4
m.Maximize(skal * sum(z) - int(round(skal * lam)) * (sum(x) - b0))
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = zeit
s.parameters.num_workers = thr
s.parameters.random_seed = seed
t0 = time.time()
st = s.Solve(m)
print(f"# q={q} c={c} r={r} P={P} lam={lam} mmax={mmax}")
print(f"status={s.StatusName(st)} zeit={time.time()-t0:.0f}s ziel={s.ObjectiveValue()/skal:.2f} "
      f"schranke={s.BestObjectiveBound()/skal:.2f}")
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    C = [n for n in range(len(Q.pts)) if s.Value(x[n])]
    zz = Q.zaehle(C)
    print(f"|C|={len(C)} m={zz['m']} unbedeckt={zz['unbedeckt']} N2={zz['N2']} "
          f"N2/m={zz['ratio']:.4f} Nk={zz['Nk']}")
    print("S", *C)
