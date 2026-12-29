"""Finite checks for the one-symbol extension. Python 3, no dependencies."""
from collections import Counter
from itertools import combinations, permutations, product
from math import isqrt


def size(p):
    n = p - 1
    a, r = divmod(p**p - 1 - p*n, n*n)
    assert not r
    return a + 2


def small():
    # F4 with polynomial X^2+X+1, 4 = star, last coordinate = pivot.
    mul = ((0, 0, 0, 0), (0, 1, 2, 3), (0, 2, 3, 1), (0, 3, 1, 2))
    symbols = range(5)

    def valid(row):
        a = b = 0
        for i, t in enumerate(row[:4]):
            if t == 4:
                b ^= 1
            else:
                a ^= t
                b ^= mul[i][t]
        if row[4] == 4:
            a ^= 1
        else:
            b ^= row[4]
        return a == b == 0

    rows = {x for x in product(symbols, repeat=5) if valid(x)}
    assert len(rows) == size(5)
    hist = Counter()
    for i, j in combinations(symbols, 2):
        proj = Counter(tuple(x[k] for k in symbols if k not in (i, j)) for x in rows)
        assert len(proj) == 125 and max(proj.values()) <= 3
        hist.update(proj.values())
    for i in symbols:
        assert len({x[:i]+x[i+1:] for x in rows}) == len(rows)

    def mate(x):
        y = list(x)
        for i in range(4):
            if y[i] in (0, 4):
                y[i] = 4-y[i]
                y[4] ^= 1
                return tuple(y)

    edges = 0
    for x in rows:
        if x[4] == 4:
            continue
        y = mate(x)
        if y is not None:
            assert y in rows and mate(y) == x
            assert sum(a != b for a, b in zip(x, y)) == 2
            edges += x < y
    print("p=5 rows", len(rows), "faces", sorted(hist.items()), "matching", edges)

    # Old-only output selection, fixed outputs 3 and pivot, inputs 0,1,2.
    f = {x[:3]: x[3] for x in rows if 4 not in x[3:]}
    assert len(f) == 125
    counts = []
    for label in permutations(symbols):
        errors = 0
        for a, b, u, v, z in product(symbols, repeat=5):
            delta = (label[f[a,b,z]] - label[f[u,b,z]]
                     - label[f[a,v,z]] + label[f[u,v,z]])
            errors += delta % 5 != 0
        counts.append(errors)
    print("p=5 channel 3, rectangle failures /3125, names", sorted(Counter(counts).items()))


def medium():
    # F16 modulo X^4+X+1. Encode (a,b) as 16*a+b.
    def multiply(a, b):
        value = 0
        while b:
            if b & 1:
                value ^= a
            b >>= 1
            a <<= 1
            if a & 16:
                a ^= 19
        return value

    field = range(16)
    cols = [[16*x + multiply(i, x) for x in field]+[1] for i in field]
    cols.append(list(field)+[16])
    hist = Counter()
    for a, b in combinations(cols, 2):
        pairs = Counter(x ^ y for x in a for y in b)
        assert len(pairs) == 256 and len(set(a)) == len(set(b)) == 17
        hist.update(pairs.values())

    def count(columns):
        dp = [1] + [0]*255
        for col in columns:
            dp = [sum(dp[s ^ x] for x in col) for s in range(256)]
        return dp[0]

    total = count(cols)
    pivot_old = count(cols[:-1]+[cols[-1][:-1]])
    unmatched = count([col[1:-1] for col in cols[:-1]]+[cols[-1][:-1]])
    assert total == size(17)
    assert pivot_old <= total and pivot_old >= 17**15-3*17**14
    assert unmatched <= 15**15 and (pivot_old-unmatched) % 2 == 0
    print("p=17 syndrome counts", sorted(hist.items()), "rows", total,
          "matching", (pivot_old-unmatched)//2)


def bounds(p):
    assert all(p % d for d in range(2, isqrt(p)+1))
    n = p-1
    assert n & (n-1) == 0
    Q = p**(p-2)
    c = size(p)-Q
    twice = Q-3*(Q//p)-(p-2)**(p-2)
    # Omit one row for the double star. Opposite differences on at least n/2-4 disjoint pairs.
    h = n//2-4
    num = (n-1)*(n-2)*2*h*(p-h)
    assert 2*Q < p*c < 3*Q
    assert 100*twice > 2*15*p*c
    print(p, 10**6*p*c//Q, 10**6*twice//(2*p*c), 10**6*num//p**4)


small()
medium()
print("p  pc/Q  M/(pc) lower  rectangle lower  (floor in millionths)")
for p in (17, 257, 65537):
    bounds(p)
