"""Finite controls for the rank gap. Standard library only."""
from itertools import combinations, product
from math import comb


def rank(rows, p):
    pivots = {}
    for row in rows:
        a = list(row)
        for i in range(len(a)):
            if a[i] % p == 0:
                continue
            if i not in pivots:
                inv = pow(a[i], -1, p)
                pivots[i] = [x * inv % p for x in a]
                break
            c = a[i] % p
            a = [(x - c*y) % p for x, y in zip(a, pivots[i])]
    return len(pivots)


def conics(p):
    # Projective binary quadratics normalized at their first nonzero entry.
    patterns = set()
    for a, b, c in product(range(p), repeat=3):
        if next((x for x in (a, b, c) if x), 0) != 1 or (b*b-4*a*c) % p == 0:
            continue
        values = [a*t*t+b*t+c for t in range(p)] + [a]
        key = tuple(pow(x, (p-1)//2, p) for x in values)
        # Handle nonsquare scalings by identifying the two signs.
        key = min(key, tuple(-x % p for x in key))
        assert key not in patterns
        patterns.add(key)
    assert len(patterns) == p*p
    print(p, "conic patterns", len(patterns))


def signs(p, m):
    rays = [(1,)+w for w in product((1, -1), repeat=m-1)]
    seen = set()
    for a, b in combinations(rays, 2):
        for t in range(2, p-1):
            v = tuple((x+t*y)*pow(1+t, -1, p) % p for x, y in zip(a, b))
            assert any(x not in (1, p-1) for x in v)
            assert v not in seen
            seen.add(v)
    print(p, "pairs of positions", m, "unique interior points", len(seen))


def sparse(f, k, allowed):
    # Reduction zeta -> 2 mod 23, of order 11. A common shift makes 0 in A.
    p = 11
    assert pow(2, p, 23) == 1
    chars = [[pow(2, a*x % p, 23) for x in range(p)] for a in range(p)]
    twisted = [[pow(2, (a*x+f(x)) % p, 23) for x in range(p)] for a in range(p)]
    counts = [0]*(k+1)
    for tail in combinations(range(1, p), k-1):
        left = [chars[a] for a in (0,)+tail]
        for right in combinations(twisted, k):
            defect = 2*k-rank(left+list(right), 23)
            counts[defect] += 1
            if defect and allowed:
                # Check that every dependence vanishes on the left at 0.
                assert rank([r+[1] for r in left]+[r+[0] for r in right], 23) == 2*k-defect
    assert sum(counts) == comb(10, k-1)*comb(11, k)
    assert bool(sum(counts[1:])) == allowed
    print(p, "sparsity", k, "defects", counts)


def rectangles(p):
    # Parity check columns (1,t,t^2), infinity. Outputs at 0,1,infinity.
    free = range(2, p)
    def word(i, x, j, y):
        s, t, u = (x*i**k+y*j**k for k in range(3))
        return ((t-s) % p, -t % p, (t-u) % p)
    def rows():
        for i, j in combinations(free, 2):
            for x, y in product(range(1, p), repeat=2):
                out = [0]*(3*(p-1))
                for a, b, sign in ((x, y, 1), (0, y, -1), (x, 0, -1)):
                    for k, z in enumerate(word(i, a, j, b)):
                        if z:
                            out[k*(p-1)+z-1] += sign
                yield out
    r = rank(rows(), p)
    assert r == 3*(p-1)-3
    print(p, "RS rectangles at origin, rank", r)


if __name__ == "__main__":
    for prime in (7, 11, 13):
        conics(prime)
        for size in ((prime-1)//2, (prime+1)//2):
            signs(prime, size)
        rectangles(prime)
    sparse(lambda x: x*x, 2, False)
    sparse(lambda x: int(x == 0), 2, True)
    sparse(lambda x: x**6, 3, False)
