"""Vergiss die Zellnamen. Prüfe jede Partition und den Normalisator von C5."""
from collections import Counter
from itertools import combinations, product
import sys

points = range(11)
triples = sorted(combinations(points, 3), key=lambda t: sum(1 << x for x in t))
index = {t: j for j, t in enumerate(triples)}


def action(a, b, f):
    p = [2*((a*(i//2)+b*(i%2)) % 5) + ((i%2)^f) for i in range(10)] + [10]
    return [index[tuple(sorted(p[i] for i in t))] for t in triples]


def normalize(s):
    labels = {}
    return bytes(labels.setdefault(x, len(labels)) for x in s)


def check(row):
    if len(row) != 165 or sorted(Counter(row).values()) != [16]*5 + [17]*5:
        raise ValueError('Größen')
    for c in range(10):
        blocks = [t for t, d in zip(triples, row) if d == c]
        edges = {p for t in blocks for p in combinations(t, 2)}
        degree = Counter(i for t in blocks for i in t)
        if len(edges) != 3*len(blocks) or any(degree[i] not in (4, 5) for i in points):
            raise ValueError('Paar oder Grad')
    for t, d in zip(triples, row):
        u = tuple(sorted((i+2) % 10 if i < 10 else i for i in t))
        if row[index[u]] != (d+2) % 10:
            raise ValueError('Rotation')


maps = [action(*args) for args in product(range(1, 5), range(5), range(2))]
classes = Counter()
for line in sys.stdin:
    row = list(map(int, line.strip()))
    check(row)
    orbit = {normalize(row[j] for j in p) for p in maps}
    if len(orbit) != 40:
        raise ValueError('Stabilisator')
    classes[min(orbit)] += 1
print('unlabelled', len(classes), 'multiplicities', sorted(Counter(classes.values()).items()))
