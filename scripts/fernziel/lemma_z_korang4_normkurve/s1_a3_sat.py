"""S1 (CP-SAT): A3-Schichten der Normkurve in einer affinen Hyperebene ohne volle sichere 2-Flaeche.

Aufruf: python3 s1_a3_sat.py p delta0 zeitlimit worker
Fuer jede Bahn freier Ebenen u (<= 1 Spalte, unter t -> at + b): W0 in Pi = {u = 0}, |W0| = p^2 + delta0,
jede Gerade von Pi mit Richtung in D = (u = 0) cap S traegt >= 1 Punkt; verboten: jede affine 2-Flaeche
in Pi, deren Fernlinie eine sichere Gerade ist, liegt ganz in W0. Satz B sagt UNSAT voraus
(p >= 11, delta0 im Bereich von F2; bei r = 0 schon ohne Verbot). delta0 = 0 ist die exakte Schicht.
Ausgabe: Status je Bahn (OPTIMAL/FEASIBLE = Zeuge gefunden, INFEASIBLE = laut CP-SAT unmoeglich).
"""
import sys
import itertools
from ortools.sat.python import cp_model
import nklib as k


def main():
    p, d0 = int(sys.argv[1]), int(sys.argv[2])
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
    nw = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    S = k.secant_set(p)
    safe = []
    for a, b in k.all_lines_rref(p):
        if not (k.line_points(a, b, p) & S):
            safe.append((a, b))
    V4 = list(itertools.product(range(p), repeat=4))
    for u, ol in k.free_plane_orbits(p):
        H = [v for v in V4 if k.dot(u, v, p) == 0]
        idx = {v: i for i, v in enumerate(H)}
        D = [z for z in k.pg_points(p) if k.dot(u, z, p) == 0 and z in S]
        mlines = [(a, b) for a, b in safe if k.dot(u, a, p) == 0 and k.dot(u, b, p) == 0]
        m = cp_model.CpModel()
        x = [m.NewBoolVar("") for _ in H]
        m.Add(sum(x) == p * p + d0)
        for d in D:
            seen = set()
            for v in H:
                if v in seen:
                    continue
                L = [tuple((v[i] + s * d[i]) % p for i in range(4)) for s in range(p)]
                seen.update(L)
                m.AddBoolOr([x[idx[w]] for w in L])
        for a, b in mlines:
            seen = set()
            for v in H:
                if v in seen:
                    continue
                F = [tuple((v[i] + s * a[i] + t * b[i]) % p for i in range(4)) for s in range(p) for t in range(p)]
                seen.update(F)
                m.Add(sum(x[idx[w]] for w in F) <= p * p - 1)
        m.Add(x[idx[(0, 0, 0, 0)]] == 1)  # Translation in Pi (Pi ist linear): o.E. 0 in W0
        sv = cp_model.CpSolver()
        sv.parameters.max_time_in_seconds = tl
        sv.parameters.num_search_workers = nw
        sv.parameters.random_seed = 7
        st = sv.Solve(m)
        print("p=%d delta0=%d u=%s r=%d |D|=%d: %s" % (p, d0, u, len(mlines), len(D), sv.StatusName(st)), flush=True)


if __name__ == "__main__":
    main()
