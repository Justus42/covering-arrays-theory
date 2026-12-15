"""MF2. Exakte Tests am Aufbau der MF-Gegenlese und an Viergeradenmengen."""
import random
import os
from functools import lru_cache
from collections import Counter
from pathlib import Path
from fractions import Fraction
from itertools import product, combinations
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "mf_gegenlese"))
sys.dont_write_bytecode = True
import check_mf as base


def check(q, cols, Wset, label):
    n = len(cols)
    # Quotient nach ker Lambda. Die q^n/q^3 Urbilder jedes Bildpunkts
    # sind äquivalent. Eine Gerade hat q, eine Fläche q^2 Anker.
    images = list(product(range(q), repeat=3))
    directions = range(n)
    shift = {(x, i, a): tuple((u+a*v) % q for u, v in zip(x, cols[i]))
             for x in images for i in directions for a in range(q)}

    @lru_cache(None)
    def line(x, i):
        return min(shift[x, i, a] for a in range(q)), i

    @lru_cache(None)
    def face(x, i, j):
        i, j = sorted((i, j))
        return min(line(shift[x, j, b], i)[0] for b in range(q)), i, j

    points = {}
    for i, j in combinations(directions, 2):
        for x in images:
            G = face(x, i, j)
            if G in points:
                continue
            grid = {shift[shift[x, i, a], j, b] for a, b in product(range(q), repeat=2)}
            assert len(grid) == q*q
            points[G] = grid & Wset
            assert len(points[G]) in (1, 2, 3, 4, q)
            if len(points[G]) == q:
                for u in (i, j):
                    assert len({line(z, u) for z in points[G]}) == q
    M = max(sum(shift[x, i, a] in Wset for a in range(q))
            for x in images for i in directions)
    D = Counter()
    R = 0
    for (x, i, j), pts in points.items():
        if len(pts) == q:
            for z in pts:
                D[line(z, i)] += 1
                D[line(z, j)] += 1
        else:
            R += len(pts)-1
    assert all(2*len(pts) < q or len(pts) == q for pts in points.values())
    assert len({shift[shift[shift[(0, 0, 0), 0, a], 1, b], j, c]
                for a, b, c in images for j in directions}) == q**3
    for T in (1, 2, 3):
        low = high = count = 0
        charges = Counter()
        assigned = Counter()
        for (x, i, j), pts in points.items():
            if len(pts) != q:
                continue
            # Projiziere entlang c. Auch linear abhängige Tripel
            # behalten verschiedene Schichtindizes.
            lines = {line(z, u) for z in pts for u in (i, j)}
            slices = {c: [face(g[0], g[1], c) for g in lines]
                      for c in directions if c not in (i, j)}
            k = sum(all(len(points[G]) == q for G in faces)
                    for faces in slices.values())
            e = {g: D[g]-1-k for g in lines}
            assert min(e.values()) >= 0
            E = sum(e.values())
            for c, faces in slices.items():
                if any(len(points[G]) == q for G in faces):
                    continue
                count += 1
                hh = Counter()
                for a in range(1, q):
                    layer = points[face(shift[x, c, a], i, j)]
                    assert layer
                    for y in layer:
                        z = shift[y, c, q-a]
                        gi, gj = line(z, i), line(z, j)
                        choose = max if os.getenv("MF2_NEG") else min
                        g = choose((gi, gj), key=lambda h: e[h])
                        assigned[face(g[0], g[1], c), g, (x, i, j)] += 1
                        if e[g] < T:
                            low += 1
                            assert D[g] <= k+T
                        else:
                            high += 1
                            hh[g] += 1
                for g, hits in hh.items():
                    G = face(g[0], g[1], c)
                    r = max(Counter(line(z, c) for z in points[G]).values())
                    assert hits*e[g] <= r*(E-e[g]), (label, g, hits, e[g], E, r)
                    assert hits*D[g] <= M*E*(k+2)
                    charges[G] += Fraction(hits*e[g], r*E*D[g])
        budget = Counter()
        for (G, g, F), hits in assigned.items():
            assert hits <= len(points[G])-1
            budget[G] += Fraction(hits, D[g])
        for G, value in budget.items():
            assert value <= 2*len(points[G])*(len(points[G])-1)
        for G, value in charges.items():
            assert value <= 2*len(points[G])
        assert sum(charges.values()) <= 4*R
        print(label, M, T, count, low, high, sum(charges.values()))


if __name__ == "__main__":
    base.run = check
    base.main()
    print("label M T cubes low high normalized")
    rng = random.Random(42)
    q = 11
    W = {(a,b,0) for a in range(q) for b in range(q)
         if a == 0 or b == 0 or (a+b)%q == 1 or (a-b)%q == 3}
    for r in range(3):
        cols = rng.sample([(a,b,1) for a in range(q) for b in range(q)], q+2)
        check(q, cols, W, f"four-{r}")
        cols[-1] = (1, 2, 0)
        check(q, cols, W, f"repeat-{r}")
