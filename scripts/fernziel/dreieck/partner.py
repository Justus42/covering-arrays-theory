#!/usr/bin/env python3
"""Partnerbedingung im 4-Flach (CP-SAT): Gibt es fuer r = 4 ein exaktes Design
(u_F in {1, w}, schwere Typen je Punkt ein Matching), in dem der Punkt 0 die
schwere Flaeche vom Typ {0,1} hat, aber die Flaeche vom Typ {2,3} durch 0
nicht schwer ist?  Aufruf: partner.py q w [zeit_s] [threads]
"""
import sys
import time
from ortools.sat.python import cp_model
from exakt import baue
from huelle import Huelle

q, w = int(sys.argv[1]), int(sys.argv[2])
zeit = float(sys.argv[3]) if len(sys.argv) > 3 else 300
thr = int(sys.argv[4]) if len(sys.argv) > 4 else 2
H = Huelle(q, 4)
m, x, h = baue(H, w)
n0 = H.idx[(0, 0, 0, 0)]
m.Add(h[H.fdurch[n0][5]] == 0)
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = zeit
s.parameters.num_workers = thr
s.parameters.random_seed = 1
t = time.time()
st = s.Solve(m)
print(f"partner q={q} w={w} status={s.StatusName(st)} zeit={time.time()-t:.1f}s", flush=True)
