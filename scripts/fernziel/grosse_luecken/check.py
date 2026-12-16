"""Finite charts for the large-gap model, no CA search."""
from itertools import product, combinations
from collections import Counter
from math import comb


def test(p):
    # F_p[i], i^2=-1. Store a+bi as a+p*b.
    h, q = p**2, p**3
    d = q+2-p
    assert p % 4 == 3 and all(p % j for j in range(2, p))
    slopes = [1+i % (h-1) for i in range(d)]

    def mul(a, b):
        x, y = a % p, a // p
        u, v = b % p, b // p
        return (x*u-y*v) % p + p*((x*v+y*u) % p)

    def add(a, b):
        return (a+b) % p + p*((a//p+b//p) % p)

    for a in set(slopes):
        assert sorted(mul(a, x) for x in range(h)) == list(range(h))
        assert sum(mul(a, x) < p for x in range(h)) == p
    if p == 3:
        pairs = combinations(sorted(set(slopes)), 2)
    else:
        pairs = [(1, p), (h-1, h-2)]
    for a, b in pairs:
        # All other coordinates zero. k takes the encoded syndrome.
        hub = [(x, y, add(x, y)+h*z) for x, y in product(range(h), repeat=2)
               if (z := add(mul(a, x), mul(b, y))) < p]
        assert sorted(k for x, y, k in hub) == list(range(q))
        for axis in (0, 1):
            assert sorted(Counter(t[axis] for t in hub).values()) == [p]*h
        for color in (0, q-1):
            cube = hub + [(x, x, color) for x in range(h, q)]
            for i, j in combinations(range(3), 2):
                assert len({(t[i], t[j]) for t in cube}) == len(cube)
            for i in range(3):
                counts = Counter(t[i] for t in cube)
                assert len(counts) == q
                assert sorted(counts.values()) == (
                    [1]*(q-1)+[q-h+1] if i == 2 else [1]*(q-h)+[p]*h)
    same = sum(comb(n, 2) for n in Counter(slopes).values())
    edges = comb(d, 2)-same
    for i in (0, 1, d-1):
        assert len({(i+j) % q for j in range(d) if i != j}) == d-1
    # Totals per q^(p-1) h^(d-2) in one chart.
    cross = d*p*h*(p-1)
    kk = comb(p, 2)*(q-1)
    equal = same*(h-1)*q//h
    assert same*q % h == 0
    assert (q//p)*(cross+kk+equal) <= 10*q*edges
    print(p, q, h, d, edges, cross, kk, equal,
          f'{(cross+kk+equal)/(p*edges):.6f}')


for prime in (3, 7, 11, 19):
    test(prime)
