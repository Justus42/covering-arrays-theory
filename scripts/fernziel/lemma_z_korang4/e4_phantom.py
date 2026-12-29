"""E4: reine 1-Phantome im Korang 4 (delta = 1, Summenpunkt p0 = 0 nicht in W).
Modell: jede Sekanten-Nebenklasse genau ein Punkt, U_L selbst genau zwei; (G); 0 nicht in W.
Bei Fund: Pruefung, M_W, tau_W, Typ-(i)-Spalten, Schranke aus Satz 8' (min(floor(p/2), m_min)).
Aufruf: python3 e4_phantom.py p familie [zeitlimit] [worker]"""
import sys
from ortools.sat.python import cp_model
import k4lib as k


def main():
    p, fam = int(sys.argv[1]), sys.argv[2]
    tl = float(sys.argv[3]) if len(sys.argv) > 3 else 120.0
    nw = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    geo = k.Geo(k.FAMILIEN[fam](p), p)
    V = k.all_vectors(p)
    idx = {v: i for i, v in enumerate(V)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("x%d" % i) for i in range(len(V))]
    m.Add(x[idx[(0, 0, 0, 0)]] == 0)
    for si in range(len(geo.sec)):
        cls = {}
        for v in V:
            cls.setdefault(geo.coset(si, v), []).append(x[idx[v]])
        for key, lits in cls.items():
            m.Add(sum(lits) == (2 if key == (0, 0) else 1))
    for kk in geo.K:
        piv = next(i for i, c in enumerate(kk) if c)
        cls = {}
        for v in V:
            rep = k.sub(v, k.scal(v[piv], kk, p), p)
            cls.setdefault(rep, []).append(x[idx[v]])
        for lits in cls.values():
            m.AddAtMostOne(lits)
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = nw
    s.parameters.random_seed = 3
    st = s.Solve(m)
    print("p=%d %-11s |Sec|=%d m_min=%d lambda=%d: reines 1-Phantom? Status %s"
          % (p, fam, len(geo.sec), min(geo.m), geo.lam(), s.StatusName(st)))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [v for v in V if s.Value(x[idx[v]])]
        pruefe(geo, W, k.zpath("phantom_p%d_%s.txt" % (p, fam)))


def pruefe(geo, W, out=None):
    p = geo.p
    B, G, d = k.check_layer(geo, W)
    E = k.conflict_edges(geo, W)
    M, okM = k.matching_exact(len(W), E)
    t, okT = k.tau_exact(len(W), E)
    Wset = set(W)
    n1 = 0
    for kk in geo.K:
        if any(k.scal(c, kk, p) in Wset for c in range(1, p)):
            n1 += 1
    bound = min(p // 2, min(geo.m))
    mh = k.max_hyperplane(W, p)
    print("  |W|=%d (B)=%s (G)=%s delta=%d Konfliktkanten=%d M_W=%d tau_W=%d (exakt %s) "
          "Typ-(i)-Spalten=%d Schranke Satz 8'=%d erfuellt=%s max|W cap Pi|=%d"
          % (len(W), B, G, d, len(E), M, t, okM and okT, n1, bound, M >= bound, mh[0]))
    if out:
        k.write_W(out, W)
        print("  geschrieben:", out)


if __name__ == "__main__":
    if sys.argv[1] == "pruefe":
        p, fam, path = int(sys.argv[2]), sys.argv[3], sys.argv[4]
        print("Zeuge", path)
        pruefe(k.Geo(k.FAMILIEN[fam](p), p), k.read_W(path))
    else:
        main()
