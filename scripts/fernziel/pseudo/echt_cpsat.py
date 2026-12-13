"""delta_echt: kleinste blockierende Menge W in A_q (jede D-Gerade getroffen), CP-SAT.

Aufruf: python3 echt_cpsat.py q zeitlimit_s threads [untergrenze_delta]
Symmetriebruch: 0 in W (Translation).  Optional zusaetzliche Nebenbedingung |W| >= A + untergrenze
(nur mit bewiesener Untergrenze benutzen; wird in der Ausgabe genannt).
Gefundene Mengen werden unabhaengig vom Modell gegen alle Geraden geprueft.
"""
import sys
import time
import numpy as np
from ortools.sat.python import cp_model
import aq

q = int(sys.argv[1]); tl = float(sys.argv[2]); th = int(sys.argv[3])
lb = int(sys.argv[4]) if len(sys.argv) > 4 else None
a = aq.Aq(q)
m = cp_model.CpModel()
x = [m.NewBoolVar(f"x{i}") for i in range(a.n)]
for L in a.lines:
    for row in L:
        m.AddBoolOr([x[i] for i in row])
m.Add(x[0] == 1)
if lb is not None:
    m.Add(sum(x) >= a.A + lb)
m.Minimize(sum(x))


class CB(cp_model.CpSolverSolutionCallback):
    def __init__(self):
        super().__init__(); self.t0 = time.time()

    def on_solution_callback(self):
        print(f"  t={time.time()-self.t0:8.1f}s  |W|={int(self.ObjectiveValue())}  "
              f"delta={int(self.ObjectiveValue())-a.A}  bound={self.BestObjectiveBound():.0f}", flush=True)


s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = tl
s.parameters.num_workers = th
s.parameters.random_seed = 1
print(f"q={q} n={a.n} A={a.A} k={a.k} Geraden={a.k*a.A} zeitlimit={tl} threads={th} lb={lb}", flush=True)
st = s.Solve(m, CB())
print("status", s.StatusName(st), "obj", s.ObjectiveValue(), "bound", s.BestObjectiveBound(),
      "wall", round(s.WallTime(), 1))
W = np.array([i for i in range(a.n) if s.Value(x[i])])
ind = np.zeros(a.n, dtype=bool); ind[W] = True
ok = all(ind[L].any(axis=1).all() for L in a.lines)
print("Pruefung alle Geraden getroffen:", ok, "|W| =", len(W), "delta =", len(W) - a.A)
print("delta_echt in [", int(round(s.BestObjectiveBound())) - a.A, ",", len(W) - a.A, "]")
print("W =", " ".join(map(str, W.tolist())))
