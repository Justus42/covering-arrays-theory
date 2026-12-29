"""Finite checks for sections 3–5. No search for covering arrays."""
from collections import Counter
from itertools import combinations, product


def det(u, v, p):
    return (u[0]*v[1] - u[1]*v[0]) % p


def plus(u, t, v, p):
    return tuple((a+t*b) % p for a, b in zip(u, v))


def normalize(x, p):
    inv = pow(next(a for a in x if a), -1, p)
    return tuple(a*inv % p for a in x)


def missing(p, rank):
    # Ax=(x0,x1), Fx=(x2,x3). For rank 3 restrict to F0-A1=1.
    # Columns (h,lambda*h) with h=(1,j), lambda=j in rank 3.
    indices = [(j, j if rank == 3 else 1+j % 2) for j in range(p)]
    allowed = [t for t in range(p) if all(t != lam for _, lam in indices)]
    points = [x for x in product(range(p), repeat=4)
              if rank == 4 or (x[2]-x[1]) % p == 1]
    reps = Counter(normalize(x, p) for x in points if det(x[:2], x[2:], p))
    assert max(reps.values()) <= p**(rank-3)
    hist = Counter()
    counts = []
    for j, lam in indices:
        h = (1, j)
        col = h + tuple(lam*a % p for a in h)

        def project(x):
            return plus(x, -x[0], col, p)

        covered = {project(x) for x in points if x[:2] == (0, 0)
                   or any(plus(x[2:], -t, x[:2], p) == (0, 0) for t in allowed)}
        gaps = set()
        for x in points:
            a, f = x[:2], x[2:]
            y = plus(f, -lam, a, p)
            if det(a, h, p) and y != (0, 0) and not det(y, h, p):
                assert det(a, f, p)
                gaps.add(project(x))
        assert not gaps & covered
        assert len(gaps) >= (p-2)*p**(rank-3)
        counts.append(len(gaps))

    for x in reps:
        hist[sum(det(plus(x[2:], -lam, x[:2], p), (1, j), p) == 0
                 for j, lam in indices)] += 1
    print(f'p={p} rank={rank} gaps={min(counts)}..{max(counts)} '
          f'max_reps={max(reps.values())} hits={sorted(hist.items())}')


def graph_test(p):
    # All lines in PG(3,p) from pairs of points, reduced to projective sets.
    pts = {normalize(x, p) for x in product(range(p), repeat=4) if any(x)}
    lines = {frozenset([v]+[normalize(plus(u, t, v, p), p) for t in range(p)])
             for u, v in combinations(pts, 2)}
    dirs = [(1, i) for i in range(p)] + [(0, 1)]
    joins = [{x for x in pts if not det(x[:2], h, p) and not det(x[2:], h, p)}
             for h in dirs]
    good = {line for line in lines if sum(bool(line & join) for join in joins) >= 3}
    expected = {frozenset(normalize(tuple(a*z % p for a in t for z in h), p)
                          for h in dirs) for t in dirs}
    assert good == expected
    print(f'p={p} lines={len(lines)} three_joins={len(good)}')


def core_test(p):
    # Quotient columns on a conic. Enumerate all permitted directions.
    points = {normalize(x, p) for x in product(range(p), repeat=3) if any(x)}
    cols = [(1, i, i*i % p) for i in range(p-2)]

    def plane(u, v):
        return {v} | {normalize(plus(u, t, v, p), p) for t in range(p)}

    admissible = points.difference(*(plane(u, v) for u, v in combinations(cols, 2)))
    equal = distinct = 0
    for a, b in combinations(admissible, 2):
        for h in cols:
            left, right = plane(a, h), plane(b, h)
            assert (left == right) == (h in plane(a, b))
            if left != right:
                assert left & right == {h}
                distinct += 1
            else:
                equal += 1
    assert distinct and equal
    print(f'p={p} admissible={len(admissible)} equal={equal} core_only={distinct}')


if __name__ == '__main__':
    for prime in (5, 7):
        graph_test(prime)
        for dimension in (3, 4):
            missing(prime, dimension)
        core_test(prime)
