"""Exact syndrome-space checks over small prime fields."""

from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def add(x, t, y, p):
    return tuple((a + t*b) % p for a, b in zip(x, y))


def project(x, i, j, p):
    # Subtract the unique linear combination killing coordinates 0,1.
    t = (x[1] - i[1]*x[0]) * pow(j[1]-i[1], -1, p) % p
    return add(add(x, -t, j, p), t-x[0], i, p)[2:]


def check(p, star):
    zero = (0, 0, 0)
    unit = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cols = [(1, t) + ((t*t % p, t**3 % p, t**4 % p) if star
                      else (unit[t] if t < 3 else zero)) for t in range(p)]
    base = {(0, 0) + y for y in product(range(p), repeat=3)}
    if star:
        extra = {add(tuple(t*x % p for x in cols[0]), -t, j, p)
                 for j in cols[1:] for t in range(1, p)}
    else:
        extra = {(0, b) + y for b in range(1, p) for y in (zero, unit[0])}
    w = base | extra
    assert all(x[0] == 0 for x in w)
    delta = len(w) - p**3
    assert delta == ((p-1)**2 if star else 2*(p-1))
    fibers = {}
    pairs = full = h2 = 0
    for i, j in combinations(cols, 2):
        counts = Counter(project(x, i, j, p) for x in w)
        assert len(counts) == p**3 and max(counts.values()) <= p
        assert sum(c-1 for c in counts.values()) == delta
        fibers[i, j] = fibers[j, i] = counts
        pairs += sum(comb(c, 2) for c in counts.values())
        full += sum(c == p for c in counts.values())
        h2 = max(h2, sum(project(x, i, j, p) == zero for x in cols))
        if not star and i[1] >= 3:
            assert counts[zero] == counts[unit[0]] == p

    # Independent count by differences of W-points, with direction multiplicity.
    mult = Counter(add(tuple(t*x % p for x in i), -t, j, p)
                   for i, j in combinations(cols, 2) for t in range(1, p))
    assert pairs == sum(mult[add(x, -1, y, p)] for x, y in combinations(w, 2))
    print(f"p={p} model={'star' if star else 'boundary'} delta={delta} "
          f"H2={h2} full={full} P2/lift={pairs}")
    if not star:
        assert pairs >= comb(p-3, 2)*2*comb(p, 2)
        return

    i = cols[0]
    symbols = {j: {b for b in range(p) if any(
        add(tuple(b*x % p for x in i), t, j, p) in w for t in range(1, p))}
        for j in cols[1:]}
    tests = collisions = 0
    for j, k in permutations(cols[1:], 2):
        # The k-parallels in the plane through the projected j-line.
        z = project(j, i, k, p)
        line = {tuple(t*x % p for x in z) for t in range(p)}
        excess = [fibers[i, k][y]-1 for y in line]
        assert len(line) == p and sum(excess) >= len(symbols[j]) == p-1
        assert max(excess)*2 >= p-1
        common = symbols[j] & symbols[k]
        classes = {project(tuple(b*x % p for x in i), j, k, p) for b in common}
        assert len(classes) == len(common) == p-1
        assert all(fibers[j, k][y] >= 2 for y in classes)
        tests += 1
        collisions += len(classes)
    print(f"  ordered_tests={tests} common_symbols={collisions}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    for prime in (5, 7, 11):
        for mode in (False, True):
            check(prime, mode)
