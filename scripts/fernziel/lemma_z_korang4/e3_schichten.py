"""E3: W-Schichten im Korang 4 mit Ueberschuss delta (Zufallsziel, fester Seed).
Ausgabe: tau_W, M_W, nah (tau == delta)?, kleinstes r = |W \\ Pi| ueber alle affinen Hyperebenen,
Paarbudget (Sum_L P_L, B_delta |Sec|), Momentenpruefung (M4): sigma_j(u(W)) = 0 fuer delta < j <= t
fuer ALLE Formen u (t = groesstes t <= p-2 mit n(t) > t).
Aufruf: python3 e3_schichten.py p familie delta seed [zeitlimit] [worker] [weit]
weit = 1: zusaetzlich max |W cap Pi| <= p^2 - 2*delta - 1 fuer jede Hyperebene (ferne Schichten erzwingen)."""
import random
import sys
from ortools.sat.python import cp_model
import k4lib as k


def sigma_check(W, p, delta, t):
    """Prueft sigma_j(u(W)) == 0 fuer delta < j <= t und alle u in F_p^4."""
    bad = 0
    for u in k.all_vectors(p):
        vals = [k.dot(u, w, p) for w in W]
        e = [1] + [0] * t
        for a in vals:
            for j in range(t, 0, -1):
                e[j] = (e[j] - a * e[j - 1]) % p   # Koeff. von prod (T - a): (-1)^j sigma_j
        if any(e[j] for j in range(delta + 1, t + 1)):
            bad += 1
    return bad


def main():
    p, fam, delta, seed = int(sys.argv[1]), sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    tl = float(sys.argv[5]) if len(sys.argv) > 5 else 120.0
    nw = int(sys.argv[6]) if len(sys.argv) > 6 else 1
    weit = len(sys.argv) > 7 and sys.argv[7] == "1"
    geo = k.Geo(k.FAMILIEN[fam](p), p)
    V = k.all_vectors(p)
    idx = {v: i for i, v in enumerate(V)}
    mdl = cp_model.CpModel()
    x = [mdl.NewBoolVar("x%d" % i) for i in range(len(V))]
    for si in range(len(geo.sec)):
        cls = {}
        for v in V:
            cls.setdefault(geo.coset(si, v), []).append(x[idx[v]])
        for lits in cls.values():
            mdl.AddBoolOr(lits)
    for kk in geo.K:
        piv = next(i for i, c in enumerate(kk) if c)
        cls = {}
        for v in V:
            cls.setdefault(k.sub(v, k.scal(v[piv], kk, p), p), []).append(x[idx[v]])
        for lits in cls.values():
            mdl.AddAtMostOne(lits)
    mdl.Add(sum(x) == p * p + delta)
    if weit:
        for u in k.pg_points(p):
            for c in range(p):
                mdl.Add(sum(x[idx[v]] for v in V if k.dot(u, v, p) == c) <= p * p - 2 * delta - 1)
    rng = random.Random(seed)
    mdl.Maximize(sum(rng.randint(0, 20) * xi for xi in x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = nw
    s.parameters.random_seed = seed
    st = s.Solve(mdl)
    print("p=%d %-11s delta=%d seed=%d weit=%s: Status %s"
          % (p, fam, delta, seed, weit, s.StatusName(st)))
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return
    W = [v for v in V if s.Value(x[idx[v]])]
    auswerten(geo, W, delta)
    k.write_W(k.zpath("schicht_p%d_%s_d%d_s%d%s.txt" % (p, fam, delta, seed, "_weit" if weit else "")), W)


def auswerten(geo, W, delta):
    p = geo.p
    B, G, d = k.check_layer(geo, W)
    assert B and G and d == delta
    E = k.conflict_edges(geo, W)
    M, okM = k.matching_exact(len(W), E)
    t, okT = k.tau_exact(len(W), E)
    mh = k.max_hyperplane(W, p)
    r = len(W) - mh[0]
    PL = k.occupancy_stats(geo, W)
    Bd = delta * (delta + 1) // 2
    tm = max([tt for tt in range(0, p - 1) if geo.n_of_t(tt) > tt] or [0])
    bad = sigma_check(W, p, delta, tm) if tm > delta else None
    print("  tau_W=%d M_W=%d (exakt %s) nah=%s | min_Pi |W\\Pi| = r = %d (Satz E4 verbietet %d < r <= %d)"
          " | Konfliktkanten=%d, Sum P_L=%d in [delta|Sec|, B_d|Sec|]=[%d, %d] | (M4) bis t=%d: verletzende u: %s"
          % (t, M, okM and okT, t == delta, r, delta, tm - delta, len(E), sum(PL),
             delta * len(geo.sec), Bd * len(geo.sec), tm, bad))


if __name__ == "__main__":
    if sys.argv[1] == "pruefe":
        p, fam, delta, path = int(sys.argv[2]), sys.argv[3], int(sys.argv[4]), sys.argv[5]
        print("Zeuge", path)
        auswerten(k.Geo(k.FAMILIEN[fam](p), p), k.read_W(path), delta)
    else:
        main()
