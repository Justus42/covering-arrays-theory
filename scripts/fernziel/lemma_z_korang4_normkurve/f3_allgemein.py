"""F3: Uebertragbarkeit auf allgemeine Spaltenmengen: sichere Geraden je Ebene mit <= 1 Spalte.

Aufruf: python3 f3_allgemein.py p
Fuer einige Spaltenmengen K (|K| = p, spannend) in PG(3,p): S_K = Sekantenpunkte und K; fuer jede Ebene pi
mit |K cap pi| <= 1: D = pi cap S_K, r = Zahl der Geraden in pi, die D meiden (sichere Geraden in pi).
Satz B braucht r <= 2 (Fall r >= 3 mit gemeinsamem Punkt: ebene Richtungsfrage, Huerde 2) und |D| gross.
Ausgabe: lambda(K) (max. kollinear), Verteilung von r, kleinstes |D|, ob r >= 3 nicht konkurrent vorkommt.
"""
import sys
import random
import itertools
import nklib as k


def fam(p):
    F = {}
    F["normkurve"] = [k.kpoint(t, p) for t in range(p)]
    F["kegel_plus"] = [k.normalize((1, t, t * t, 0), p) for t in range(p - 1)] + [(0, 0, 0, 1)]
    F["moment_t4"] = [k.normalize((1, t, t ** 3 % p, t ** 4 % p), p) for t in range(p)]
    pts = k.pg_points(p)
    for seed in (1, 2):
        rng = random.Random(seed)
        while True:
            K = rng.sample(pts, p)
            if k.annihilator(K, p) == []:
                break
        F["zufall%d" % seed] = K
    return F


def secpoints(K, p):
    S = set(K)
    for a, b in itertools.combinations(K, 2):
        S |= k.line_points(a, b, p)
    return S


def lam(K, p):
    best = 2
    for a, b in itertools.combinations(K, 2):
        L = k.line_points(a, b, p)
        best = max(best, sum(1 for z in K if z in L))
    return best


def main():
    p = int(sys.argv[1])
    pts = k.pg_points(p)
    lines = k.all_lines_rref(p)
    for name, K in fam(p).items():
        S = secpoints(K, p)
        Kset = set(K)
        cnt = {}
        members = {}
        for a, b in lines:
            if k.line_points(a, b, p) & S:
                continue
            U = k.annihilator([a, b], p)
            for u in k.pencil_key(U[0], U[1], p):
                cnt[u] = cnt.get(u, 0) + 1
                members.setdefault(u, []).append(k.line_points(a, b, p))
        dist = {}
        dmin = None
        nonconc = 0
        for u in pts:
            P = [z for z in pts if k.dot(u, z, p) == 0]
            if sum(1 for z in P if z in Kset) > 1:
                continue
            nD = sum(1 for z in P if z in S)
            dmin = nD if dmin is None else min(dmin, nD)
            r = cnt.get(u, 0)
            dist[r] = dist.get(r, 0) + 1
            if r >= 3 and not frozenset.intersection(*members[u]):
                nonconc += 1
        print("p=%d %s: lambda=%d, Ebenen mit <=1 Spalte nach r: %s, min |D|=%d, r>=3 nicht konkurrent: %d"
              % (p, name, lam(K, p), sorted(dist.items()), dmin, nonconc))


if __name__ == "__main__":
    main()
