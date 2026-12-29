"""Count distinct dual lines in the union of the stars from check.cpp."""
from collections import Counter
from itertools import combinations
import sys


def point(h):
    # Representatives of W have first entry zero.
    x = [(a - h[0]) % 11 for a in h]
    scale = pow(next(a for a in x if a), -1, 11)
    return tuple(a * scale % 11 for a in x)


def line(a, b):
    return frozenset([b] + [point([x + t*y for x, y in zip(a, b)])
                             for t in range(11)])


def count(points):
    repeated = {line(a, b) for a, b in combinations(points, 2)}
    hist = Counter(len(points & l) for l in repeated)
    n = len(points) * 177156 - sum((k-1)*v for k, v in hist.items())
    print(len(points), "normals, repeated lines", sorted(hist.items()), "union", n)


with open(sys.argv[1]) as f:
    rows = [s.split() for s in f.readlines()[52:]]
assert len(rows) == 63
points = [point([int(c, 11) for c in r[0]]) for r in rows]
assert len(set(points)) == 63
for group in [points[:39], points[39:], points]:
    count(set(group))
    totals = [sum(int(r[i]) for p, r in zip(points, rows) if p in group)
              for i in range(1, 7)]
    assert totals[0] == sum(totals[1:]) and totals[-1] == 0
    print("incidences", *totals)
