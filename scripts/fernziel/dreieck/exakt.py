#!/usr/bin/env python3
"""Exakte Dreiecks-Designs in der vollen Huelle (CP-SAT, ortools).

Gesucht: S ⊆ L mit u_F ∈ {1, w} fuer alle 2-Flaechen, mindestens einer
schweren Flaeche (u_F = w) und: an jedem Punkt von S bilden die Typen der
schweren Flaechen ein Matching auf [r].
Symmetriebruch: F_{01}(0) schwer, 0 ∈ S (L ist translations- und
permutationshomogen).
Aufruf: exakt.py q r w [zeit_s] [threads]
Ausgabe: Status, bei Erfolg S (Indizes) und Typhistogramm.
"""
import sys
import time
from ortools.sat.python import cp_model
from huelle import Huelle


def baue(H, w, voll=False):
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{n}") for n in range(len(H.pts))]
    h = [m.NewBoolVar(f"h{f}") for f in range(len(H.flaechen))]
    for f, F in enumerate(H.flaechen):
        m.Add(sum(x[n] for n in F) == 1 + (w - 1) * h[f])
    T = len(H.typen)
    for n in range(len(H.pts)):
        fd = H.fdurch[n]
        for t in range(T):
            for s in range(t + 1, T):
                if H.schneiden(t, s):
                    m.AddBoolOr([x[n].Not(), h[fd[t]].Not(), h[fd[s]].Not()])
    n0 = H.idx[tuple([0] * H.r)]
    m.Add(x[n0] == 1)
    m.Add(h[H.fdurch[n0][0]] == 1)
    return m, x, h


def main():
    q, r, w = map(int, sys.argv[1:4])
    zeit = float(sys.argv[4]) if len(sys.argv) > 4 else 600
    thr = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    H = Huelle(q, r)
    m, x, h = baue(H, w)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_workers = thr
    sol.parameters.random_seed = 1
    t0 = time.time()
    st = sol.Solve(m)
    print(f"q={q} r={r} w={w} status={sol.StatusName(st)} zeit={time.time()-t0:.1f}s")
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        S = [n for n in range(len(H.pts)) if sol.Value(x[n])]
        print("|S|", len(S), "e", len(S) - q ** (r - 2))
        print("S", *S)


if __name__ == "__main__":
    main()
