"""Also place the opposite anchor in a nontrivial orbit at q=9 or 11."""

from itertools import combinations, permutations, product
import sys

r = int(sys.argv[1])
q = 11 if r == 5 else 9
m = (q - 1) // r
ts = sorted(combinations(range(q), 3), key=lambda t: sum(1 << x for x in t))


def mapping(p):
    return [ts.index(tuple(sorted(p[i] for i in t))) for t in ts]


def transform(s, p):
    d = {}
    return bytes(d.setdefault(s[i], len(d)) for i in p)


swap = mapping([q - 1] + list(range(1, q - 1)) + [0])
maps = [
    mapping(
        [r * p[i // r] + (k * i + h[i // r]) % r for i in range(m * r)] + list(tail)
    )
    for p in permutations(range(m))
    if p[0] == 0
    for k in range(1, r)
    for h in product(range(r), repeat=m)
    if h[0] == 0
    for tail in permutations(range(m * r, q))
]
pool = {
    transform(bytes(map(int, line.strip())), list(range(len(ts)))) for line in sys.stdin
}
seen = set()
for s in sorted(pool):
    if s in seen:
        continue
    print("".join(map(str, transform(s, swap))))
    seen.update(transform(s, p) for p in maps)
assert pool == seen
