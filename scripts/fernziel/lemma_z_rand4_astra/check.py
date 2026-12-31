"""Finite checks for LEMMA_Z_RAND4_ASTRA. Python 3.10+, standard library."""
from collections import Counter, defaultdict
from fractions import Fraction
from itertools import combinations, permutations
from math import factorial
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "lemma_z_global_astra"))
from check import geometry, read, sources  # reuse only input and quotient geometry


def projection(q, lines, f):
    """Coefficient of t^2 in product_i (q I - A_i + t A_i), A_i line sum."""
    p = [f.copy(), dict.fromkeys(f, 0), dict.fromkeys(f, 0)]
    for partition in lines:
        for line in partition:
            totals = [sum(v[x] for x in line) for v in p]
            for r, v in enumerate(p):
                delta = (totals[r-1] if r else 0) - totals[r]
                for x in line:
                    v[x] = q*v[x] + delta
    return p[2]


def array(q, path, classes, balls):
    rows = set(read(path))
    n = q+2
    edges = list(combinations(range(n), 2))
    names = dict(zip(edges, classes))
    occ = {e: Counter(names[e][x] for x in rows) for e in edges}
    assert all(len(occ[e])*q*q == len(balls) for e in edges)
    h = {x: len(rows & balls[x]) for x in balls}
    assert all(h[x] == 1 for x in rows)
    # Finite cutoff for incidence checks only.
    graph = {x: [e for e in edges if occ[e][names[e][x]] >= 3] for x in balls}
    deg = {x: Counter(i for e in graph[x] for i in e) for x in balls}
    lines, hit = [], {x: set() for x in balls}
    for i in range(n):
        group = defaultdict(list)
        for x in balls:
            group[tuple(names[e][x] for e in edges if i in e)].append(x)
        lines.append(list(group.values()))
        for line in lines[-1]:
            assert len(line) == q and len(rows.intersection(line)) <= 1
            if rows.intersection(line):
                for x in line:
                    hit[x].add(i)
    assert all(len(hit[x]) == h[x] for x in balls if x not in rows)
    # Retain faces having >=2 usable occupied lines in both directions.
    good = Counter((e, names[e][x], j) for x in rows for e in graph[x]
                   for j in e if deg[x][j] <= 2)
    kept = {(e, label) for e in edges for label in occ[e]
            if min(good[e, label, j] for j in e) >= 2}
    s, t = {}, {}
    for x in balls:
        s[x], t[x] = Counter(), Counter()
        for e in graph[x]:
            if (e, names[e][x]) in kept:
                for i, j in (e, e[::-1]):
                    s[x][i] += 1
                    if x not in rows and j in hit[x] and deg[x][j] <= 2:
                        t[x][i] += 1
        assert sum(a*a for a in t[x].values()) <= 2*h[x]**2
    for i, partition in enumerate(lines):
        for line in partition:
            assert sum(t[x][i] for x in line) >= s[line[0]][i]*(2-bool(rows.intersection(line)))

    f = {x: int(x in rows) for x in balls}
    g = {x: h[x]-1 for x in balls}
    p = projection(q, lines, g)
    scale = q**n
    assert p == {x: (q-1)*v for x, v in projection(q, lines, f).items()}
    assert sum(v*v for v in p.values()) == scale*sum(g[x]*p[x] for x in balls)
    W = Counter()
    error = 0
    for i, partition in enumerate(lines):
        for line in partition:
            x = line[0]
            occupied = bool(rows.intersection(line))
            tagged = deg[x][i] == 2
            total = sum(p[y] for y in line)
            if tagged and not occupied:
                W.update(line)
            error += (total-q*scale*int(occupied and tagged))**2
    residual = {x: scale*g[x]-p[x] for x in balls}
    left = sum(W[x]*residual[x] for x in balls)
    assert left*left <= sum(v*v for v in W.values())*sum(v*v for v in residual.values())
    print(f"q={q} N={len(rows)*scale//len(balls)} kept={len(kept)} "
          f"W1={sum(W.values())} W2={sum(a*a for a in W.values())} "
          f"line_error={Fraction(error, q*scale**2)} min_P={Fraction(min(p.values()), scale)}")


def sign(values):
    return (-1)**sum(a > b for a, b in combinations(values, 2))


def direction(n, i, j):
    d = (j-i) % n
    return 1 if 2*d < n or (2*d == n and i < j) else -1


def word(y, i, a):
    return y[:i]+(a,)+y[i+1:]


def half(y, i, j, a):
    q = len(y)-2
    v = word(word(y, i, q), j, q+1)
    k, l = v.index(a), v.index(a ^ 1)
    return sign(v)*(-1)**a*direction(q+2, i, k)*direction(q+2, j, l) == 1


def negative():
    y = (-1, -1, -1, 0, 2, 1)
    # Pair a with a XOR 1. Neither placement of 3 works for x_0=0.
    assert not half(word(y, 2, 3), 0, 1, 0)
    assert not half(word(y, 1, 3), 0, 2, 0)
    print("fixed pairs q=4 missing plane (0,*,*,0,2,1)")


def group(a, r):
    return range(a//r*r, a//r*r+r)


def line_key(line, r):
    """Return independent sign index and the deterministic parity multiplier."""
    q = len(line)-2
    j = line.index(-1)
    a, = [v for v, c in Counter(line).items() if c == 2]
    i, k = (u for u, v in enumerate(line) if v == a)
    v = word(word(line, i, q), j, q+1)
    assert set(v) == set(range(q+2))
    key = a, i, k, tuple(line.index(b) for b in group(a, r) if b != a)
    return key, sign(v)


def selected(line, r):
    # A reproducible assignment, used only to test the incidence rules.
    (a, i, k, positions), parity = line_key(line, r)
    return parity*(-1)**(a+i*k+sum(positions)) == 1


def model(q, r):
    n = q+2
    active, edges, checks = set(), set(), 0
    for j in range(n):
        for i, k in combinations([u for u in range(n) if u != j], 2):
            for perm in permutations(range(q)):
                a, it = perm[0], iter(perm[1:])
                line = tuple(-1 if u == j else a if u in (i, k) else next(it)
                             for u in range(n))
                keys = {line_key(line, r)[0]}
                if selected(line, r):
                    active.add(line)
                for b in group(a, r):
                    if b == a:
                        continue
                    x = word(line, j, b)
                    others = [word(x, u, -1) for u in (i, k, line.index(b))]
                    keys.update(line_key(v, r)[0] for v in others)
                    if selected(line, r) and all(selected(v, r) for v in others):
                        edges.add(x)
                assert len(keys) == 1+3*(r-1)
                for u, t in enumerate(line):
                    if t >= 0 and t not in group(a, r):
                        other = word(word(line, j, t), u, -1)
                        assert selected(other, r) != selected(line, r)
                        checks += 1
    assert len(active)*2 == n*(n-1)*q*factorial(q)//2
    used, rows = set(), []
    for x in sorted(edges):
        vertices = {word(x, u, -1) for u in range(n) if x.count(x[u]) == 2}
        assert len(vertices) == 4 and vertices <= active
        if not vertices & used:
            used.update(vertices)
            rows.append(x)
    for i in range(n):
        assert len({y[:i]+y[i+1:] for y in rows}) == len(rows)
    assert rows and len(used) == 4*len(rows)
    print(f"model q={q} r={r} active={len(active)} candidates={len(edges)} "
          f"greedy={len(rows)} parity_tests={checks}")


def octahedra():
    # q=8. All placements of three double symbols, singletons in fixed order.
    ys = sorted(set(permutations((0, 0, 2, 2, 4, 4))))
    checked = 0
    for places in combinations(range(10), 6):
        for values in ys:
            doubles, singles = iter(values), iter((1, 3, 5, 6))
            y = tuple(next(doubles) if a in places else next(singles) for a in range(10))
            out = {}
            for i in places:
                z = word(y, i, 7)
                for j in places:
                    if y[i] != y[j]:
                        out[i, j] = selected(word(z, j, -1), 2)
                for b in {0, 2, 4}-{y[i]}:
                    assert sum(out[i, j] for j in places if y[j] == b) == 1
            assert all(bit != out[j, i] for (i, j), bit in out.items())
            checked += 1
    print(f"model q=8 oriented octahedra={checked}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for q in (4, 5, 7):
        classes, balls = geometry(q)
        for path in sources(q):
            array(q, path, classes, balls)
    negative()
    model(4, 2)
    model(6, 3)
    octahedra()
