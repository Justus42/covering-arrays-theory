"""X1 (CP-SAT): Projektion von einer Spalte allein erzwingt keine Ebene.

Aufruf: python3 s3_projektion_sat.py p zeitlimit worker
Y in F_p^3, |Y| = p^2, jede Gerade in Richtung (1,b,b^2), b != 0 (Bild der Spalten k_b unter Projektion
von k_0), traegt genau einen Punkt; verboten: Y liegt in einer affinen Ebene. Ein Zeuge (FEASIBLE/OPTIMAL)
zeigt, dass die Projektion Y_a = W/<k_a> allein keine Ebene erzwingt. Ausgabe: Status und die groesste
Belegung einer affinen Ebene durch den Zeugen.
"""
import sys
import itertools
from ortools.sat.python import cp_model
import nklib as k


def main():
    p = int(sys.argv[1])
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
    nw = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    V = list(itertools.product(range(p), repeat=3))
    idx = {v: i for i, v in enumerate(V)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("") for _ in V]
    m.Add(x[idx[(0, 0, 0)]] == 1)
    for b in range(1, p):
        d = (1, b, b * b % p)
        seen = set()
        for v in V:
            if v in seen:
                continue
            L = [tuple((v[i] + s * d[i]) % p for i in range(3)) for s in range(p)]
            seen.update(L)
            m.AddExactlyOne([x[idx[w]] for w in L])
    forms = k.pg_points(p, 3)
    for u in forms:
        lv = [[] for _ in range(p)]
        for v in V:
            lv[k.dot(u, v, p)].append(x[idx[v]])
        for L in lv:
            m.Add(sum(L) <= p * p - 1)
    sv = cp_model.CpSolver()
    sv.parameters.max_time_in_seconds = tl
    sv.parameters.num_search_workers = nw
    sv.parameters.random_seed = 7
    st = sv.Solve(m)
    print("p=%d: %s" % (p, sv.StatusName(st)))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        Y = [v for v in V if sv.Value(x[idx[v]])]
        mx = max(max(sum(1 for w in Y if k.dot(u, w, p) == c) for c in range(p)) for u in forms)
        print("  |Y|=%d, max |Y cap Ebene| = %d" % (len(Y), mx))


if __name__ == "__main__":
    main()
