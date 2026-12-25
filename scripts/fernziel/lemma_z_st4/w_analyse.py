#!/usr/bin/env python3
"""Analyse einer W-Menge (Datei mit Punktindizes): Ueberschussmarginalen, Korrekturmultiset
(CP-SAT: Multiset P der Masse delta mit pi_k(P) = e_k fuer alle Richtungen k), M_W, tau_W."""
import sys, itertools
from ortools.sat.python import cp_model
import wlift

def analyse(G, W, verbose=True):
    q = G['q']; N = len(G['pts'])
    exc = wlift.check_layer(G, W); assert exc is not None
    d = exc[0]; assert all(e == d for e in exc)
    Mw, Gr = wlift.w_matching(G, W)
    # tau_W exakt (CP-SAT)
    md = cp_model.CpModel(); y = {w: md.NewBoolVar('') for w in W}
    for a, b in Gr.edges(): md.AddBoolOr([y[a], y[b]])
    md.Minimize(sum(y.values())); s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 60
    s.Solve(md); tau = int(s.ObjectiveValue())
    # Korrekturmultiset
    ecnt = []
    for cs in G['coset']:
        cnt = [0] * (q * q)
        for w in W: cnt[cs[w]] += 1
        ecnt.append([c - 1 for c in cnt])
    md = cp_model.CpModel(); z = [md.NewIntVar(0, d, '') for _ in range(N)]
    for k, cs in enumerate(G['coset']):
        cl = [[] for _ in range(q * q)]
        for w in range(N): cl[cs[w]].append(w)
        for K in range(q * q): md.Add(sum(z[w] for w in cl[K]) == ecnt[k][K])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = 60
    st = s.Solve(md)
    if s.StatusName(st) in ('OPTIMAL', 'FEASIBLE'):
        P = [w for w in range(N) for _ in range(s.Value(z[w]))]
        # Eindeutigkeit: anderes P?
        md.Add(sum(z[w] for w in set(P)) <= len(P) - 1)
        st2 = s.Solve(md); uniq = s.StatusName(st2) == 'INFEASIBLE'
        real = sum(1 for p in P if p in set(W))
        Pinfo = f"P={P} (eindeutig={uniq}, davon in W: {real})"
    else:
        Pinfo = f"kein Korrekturmultiset ({s.StatusName(st)})"
    if verbose:
        print(f"  |W|={len(W)} delta={d} M_W={Mw} tau_W={tau} {Pinfo}")
    return d, Mw, tau, Pinfo

if __name__ == "__main__":
    q = int(sys.argv[1]); G = wlift.setup(q)
    W = [int(z) for z in open(sys.argv[2]).read().split()]
    analyse(G, W)
