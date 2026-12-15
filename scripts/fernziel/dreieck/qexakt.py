#!/usr/bin/env python3
"""Exakte Dreiecks-Designs im Quotienten F_q^c (CP-SAT, ortools).

C ⊆ F_q^c: jede Gerade mit Richtung u_i - u_j trifft C in 1 oder w Punkten;
an jedem Punkt von C bilden die Paare {i,j} aller schweren Richtungen ein
Matching (Richtungen, deren Paare kein Matching sind, sind nie schwer);
mindestens eine schwere Gerade (durch 0, 0 ∈ C; Translationssymmetrie).
Nach Lemma Q ist S(C) dann ein exaktes Design in L mit
N_{>=2}/e = #{Kopien mit k >= 2}/(|C| - q^{c-1}).
Aufruf: qexakt.py q c r P w [zeit_s] [threads] [seed]
  P: 'f2', 'f2ohne6,7', 'zufall' (mit seed) oder explizit 'x,y,z;...'
"""
import sys
import time
from ortools.sat.python import cp_model
from quot import Quot, parse_P


def main():
    q, c, r = map(int, sys.argv[1:4])
    spez, w = sys.argv[4], int(sys.argv[5])
    zeit = float(sys.argv[6]) if len(sys.argv) > 6 else 300
    thr = int(sys.argv[7]) if len(sys.argv) > 7 else 4
    seed = int(sys.argv[8]) if len(sys.argv) > 8 else 0
    from koerper import Koerper
    P = parse_P(spez, Koerper(q), c, r, seed)
    Q = Quot(q, c, r, P)
    print(f"# q={q} c={c} r={r} P={P} w={w}")
    print("# Richtungen:", [(d, pr) for d, pr in Q.richt])
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in Q.pts]
    h = [m.NewBoolVar("") for _ in Q.geraden]
    mat = [Q.ist_matching(pr) for _, pr in Q.richt]
    for g, G in enumerate(Q.geraden):
        m.Add(sum(x[n] for n in G) == 1 + (w - 1) * h[g])
        if not mat[Q.grichtung[g]]:
            m.Add(h[g] == 0)
    R = len(Q.richt)
    konflikt = [(a, b) for a in range(R) for b in range(a + 1, R)
                if mat[a] and mat[b] and not Q.ist_matching(Q.richt[a][1] + Q.richt[b][1])]
    for n in range(len(Q.pts)):
        for a, b in konflikt:
            m.AddBoolOr([x[n].Not(), h[Q.gdurch[n][a]].Not(), h[Q.gdurch[n][b]].Not()])
    n0 = Q.idx[tuple([0] * c)]
    m.Add(x[n0] == 1)
    a0 = mat.index(True)
    m.Add(h[Q.gdurch[n0][a0]] == 1)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_workers = thr
    sol.parameters.random_seed = seed
    t0 = time.time()
    st = sol.Solve(m)
    print(f"status={sol.StatusName(st)} zeit={time.time()-t0:.1f}s")
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        C = [n for n in range(len(Q.pts)) if sol.Value(x[n])]
        z = Q.zaehle(C)
        print(f"|C|={len(C)} m={z['m']} unbedeckt={z['unbedeckt']} N2={z['N2']} "
              f"N2/m={z['ratio']:.4f} Nk={z['Nk']}  rq-r^2/4={r*q-r*r/4}")
        print("S", *C)


if __name__ == "__main__":
    main()
