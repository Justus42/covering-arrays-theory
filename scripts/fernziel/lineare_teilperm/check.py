"""Finite line counts. A point is a tuple, a flat has None at free indices."""
from collections import defaultdict, Counter
from random import Random
from itertools import combinations, product
from pathlib import Path


def flat(x, *free):
    return tuple(None if i in free else a for i, a in enumerate(x))


def check(q, n, S, h, cutoff, label):
    axes = range(n)
    lines = Counter()
    planes = defaultdict(list)
    for x in S:
        for i in axes:
            g = flat(x, i)
            lines[g] += 1
        for i, j in combinations(axes, 2):
            planes[flat(x, i, j)].append(x)
    if n == q + 2:
        assert len(planes) == n*(n-1)//2 * q**q
    def heavy(F):
        return F in planes and all(len({x[k] for x in planes[F]}) >= q-h
                   for k in axes if F[k] is None)

    degrees = Counter()
    for F, pts in planes.items():
        if heavy(F):
            for a in range(q):
                for k in (k for k in axes if F[k] is None):
                    degrees[F[:k]+(a,)+F[k+1:]] += 1
    edges = defaultdict(dict)
    for F, pts in planes.items():
        if not heavy(F):
            continue
        i, j = (k for k in axes if F[k] is None)
        for c in axes:
            if c in (i, j):
                continue
            cube = flat(F, c)
            outside = [y for a in range(q) if a != F[c]
                       for y in planes.get(cube[:c]+(a,)+cube[c+1:], ())]
            if any(heavy(cube[:c]+(a,)+cube[c+1:]) for a in range(q)
                   if a != F[c]):
                continue
            for y in outside:
                x = y[:c]+(F[c],)+y[c+1:]
                if any(flat(x, k) in lines or len(planes[flat(x, k, c)]) > cutoff
                       for k in (i, j)):
                    continue
                g = flat(y, c)
                if (i, j) in edges[g]:
                    assert edges[g][i, j] == x
                edges[g][i, j] = x
    budget = small = high = 0
    for g in lines:
        c = g.index(None)
        r = sum(len(planes[flat(g, k)]) > cutoff for k in axes if k != c)
        budget += r*lines[g]
        group = edges[g]
        assert 2*len(group) <= (n-1-r)*(n-2-r)
        for x, count in Counter(group.values()).items():
            t = sum(flat(x, k) in lines for k in axes)
            small += max(0, t-1-r)
            high += count * lines[g] * (t > r+1)
            deg = Counter(k for pair, z in group.items() if z == x for k in pair)
            assert all(d <= degrees[flat(x, k)] for k, d in deg.items())
    assert budget == 2*sum(len(p) for p in planes.values() if len(p)>cutoff)
    assert small <= 2*sum(len(p)*(len(p)-1) for p in planes.values() if len(p)<=cutoff)
    print(label, q, h, cutoff, sum(lines[g]*len(edges[g]) for g in lines), high, budget, small)


path = Path(__file__).resolve().parents[1] / "nachopt464/out/CA_328_4_6_4_start_c0.txt"
S = {tuple(map(int, row.split())) for row in path.read_text().splitlines()}
for h in (1, 2):
    check(4, 6, S, h, 3, "CA328")

for q in (3, 5):
    for seed in range(2):
        cols = Random(seed).sample(list(product(range(q), repeat=2)), q+2)
        S = set()
        for x in product(range(q), repeat=q+1):
            y = x + (-sum(x) % q,)
            a, b = (sum(u[k]*v for u, v in zip(cols, y)) % q for k in (0, 1))
            if a*b % q == 0:
                S.add(y)
        assert len(S) == (2*q-1)*q**(q-1)
        check(q, q+2, S, q-2, 2, 'axes')
        if seed == 0 and q == 3:
            check(q, q+2, S | {tuple((a+1) % q for a in x) for x in S},
                  q-2, 3, 'union')
for s in (2, 3, 4):
    q = s*s+1
    S = {(a, a, 0) for a in range(s, q)}
    S.update((t%s, t//s, t+1) for t in range(q-1))
    check(q, 3, S, s, s, 'block')
for q in (7, 11):
    n = 6
    S = set()
    for i, j in combinations(range(4), 2):
        for a in range(1, q-1):
            S.add(tuple(a if k in (i, j) else 0 for k in range(n)))
    for c in (4, 5):
        S.add(tuple(int(k == c) for k in range(n)))
    check(q, n, S, 2, 2, 'star')
    S.add((0, 0, 0, 0, 2, 0))
    check(q, n, S, 2, 3, 'double')
