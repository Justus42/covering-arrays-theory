"""E2: exakte Schichten W0 (|W0| = p^2, jede Sekanten-Nebenklasse genau einmal) im Korang 4.
Frage: liegt jede exakte Schicht in einer affinen Hyperebene (bzw. ist sie eine 2-Flaeche)?
CP-SAT, 1 Worker, fester Seed. Aufruf: python3 e2_exakt.py p familie modus [zeitlimit] [worker]
modus: frei | keine_hyperebene | min_hyperebene"""
import sys
from ortools.sat.python import cp_model
import k4lib as k


def main():
    p, fam, modus = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    tl = float(sys.argv[4]) if len(sys.argv) > 4 else 300.0
    nw = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    geo = k.Geo(k.FAMILIEN[fam](p), p)
    V = k.all_vectors(p)
    idx = {v: i for i, v in enumerate(V)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("x%d" % i) for i in range(len(V))]
    m.Add(x[idx[(0, 0, 0, 0)]] == 1)
    for si in range(len(geo.sec)):
        cls = {}
        for v in V:
            cls.setdefault(geo.coset(si, v), []).append(x[idx[v]])
        for lits in cls.values():
            m.AddExactlyOne(lits)
    H = []
    for u in k.pg_points(p):
        for c in range(p):
            H.append([x[idx[v]] for v in V if k.dot(u, v, p) == c])
    if modus == "keine_hyperebene":
        for lits in H:
            m.Add(sum(lits) <= p * p - 1)
    elif modus == "min_hyperebene":
        z = m.NewIntVar(0, p * p, "z")
        for lits in H:
            m.Add(sum(lits) <= z)
        m.Minimize(z)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = nw
    s.parameters.random_seed = 7
    st = s.Solve(m)
    print("p=%d %s %s: Status %s" % (p, fam, modus, s.StatusName(st)))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [v for v in V if s.Value(x[idx[v]])]
        B, G, d = k.check_layer(geo, W)
        E = k.conflict_edges(geo, W)
        mh = k.max_hyperplane(W, p)
        print("  |W|=%d (B)=%s (G)=%s Konflikte=%d affiner Rang=%d max|W cap Pi|=%d"
              % (len(W), B, G, len(E), k.affine_rank(W, p), mh[0]))
        if modus == "min_hyperebene":
            print("  Optimum bewiesen:", st == cp_model.OPTIMAL)
        out = k.zpath("exakt_p%d_%s_%s.txt" % (p, fam, modus))
        k.write_W(out, W)
        print("  geschrieben:", out)


if __name__ == "__main__":
    main()
