#!/usr/bin/env python3
"""alpha(S) exakt mit CP-SAT (groesste Packung in S), vc = |S| - alpha."""
import sys
from ortools.sat.python import cp_model
from huelle import Huelle, lies


def alpha(H, S, zeit=600.0, arbeiter=4):
    S = sorted(set(S))
    pos = {n: k for k, n in enumerate(S)}
    M = cp_model.CpModel()
    x = [M.NewBoolVar(f"x{k}") for k in range(len(S))]
    gesehen = set()
    for n in S:
        for f in H.fl_von[n]:
            if f in gesehen:
                continue
            gesehen.add(f)
            v = [x[pos[m]] for m in H.flaechen[f] if m in pos]
            if len(v) >= 2:
                M.AddAtMostOne(v)
    M.Maximize(sum(x))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = arbeiter
    sol.parameters.random_seed = 1
    st = sol.StatusName(sol.Solve(M))
    P = [S[k] for k in range(len(S)) if sol.Value(x[k])] if st in ("OPTIMAL", "FEASIBLE") else []
    return round(sol.ObjectiveValue()), round(sol.BestObjectiveBound()), st, P


if __name__ == "__main__":
    for pfad in sys.argv[1:]:
        q, r, pts = lies(pfad)
        H = Huelle(q, r)
        S = [H.idx[p] for p in pts]
        assert H.ist_ueberdeckung(S)
        a, ob, st, _ = alpha(H, S)
        e = H.e(S)
        print(f"{pfad}: q={q} r={r} e={e} alpha={a} ({st}, <= {ob}) "
              f"vc={len(S)-a} vc/e={(len(S)-a)/e:.3f}")
