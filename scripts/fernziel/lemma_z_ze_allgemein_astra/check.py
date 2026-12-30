"""Exact finite checks of the secant and slice calculations."""
from collections import Counter
from itertools import combinations, permutations, product
from math import comb


def curve(k, n, p):
    return tuple(pow(k, i, p) for i in range(n))


def add(x, t, y, p):
    return tuple((a + t*b) % p for a, b in zip(x, y))


def proj(x, axes, p):
    for h in axes:
        x = tuple((b - h*a) % p for a, b in zip(x, x[1:]))
    return x


def rank(rows, p):
    pivots = {}
    for row in rows:
        for i in range(len(row)):
            a = row[i]
            if not a:
                continue
            if i not in pivots:
                pivots[i] = tuple(x * pow(a, -1, p) % p for x in row)
                break
            row = add(row, -a, pivots[i], p)
    return len(pivots)


def hankel(x, p):
    # Evaluate determinant and its five derivatives by the Leibniz rule.
    det, grad = 0, [0]*5
    for perm in permutations(range(3)):
        sign = (-1)**sum(a > b for a, b in combinations(perm, 2))
        i, j, k = (s+t for s, t in enumerate(perm))
        det += sign*x[i]*x[j]*x[k]
        grad[i] += sign*x[j]*x[k]
        grad[j] += sign*x[i]*x[k]
        grad[k] += sign*x[i]*x[j]
    return det % p, tuple(a % p for a in grad)


def secants(p):
    seen, normals = set(), []
    for k, l in combinations(range(p), 2):
        u, v = curve(k, 5, p), curve(l, 5, p)
        g = (k*l, -k-l, 1)
        normal = tuple(sum(g[i]*g[j] for i, j in product(range(3), repeat=2)
                           if i+j == d) % p for d in range(5))
        normals.append(normal)
        for s, t in product(range(1, p), repeat=2):
            x = add(tuple(s*a % p for a in u), t, v, p)
            assert x[:4] not in seen
            seen.add(x[:4])
            det, grad = hankel(x, p)
            assert not det and grad[4]
            assert grad == tuple(grad[4]*a % p for a in normal)
    assert len(seen) == comb(p, 2)*(p-1)**2
    dim = rank(normals, p)
    if p >= 5:
        assert dim == 5
    print(f"p={p} secants_off_axes={len(seen)} normal_rank={dim}")


def slices(p, r):
    # Exact transversal plus full lines through the origin in planes 0,j.
    cols = [curve(k, r, p) for k in range(p)]
    base = {(0, 0) + z for z in product(range(p), repeat=r-2)}
    extra = {add(tuple(s*a % p for a in cols[0]), -s, v, p)
             for v in cols[1:] for s in range(1, p)}
    w = base | extra
    assert len(w) == p**(r-2)+(p-1)**2 and all(x[0] == 0 for x in w)
    weights = {}
    for axes in combinations(range(p), 2):
        sizes = Counter(proj(x, axes, p) for x in w)
        assert len(sizes) == p**(r-2) and max(sizes.values()) <= p
        e = Counter({z: c-1 for z, c in sizes.items() if c > 1})
        assert e == Counter(proj(x, axes, p) for x in extra)
        weights[axes] = e

    checks = Counter()
    for size in (3, 4):
        for axes in combinations(range(p), size):
            actual = Counter(proj(x, axes, p) for x in w)
            assert len(actual) == p**(r-size)
            for pair in combinations(axes, 2):
                rest = sorted(set(axes)-set(pair))
                summed = Counter()
                for z, mass in weights[pair].items():
                    summed[proj(z, rest, p)] += mass
                for z, count in actual.items():
                    assert count == p**(size-2) + summed[z]
                    checks[size] += 1

    common = 0
    for j, k in combinations(range(1, p), 2):
        zs = {proj(tuple(s*a % p for a in cols[0]), (j, k), p)
              for s in range(1, p)}
        assert len(zs) == p-1 and all(weights[j, k][z] > 0 for z in zs)
        common += len(zs)
    print(f"p={p} r={r} delta={len(extra)} triples={checks[3]} "
          f"quadruples={checks[4]} common={common}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    for prime in (3, 5, 7, 11, 13):
        secants(prime)
    for dimension in (6, 7):
        slices(7, dimension)
