"""Check the row charge and the four-coordinate inequality exactly."""
from collections import defaultdict, Counter
from itertools import combinations, product
from math import lcm
from pathlib import Path


def fix(x, free):
    return tuple(None if i in free else a for i, a in enumerate(x))


def check(q, S):
    n = q+2
    axes = range(n)
    pairs = list(combinations(axes, 2))
    scale = lcm(*range(1, n+1))
    planes = defaultdict(list)
    lines = defaultdict(list)
    for y in S:
        for i in axes:
            lines[fix(y, (i,))].append(y)
        for ij in pairs:
            planes[fix(y, ij)].append(y)
    assert len(planes) == len(pairs)*q**q
    R = sum(len(p)-1 for p in planes.values())
    load = Counter()
    block = Counter()
    dirty = Counter()
    for x in product(range(q), repeat=n):
        if x in S:
            continue
        occ = [i for i in axes if fix(x, (i,)) in lines]
        for i, j in combinations(occ, 2):
            for axis in (i, j):
                y = min(lines[fix(x, (axis,))])
                w = scale//len(occ)
                load[y] += w
                for kl in combinations(set(axes)-{i, j}, 2):
                    key = (i, j, fix(x, (i, j)+kl))
                    block[key] += w
                    if len(planes[fix(y, kl)]) > 1:
                        dirty[key] += w
    assert max(load.values()) <= (q-1)*n*scale
    assert all(v-dirty[key] <= q*q*(q-1)*scale for key, v in block.items())
    # Count rows in nonsingleton planes, with multiplicity.
    rhs = 2*(q-1)*n*R*scale
    loss = sum(dirty.values())
    assert loss <= rhs
    print(q, len(S), max(map(len, lines.values())), R, scale,
          sum(load.values()), max(load.values()), loss, rhs)


path = Path(__file__).resolve().parents[1]/'nachopt464/out/CA_328_4_6_4_start_c0.txt'
check(4, {tuple(map(int, row.split())) for row in path.read_text().splitlines()})
S = {x for x in product(range(3), repeat=5)
     if sum(x) % 3 == 0 and (x[0]+x[2]+2*x[4])*(x[1]+x[2]+2*x[3]) % 3 == 0}
# Use distinct column pairs.
check(3, S)
check(3, S | {tuple((a+1) % 3 for a in x) for x in S})
