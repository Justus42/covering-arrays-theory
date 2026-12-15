#!/usr/bin/env python3
"""Leichter Ueberschuss, den eine schwere Flaeche erzwingt (CP-SAT).

Ueberdeckung S der vollen Huelle; schwer := u_F >= 3, leicht := u_F <= 2.
An jedem Punkt von S bilden die schweren Typen ein Matching.  Erzwungen:
0 ∈ S und u(F_{01}(0)) >= w.  Variante 'A' verbietet zusaetzlich, dass
F_{23}(0) schwer ist (r >= 4).  Minimiert wird der leichte Ueberschuss
Lambda = #{F : u_F = 2} (Summe ueber alle Typen).
Ausgabe: Lambda (bestes, Schranke), e, schwerer Ueberschuss je Typ.
Aufruf: kosten.py q r w variante(B|A) [zeit_s] [threads]
"""
import sys
import time
from ortools.sat.python import cp_model
from huelle import Huelle

q, r, w = map(int, sys.argv[1:4])
var = sys.argv[4]
zeit = float(sys.argv[5]) if len(sys.argv) > 5 else 300
thr = int(sys.argv[6]) if len(sys.argv) > 6 else 2
H = Huelle(q, r)
m = cp_model.CpModel()
x = [m.NewBoolVar("") for _ in H.pts]
h = [m.NewBoolVar("") for _ in H.flaechen]
l = [m.NewBoolVar("") for _ in H.flaechen]
for f, F in enumerate(H.flaechen):
    u = sum(x[n] for n in F)
    m.Add(u >= 1)
    m.Add(u >= 3).OnlyEnforceIf(h[f])
    m.Add(u <= 2).OnlyEnforceIf(h[f].Not())
    m.Add(u == 2).OnlyEnforceIf(l[f])
    m.Add(u == 1).OnlyEnforceIf([l[f].Not(), h[f].Not()])
    m.AddImplication(h[f], l[f].Not())
T = len(H.typen)
for n in range(len(H.pts)):
    fd = H.fdurch[n]
    for t in range(T):
        for s in range(t + 1, T):
            if H.schneiden(t, s):
                m.AddBoolOr([x[n].Not(), h[fd[t]].Not(), h[fd[s]].Not()])
n0 = H.idx[tuple([0] * r)]
m.Add(x[n0] == 1)
f0 = H.fdurch[n0][0]
m.Add(sum(x[n] for n in H.flaechen[f0]) >= w)
if var == 'A':
    m.Add(h[H.fdurch[n0][H.typen.index((2, 3))]] == 0)
m.Minimize(sum(l))
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = zeit
s.parameters.num_workers = thr
s.parameters.random_seed = 1
t0 = time.time()
st = s.Solve(m)
out = f"kosten q={q} r={r} w={w} var={var} status={s.StatusName(st)} zeit={time.time()-t0:.0f}s"
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    S = [n for n in range(len(H.pts)) if s.Value(x[n])]
    e = len(S) - q ** (r - 2)
    hv = sum(sum(s.Value(x[n]) for n in F) - 1 for f, F in enumerate(H.flaechen) if s.Value(h[f]))
    out += (f" Lambda={int(s.ObjectiveValue())} schranke={int(s.BestObjectiveBound())}"
            f" e={e} schwer_gesamt={hv} C(r,2)e={T*e}")
print(out, flush=True)
