#!/usr/bin/env python3
"""Stabilitaetsprofil im r-Flach der linearen Huelle (kleine q, exakt per CP-SAT).

1. Zaehlt alle Transversalen S0 des r-Flachs (jede 2-Flaeche genau einmal):
   CP-SAT, Aufzaehlung aller Loesungen.
2. Fuer t = 1, 2, ...:   eps(t) = min { e(S) : S trifft jede 2-Flaeche,
                                        tau(S) >= t },
   also |S ∩ S0| <= q^(r-2) - t fuer JEDE Transversale S0.  Je gefundenem S
   werden sigma und tau nachgerechnet (kugel.py, tau.py).

Stabilitaet (Bericht §3) hiesse eps(t) >= t / C.

Aufruf: stabil.py <q> <r> <zeit je t> [t_max]
"""
import sys

from ortools.sat.python import cp_model

from kugel import Huelle
from tau import tau


class Sammler(cp_model.CpSolverSolutionCallback):
    def __init__(self, t, grenze):
        super().__init__()
        self.t, self.loes, self.grenze = t, [], grenze

    def on_solution_callback(self):
        self.loes.append(frozenset(i for i, v in enumerate(self.t) if self.Value(v)))
        if len(self.loes) >= self.grenze:
            self.StopSearch()


def transversalen(H, grenze=200000, zeit=600.0):
    M = cp_model.CpModel()
    t = [M.NewBoolVar(f"t{i}") for i in range(len(H.L))]
    for v in H.flaechen.values():
        M.AddExactlyOne([t[i] for i in v])
    sol = cp_model.CpSolver()
    sol.parameters.enumerate_all_solutions = True
    sol.parameters.num_search_workers = 1
    sol.parameters.max_time_in_seconds = zeit
    cb = Sammler(t, grenze)
    st = sol.StatusName(sol.Solve(M, cb))
    return cb.loes, st


def main():
    q, r, zeit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
    tmax = int(sys.argv[4]) if len(sys.argv) > 4 else q ** (r - 2)
    H = Huelle(q, r)
    base = q ** (r - 2)
    tr, st = transversalen(H)
    vollst = st == "OPTIMAL"
    # linear/affin: Nebenklassen von Hyperebenen von L
    lin = 0
    for S0 in tr:
        pts = [H.L[i] for i in S0]
        o = pts[0]
        diff = {tuple(H.add[a][H.neg[b]] for a, b in zip(p, o)) for p in pts}
        lin += all(tuple(H.add[a][b] for a, b in zip(u, w)) in diff
                   for u in diff for w in diff)
    print(f"# stabil.py q={q} r={r}: {len(tr)} Transversalen "
          f"(Aufzaehlung {'vollstaendig' if vollst else 'NICHT vollstaendig: ' + st}), "
          f"davon additiv abgeschlossene Nebenklassen: {lin}")
    g = r * (r - 2) * (q + r - 2) / 2
    print(f"# t | min e mit tau >= t | Status | untere Schranke | tau(S) | sigma | "
          f"sigma/e | sigma/(e+tau) [Satz 5: <= {g:g}]")
    sys.stdout.flush()
    for t in range(1, tmax + 1):
        M = cp_model.CpModel()
        s = [M.NewBoolVar(f"s{i}") for i in range(len(H.L))]
        for v in H.flaechen.values():
            M.AddBoolOr([s[i] for i in v])
        for S0 in tr:
            M.Add(sum(s[i] for i in S0) <= base - t)
        M.Minimize(sum(s))
        sol = cp_model.CpSolver()
        sol.parameters.max_time_in_seconds = zeit
        sol.parameters.num_search_workers = 4
        sol.parameters.random_seed = 1
        st = sol.StatusName(sol.Solve(M))
        if st not in ("OPTIMAL", "FEASIBLE"):
            print(t, "| - |", st, flush=True)
            if st == "INFEASIBLE":
                break
            continue
        S = [i for i in range(len(H.L)) if sol.Value(s[i])]
        a = H.auswertung(S)
        tv = base - max(len(set(S) & S0) for S0 in tr)
        assert tv >= t
        lb = round(sol.BestObjectiveBound()) - base
        print(t, "|", a["e"], "|", st, "|", lb, "|", tv, "|", a["sigma"], "|",
              "%.3f" % (a["sigma"] / a["e"]), "|",
              "%.3f" % (a["sigma"] / (a["e"] + tv)), flush=True)
        assert a["sigma"] <= (a["e"] + tv) * g


if __name__ == "__main__":
    main()
