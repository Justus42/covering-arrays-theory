"""Finite consistency checks for the repair proof, standard library only."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, product
from math import prod


def replace(x, i, v):
    return x[:i] + (v,) + x[i+1:]


def mean(values):
    seq = list(values)
    return sum(seq, F(0)) / len(seq)


def noise():
    # Compute the transition matrix directly, not by Fourier multipliers.
    p, n = 3, 3
    points = list(product(range(p), repeat=n))
    cases = 0
    for f in (lambda x: int(sum(x) >= 4),
              lambda x: F((x[0]*x[1] + x[2]) % 3, 2)):
        for t in (F(1, 5), F(1, 2), F(4, 5)):
            smoothed = {x: sum(f(y) * prod(t*(a == b) + (1-t)/p
                                          for a, b in zip(x, y))
                               for y in points) for x in points}
            def gradient(x, i):
                return smoothed[x] - mean(smoothed[replace(x, i, v)]
                                          for v in range(p))
            grad = {(x, i): gradient(x, i) for x in points for i in range(n)}
            for x in points:
                keep = sum(grad[x, i]**2 for i in range(n))
                redraw = sum(mean(grad[replace(x, i, v), i]**2 for v in range(p))
                             for i in range(n))
                assert (1-t)*keep/t + (1-t)*redraw/t**2 <= 1
                cases += 1
    print(f"noise p=3 n=3 combined_Bessel_checks={cases}")


def covered(rows, p, n):
    return all(len({tuple(x[i] for i in keep) for x in rows}) == p**(n-2)
               for keep in combinations(range(n), n-2))


def mixed():
    p = 5
    def syn(x):
        return sum(x) % p, sum(i*v for i, v in enumerate(x)) % p

    base = [x for x in product(range(p), repeat=p) if syn(x) == (0, 0)]
    rows = {x for x in base if (x[3]+x[4]) % p}
    # Each removed point gets a replacement per pair, alternating syndromes.
    labels = [(0, 0), (0, 1), (0, 2), (1, 3), (2, 0)]
    for x in set(base) - rows.copy():
        for r, (i, j) in enumerate(combinations(range(p), 2)):
            u, v = labels[1+(r+x[4]) % 4]
            # Brute force gives an independent check of the shift formula.
            y, = (y for a, b in product(range(p), repeat=2)
                  if syn(y := replace(replace(x, i, a), j, b)) == (u, v))
            rows.add(y)
    assert covered(rows, p, p)
    counts = Counter((syn(x), x[3:]) for x in rows)
    # Densities in units of 1/p, R={0,1,2}.
    def shift(a, g, i, j):
        u, v = g
        return (u + (v-a-i*u)*pow(i-j, -1, p)) % p

    tests = 0
    for x in product(range(p), repeat=2):
        for i in (3, 4):
            def move(z):
                return replace(x, i-3, (x[i-3]+z) % p)
            def average(g):
                return mean(counts[g, move(z)] for z in range(p))
            def shifted(a, g, j):
                return counts[g, move(shift(a, g, i, j))]
            def kernel(a, g):
                return mean(shifted(a, g, j) for j in range(3))
            D = sum(counts[g, x] for g in labels)-p
            assert D >= 0
            avg_D = sum(average(g) for g in labels)-p
            avg_h = sum(average(g) for g in labels[3:])
            R = sum(abs(kernel(a, g)-average(g)) for a in range(3)
                    for g in labels[:3] if g[1] != a)
            outside = sum(kernel(a, g) for a in range(3) for g in labels[3:])
            for a in range(3):
                assert all(sum(shifted(a, g, j) for g in labels) >= p
                           for j in range(3))
                dev = abs(counts[(0, a), x]-average((0, a)))
                assert dev <= D + 3*avg_D + avg_h + R + outside
                tests += 1
    print(f"mixed p=5 excess={len(rows)-len(base)} exceptions="
          f"{sum(syn(x) in labels[3:] for x in rows)} gradient_checks={tests}")


def glue():
    p = 5
    def rhs(x):
        return sum(i*v for i, v in enumerate(x)) % p

    words = [x for x in product(range(p), repeat=p-1) if sum(x) % p == 0]
    def parts(values):
        return {x+(w,) for w, v in enumerate(values) for x in words if rhs(x) == v}

    initial = [0, 0, 2, 2, 4]
    chosen = parts(initial)
    rows = chosen | {x+(0,) for x in words if rhs(x) in (1, 3)}
    assert covered(rows, p, p)
    missing = p-len(set(initial))
    assert missing*p**(p-3) == len(rows-chosen)
    repaired = parts(range(p))
    assert covered(repaired, p, p) and len(repaired) == p**(p-2)
    assert len(rows-repaired) == 2*len(rows-chosen)
    print(f"glue p=5 missing={missing} outside_before={len(rows-chosen)}"
          f" outside_after={len(rows-repaired)}")


noise()
mixed()
glue()
