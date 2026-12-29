"""E7: reine 1-Phantome der Normkurve, die in einer LINEAREN Hyperebene H liegen.
Nach Korollar 8E (Satz E4) ist das der einzige Fall, in dem ein reines Phantom weniger als t Punkte
ausserhalb einer affinen Hyperebene hat. Durchlaeuft alle H mit |K cap P(H)| <= 1 bis auf die
Symmetrie t -> a t + b der Normkurve. Aufruf: python3 e7_phantom_hyperebene.py p [zeitlimit je H]"""
import sys
from math import comb
from ortools.sat.python import cp_model
import k4lib as k


def gruppe(p):
    mats = []
    for a in range(1, p):
        for b in range(p):
            A = [[comb(j, i) * pow(a, i, p) * pow(b, j - i, p) % p if i <= j else 0
                  for i in range(4)] for j in range(4)]
            mats.append(A)
    return mats


def matvec(A, v, p):
    return tuple(sum(A[j][i] * v[i] for i in range(4)) % p for j in range(4))


def main():
    p = int(sys.argv[1])
    tl = float(sys.argv[2]) if len(sys.argv) > 2 else 60.0
    geo = k.Geo(k.K_normkurve(p), p)
    G = gruppe(p)
    for A in G:   # Kontrolle: A bildet K auf K ab
        assert set(k.normalize(matvec(A, kk, p), p) for kk in geo.K) == geo.Kset
    V = k.all_vectors(p)
    # Bahnen der Hyperebenen: H -> A(H); Normale u -> u A^{-1}; benutze Bild der Punktmenge
    reps, seen = [], set()
    for u in k.pg_points(p):
        if u in seen:
            continue
        orbit = set()
        Hpts = [v for v in k.pg_points(p) if k.dot(u, v, p) == 0]
        for A in G:
            img = set(k.normalize(matvec(A, v, p), p) for v in Hpts)
            un = k.normalize(k.nullspace(list(img), p)[0], p)
            orbit.add(un)
        seen |= orbit
        nK = sum(1 for kk in geo.K if k.dot(u, kk, p) == 0)
        reps.append((u, len(orbit), nK))
    print("p=%d: %d Hyperebenen-Bahnen, davon mit |K cap P(H)| <= 1: %d"
          % (p, len(reps), sum(1 for r in reps if r[2] <= 1)))
    gesamt = {}
    for u, osz, nK in reps:
        if nK >= 2:
            continue
        H = [v for v in V if k.dot(u, v, p) == 0]
        idx = {v: i for i, v in enumerate(H)}
        m = cp_model.CpModel()
        x = [m.NewBoolVar("x%d" % i) for i in range(len(H))]
        m.Add(x[idx[(0, 0, 0, 0)]] == 0)
        for si in range(len(geo.sec)):
            cls = {}
            for v in H:
                cls.setdefault(geo.coset(si, v), []).append(x[idx[v]])
            assert len(cls) == p * p
            for key, lits in cls.items():
                m.Add(sum(lits) == (2 if key == (0, 0) else 1))
        for kk in geo.K:
            piv = next(i for i, c in enumerate(kk) if c)
            cls = {}
            for v in H:
                cls.setdefault(k.sub(v, k.scal(v[piv], kk, p), p), []).append(x[idx[v]])
            for lits in cls.values():
                if len(lits) > 1:
                    m.AddAtMostOne(lits)
        s = cp_model.CpSolver()
        s.parameters.max_time_in_seconds = tl
        s.parameters.num_search_workers = 4
        s.parameters.random_seed = 5
        st = s.StatusName(s.Solve(m))
        gesamt[st] = gesamt.get(st, 0) + 1
        print("  H: u=%s Bahnlaenge=%d |K cap P(H)|=%d: %s" % (u, osz, nK, st))
    print("p=%d Zusammenfassung: %s" % (p, gesamt))


if __name__ == "__main__":
    main()
