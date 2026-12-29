"""E6: A3-Modell (Ergebnis der Hyperebenen-Abschaelung, Satz E4): W in AG(3,p), |W| = p^2 + delta,
trifft jede Gerade mit Richtung in D = Fernpunkte der Sekanten (Fernebene x0 = 0).
modus phantom: reines 1-Phantom (p0 = 0 nicht in W, Geraden durch 0 doppelt).
modus exakt_nichteben: exakte Schicht (jede D-Gerade genau einmal), in keiner affinen Ebene.
modus schicht: beliebige Schicht mit Ueberschuss delta (Zufallsziel, Seed), danach tau, M, Scheiben.
Aufruf: python3 e6_a3.py p familie modus [delta] [seed] [zeitlimit] [worker]"""
import itertools
import random
import sys
from ortools.sat.python import cp_model
import k4lib as k


def richtungen(geo, p):
    assert all(kk[0] != 0 for kk in geo.K), "Spalte auf der Fernebene"
    D = set()
    for L in geo.sec:
        for P in L:
            if P[0] == 0:
                D.add(k.normalize(P[1:], p))
    return sorted(D)


def linien(D, p):
    """je Richtung: Liste der Geraden (Punktlisten) in AG(3,p)."""
    V = list(itertools.product(range(p), repeat=3))
    out = {}
    for d in D:
        piv = next(i for i, c in enumerate(d) if c)
        cls = {}
        for v in V:
            rep = k.sub(v, k.scal(v[piv], d, p), p)
            cls.setdefault(rep, []).append(v)
        out[d] = list(cls.values())
    return V, out


def konflikte(W, D, p):
    Ds = set(D)
    E = []
    for a, b in itertools.combinations(range(len(W)), 2):
        if k.normalize(k.sub(W[a], W[b], p), p) in Ds:
            E.append((a, b))
    return E


def main():
    p, fam, modus = int(sys.argv[1]), sys.argv[2], sys.argv[3]
    delta = int(sys.argv[4]) if len(sys.argv) > 4 else 1
    seed = int(sys.argv[5]) if len(sys.argv) > 5 else 1
    tl = float(sys.argv[6]) if len(sys.argv) > 6 else 120.0
    nw = int(sys.argv[7]) if len(sys.argv) > 7 else 1
    geo = k.Geo(k.FAMILIEN[fam](p), p)
    D = richtungen(geo, p)
    V, L = linien(D, p)
    idx = {v: i for i, v in enumerate(V)}
    m = cp_model.CpModel()
    x = [m.NewBoolVar("x%d" % i) for i in range(len(V))]
    zero = (0, 0, 0)
    if modus == "exakt_nichteben":
        m.Add(x[idx[zero]] == 1)
        for d in D:
            for line in L[d]:
                m.AddExactlyOne([x[idx[v]] for v in line])
        for u in k.pg_points(p, 3):
            for c in range(p):
                m.Add(sum(x[idx[v]] for v in V if k.dot(u, v, p) == c) <= p * p - 1)
    elif modus == "phantom":
        m.Add(x[idx[zero]] == 0)
        for d in D:
            for line in L[d]:
                m.Add(sum(x[idx[v]] for v in line) == (2 if zero in line else 1))
    else:
        for d in D:
            for line in L[d]:
                m.Add(sum(x[idx[v]] for v in line) >= 1)
        m.Add(sum(x) == p * p + delta)
        rng = random.Random(seed)
        m.Maximize(sum(rng.randint(0, 20) * xi for xi in x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = nw
    s.parameters.random_seed = seed
    st = s.Solve(m)
    print("A3 p=%d %-10s |D|=%d %s delta=%d seed=%d: Status %s"
          % (p, fam, len(D), modus, delta, seed, s.StatusName(st)))
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        W = [v for v in V if s.Value(x[idx[v]])]
        E = konflikte(W, D, p)
        M, _ = k.matching_exact(len(W), E)
        t, ok = k.tau_exact(len(W), E)
        print("  |W|=%d Konfliktkanten=%d M=%d tau=%d (exakt %s) tau==delta: %s"
              % (len(W), len(E), M, t, ok, t == len(W) - p * p))
        out = k.zpath("a3_p%d_%s_%s_d%d_s%d.txt" % (p, fam, modus, delta, seed))
        k.write_W(out, W)


if __name__ == "__main__":
    main()
