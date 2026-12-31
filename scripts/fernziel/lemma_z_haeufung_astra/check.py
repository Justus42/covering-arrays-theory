"""Exact small incidence tests, Python >= 3.10."""
from collections import Counter, defaultdict
from itertools import combinations, permutations, product
from pathlib import Path
import sys
import runpy

prior = runpy.run_path(str(Path(__file__).resolve().parents[1] / "lemma_z_rand4_astra/check.py"))
geometry, sources, read, selected, word = (prior[k] for k in ("geometry", "sources", "read", "selected", "word"))


def rectangles(q, path, classes, balls, cutoff):
    rows = set(read(path))
    n = q+2
    labels = dict(zip(combinations(range(n), 2), classes))
    occ = {e: Counter(c[x] for x in rows) for e, c in labels.items()}
    active = {x: {} for x in balls}
    for i in range(n):
        group = defaultdict(list)
        for x in balls:
            group[tuple(c[x] for e, c in labels.items() if i in e)].append(x)
        for line in group.values():
            assert len(line) == q
            if rows.intersection(line):
                continue
            x = line[0]
            neighbors = {j for e, c in labels.items() if i in e and
                         occ[e][c[x]] >= cutoff for j in e} - {i}
            if len(neighbors) == 2:
                for y in line:
                    active[y][i] = neighbors | {i}
    pairs = clashes = 0
    for paths in active.values():
        degree = Counter(j for p in paths.values() for j in p)
        bad = sum(bool(a & b) for a, b in combinations(paths.values(), 2))
        assert bad <= sum(v*(v-1)//2 for v in degree.values())
        clashes += bad
        pairs += len(paths)*(len(paths)-1)//2
    total = squares = free = 0
    for (i, j), c in labels.items():
        grids = defaultdict(list)
        for x, paths in active.items():
            if i in paths and j in paths:
                grids[c[x]].append(x)
        for grid in grids.values():
            # A third direction may be coplanar in the quotient. Use
            # the full line keys to recover both coordinates.
            def key(x, axis):
                return tuple(v[x] for e, v in labels.items() if axis in e)
            cells = {(key(x, i), key(x, j)): x for x in grid}
            a, b = map(set, zip(*cells))
            assert len(a)*len(b) == len(cells) == len(grid)
            total += len(grid)
            for u, v in combinations(a, 2):
                for s, t in combinations(b, 2):
                    squares += 1
                    corners = [active[cells[z]] for z in product((u, v), (s, t))]
                    free += all(not p[i] & p[j] for p in corners)
    assert total == pairs
    print(q, len(rows), cutoff, sum(map(len, active.values()))//q,
          pairs, clashes, squares, free)


def layers():
    # m=4 ordinary symbols, two extra symbols. Split the allowed words
    # into two disjoint matchings by first fit with alternating priority.
    base = [set(), set()]
    used = [set(), set()]
    for a in (0, 2):
        for x in sorted(set(permutations((0, 1, 2, 3, a, a ^ 1)))):
            nodes = {word(x, i, -1) for i in range(6) if x[i] in (a, a ^ 1)}
            if not all(selected(v, 2) for v in nodes):
                continue
            for k in sorted(range(2), key=lambda k: len(base[k])):
                if not nodes & used[k]:
                    used[k].update(nodes)
                    base[k].add(x)
                    break
    assert all(base) and not base[0] & base[1]
    rows = set()
    for pos in combinations(range(8), 2):
        for values in product((4, 5), repeat=2):
            fixed = dict(zip(pos, values))
            for x in base[sum(values) % 2]:
                it = iter(x)
                rows.add(tuple(fixed[i] if i in fixed else next(it) for i in range(8)))
    for i in range(8):
        assert len({word(x, i, -1) for x in rows}) == len(rows)
    hist = Counter()
    for pos in combinations(range(8), 3):
        for values in product((4, 5), repeat=3):
            fixed = dict(zip(pos, values))
            for a in range(4):
                for p in set(permutations((0, 1, 2, 3, a))):
                    it = iter(p)
                    y = tuple(fixed[i] if i in fixed else next(it) for i in range(8))
                    w = sum(not any(word(y, i, b) in rows for b in range(6)) for i in pos)
                    hist[w] += 1
                    # Both repeated positions are shared by all three paths.
                    for j in (i for i in range(8) if y[i] == a):
                        assert not any(word(y, j, b) in rows for b in range(6))
    assert sum(hist.values())*3 == 28*4*6*10*24*2
    print("layers", list(map(len, base)), len(rows), sorted(hist.items()))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    print("q rows cutoff lines pairs clashes rectangles disjoint_at_all_corners")
    for q in (4, 5, 7):
        geometry_data = geometry(q)
        for path in sources(q):
            for cutoff in (2, 3):
                rectangles(q, path, *geometry_data, cutoff)
    layers()
