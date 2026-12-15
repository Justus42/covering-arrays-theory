#!/usr/bin/env python3
"""Kleinstes e eines exakten Designs in der vollen Huelle (CP-SAT).
Aufruf: mine.py q r w [zeit_s] [threads]"""
import sys
import time
from ortools.sat.python import cp_model
from exakt import baue
from huelle import Huelle

q, r, w = map(int, sys.argv[1:4])
zeit = float(sys.argv[4]) if len(sys.argv) > 4 else 300
thr = int(sys.argv[5]) if len(sys.argv) > 5 else 2
H = Huelle(q, r)
m, x, h = baue(H, w)
m.Minimize(sum(x))
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = zeit
s.parameters.num_workers = thr
s.parameters.random_seed = 1
t0 = time.time()
st = s.Solve(m)
b = q ** (r - 2)
print(f"mine q={q} r={r} w={w} status={s.StatusName(st)} zeit={time.time()-t0:.0f}s "
      f"e_best={int(s.ObjectiveValue()) - b if st in (2, 4) else None} "
      f"e_schranke={int(s.BestObjectiveBound()) - b}", flush=True)
