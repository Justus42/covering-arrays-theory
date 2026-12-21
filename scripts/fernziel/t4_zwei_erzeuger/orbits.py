"""Check lists independently and quotient by rotations and orbit permutations."""

import sys
from itertools import combinations, permutations, product

q = int(sys.argv[1])
free = sys.argv[2] == "free"
r = 3 if free else int(sys.argv[2])
n = q - 1
m = n // r
triples = sorted(combinations(range(q), 3), key=lambda t: sum(1 << x for x in t))
idx = {t: i for i, t in enumerate(triples)}
pairs = list(combinations(range(q), 2))
links = [[i for i, t in enumerate(triples) if set(p) <= set(t)] for p in pairs]


def perm(p):
    return [idx[tuple(sorted(p[x] for x in t))] for t in triples]


def norm(s):
    d = {}
    return bytes(d.setdefault(x, len(d)) for x in s)


def transform(s, p):
    return norm(s[i] for i in p)


moved = 9 if free else m * r
rot = perm([i // r * r + (i + 1) % r for i in range(moved)] + list(range(moved, q)))
pool = set()
for line in sys.stdin:
    s = bytes(map(int, line.strip()))
    assert len(s) == len(triples) and max(s) < n
    deg = [[0] * q for i in range(n)]
    for (a, b), link in zip(pairs, links):
        (missing,) = set(range(n)).difference(s[i] for i in link)
        deg[missing][a] += 1
        deg[missing][b] += 1
    assert all(x in (0, 2) for row in deg for x in row)
    t = norm(s)
    assert t == transform(s, rot) and t not in pool
    pool.add(t)

# A simultaneous translation acts trivially on partitions of the triples.
maps = [
    perm(
        [r * p[i // r] + (k * i + h[i // r]) % r for i in range(m * r)]
        + list(range(m * r, q))
    )
    for p in permutations(range(m))
    for k in range(1, 2 if free else r)
    for h in product(range(r), repeat=m)
    if free or h[0] == 0
]
seen = set()
for s in sorted(pool):
    if s in seen:
        continue
    print("".join(map(str, s)))
    seen.update(transform(s, p) for p in maps)
assert seen == pool
