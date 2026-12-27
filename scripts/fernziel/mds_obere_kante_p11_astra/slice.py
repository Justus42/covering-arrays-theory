"""Prune pairs by fixed-ratio convolution in the chart lambda(1)=1."""
from collections import Counter
from itertools import combinations
import sys


def mix(x, y, t):
    return tuple((a + t * (b - a)) % 11 for a, b in zip(x, y))


def prune(points):
    edges = list(combinations(points, 2))
    print("rays", len(points), "pairs", len(edges))
    allowed = set(points)
    while edges:
        before = len(edges)
        for t in range(2, 11):
            images = [(mix(x, y, t), mix(y, x, t)) for x, y in edges]
            counts = Counter(w for pair in images for w in pair)
            # At the midpoint the two orders give the same product.
            edges = [e for e, pair in zip(edges, images)
                     if all(w in allowed or counts[w] > 1 + (t == 6)
                            for w in pair)]
        print("remaining", len(edges))
        if len(edges) == before:
            raise ValueError("unresolved support")


for path in sys.argv[1:]:
    with open(path, encoding="ascii") as data:
        for line in data:
            tag, *packed = line.split()
            assert tag == "survivor"
            rays = [tuple((int(x) >> (5*i)) & 31 for i in range(11))
                    for x in packed]
            assert len(set(rays)) == len(rays)
            assert all(x[:2] == (0, 1) and sorted(x) == list(range(11))
                       for x in rays)
            prune(rays)
