"""Exact checks for the line weights, cube bound and puncturing argument."""

from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb, lcm
from random import Random


def projection(x, free):
    return tuple(a for i, a in enumerate(x) if i not in free)


def groups(rows, free):
    result = defaultdict(list)
    for x in rows:
        result[projection(x, free)].append(x)
    return result


def price(q, t):
    return (F(q, 2) + F(8 * (q - 1), t)) * comb(t + 2, 2)


def diagonal(q, t):
    return (q - 1) * (t + 1 - q) / (price(q, t) + t + 1)


def odd(q):
    n = q + 2
    ball = 1 + n * (q - 1)
    return (q**3 - ball) / (ball + n * q * (2 * price(q, q - 1) + q))


def split_bound(cube, triple, k):
    """Four times each intermediate bound, computed from rows alone."""
    counts = {i: Counter(x[i] for x in cube) for i in triple}
    credit = boxes = upper = 0
    for i in triple:
        a, b = [j for j in triple if j != i]
        for face in groups(cube, (a, b)).values():
            m = len(face)
            if m == 1:
                continue
            types = Counter((counts[a][x[a]] == 1, counts[b][x[b]] == 1) for x in face)
            g, r, s, z = (types[key] for key in product((True, False), repeat=2))
            u = 4 * g + r + s
            box = (g + r) * (g + s)
            assert m * u - 4 * box == (r - s)**2 + g * (r + s) + z * u
            credit += u
            boxes += 4 * (box - g)
            upper += (m - 1) * u + r + s
    assert credit <= 6 * (len(cube) - k - int(k > 0))
    assert boxes <= upper <= 6 * (len(cube) - k) * k
    return boxes


def check(q, n, rows, expected=None):
    """Count outside cells first, then bound their retained weights cube by cube."""
    axes = range(n)
    pairs = list(combinations(axes, 2))
    t = n - 2
    base = q**t
    d = len(rows) - base
    lines = [{projection(x, (i,)) for x in rows} for i in axes]
    sizes = {ij: Counter(projection(x, ij) for x in rows) for ij in pairs}
    assert all(len(table) == base for table in sizes.values())
    scale = lcm(*range(1, n + 1))
    value = lost = zeros = deviation = 0
    kept = Counter()
    for x in product(range(q), repeat=n):
        if x in rows:
            continue
        occ = [i for i in axes if projection(x, (i,)) in lines[i]]
        zeros += not occ
        deviation += abs(len(occ) - 1)
        for i, j in combinations(occ, 2):
            weight = 2 * scale // len(occ)
            value += weight
            for k in axes:
                if k in (i, j):
                    continue
                triple = tuple(sorted((i, j, k)))
                if all(sizes[tuple(sorted((r, k)))][projection(x, (r, k))] == 1
                       for r in (i, j)):
                    kept[triple, projection(x, triple)] += weight
                else:
                    lost += weight
    assert t * value == lost + sum(kept.values())
    assert lost <= 8 * (q - 1) * len(pairs) * d * scale
    for triple in combinations(axes, 3):
        for key, cube in groups(rows, triple).items():
            k = len(cube) - q
            actual = kept[triple, key]
            assert 0 <= 4 * actual <= scale * split_bound(cube, triple, k)
    if expected is not None:
        assert sum(kept.values()) == expected * scale
    v = F(value, scale)
    assert v == q * sum(map(len, lines)) - n * len(rows) - (q**n - len(rows)) + zeros
    assert v <= price(q, t) * d
    assert d >= base * diagonal(q, t)
    assert deviation == 2 * v - (q * sum(map(len, lines)) - n * len(rows)) + q**n - len(rows)
    return deviation, v


def sample(q, n, free, rng):
    # Complete each missing tuple by one random row in its fibre.
    rows = set()
    for fixed in combinations(range(n), n - free):
        have = {tuple(x[i] for i in fixed) for x in rows}
        for values in product(range(q), repeat=len(fixed)):
            if values not in have:
                word = dict(zip(fixed, values))
                rows.add(tuple(word[i] if i in word else rng.randrange(q) for i in range(n)))
    return rows


def parity(q, rows):
    n = q + 2
    base = q**(q - 1)
    d = len(rows) - base
    projections = [{projection(x, (i,)) for x in rows} for i in range(n)]
    total = sum(q * check(q, n - 1, p)[0] for p in projections)
    near = set()
    for x in rows:
        for i in range(n):
            for a in range(q):
                near.add(x[:i] + (a,) + x[i + 1:])
    far = q**n - len(near)
    assert q**n - (1 + n * (q - 1)) * len(rows) <= far <= total
    assert total <= n * q * (2 * price(q, q - 1) + q) * d
    assert d >= base * odd(q)
    print("Puncturing q, N, far, sum of deviations:", q, len(rows), far, total)


def main():
    words = list(product(range(2), repeat=4))
    masks = []
    for pair in combinations(range(4), 2):
        for plane in groups(words, pair).values():
            masks.append(sum(1 << words.index(x) for x in plane))
    count = 0
    for mask in range(1 << len(words)):
        if all(mask & m for m in masks):
            check(2, 4, {x for i, x in enumerate(words) if mask >> i & 1})
            count += 1
    print("Binary four-cubes checked:", count)
    rng = Random(314)
    for q, n, runs in [(3, 5, 20), (4, 6, 3), (5, 5, 3)]:
        for _ in range(runs):
            check(q, n, sample(q, n, 2, rng))
        print("Additional q, n, runs:", q, n, runs)
    for q in (3, 5, 7, 9, 15, 31):
        s = (q - 1) // 2
        cube = {(0, 0, 0)}
        for i in range(1, s + 1):
            cube.update([(0, i, i), (i, 0, i + s), (i + s, i + s, 0)])
        assert check(q, 3, cube, 3 * s * (s - 1))[1] == 3 * s * (s + 1)
        cross = {x for x in product(range(q), repeat=3) if x.count(0) >= 2}
        check(q, 3, cross, 3 * (q - 1)**2)
        check(q, 3, cross - {(0, 0, 0)}, 3 * (q - 1)**2)
        print("Two types q, retained:", q, 3 * s * (s - 1), 3 * (q - 1)**2)
    for q in (3, 5):
        parity(q, sample(q, q + 2, 3, rng))
    print("q, normalized bounds for q-1 (odd), q, q+1 and 2q-2")
    for q in (5, 7, 11, 51, 101, 1001, 10001, 100001):
        vals = [odd(q), diagonal(q, q), diagonal(q, q + 1), diagonal(q, 2*q - 2) / q]
        print(q, *(f"{float(q*q*v):.6f}" for v in vals))
    assert diagonal(1001, 1001) * 1001**2 > F(39, 10)


if __name__ == "__main__":
    main()
