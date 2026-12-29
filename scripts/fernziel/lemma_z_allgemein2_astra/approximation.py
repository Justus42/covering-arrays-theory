"""Finite local checks for the affine approximation arguments, sections 8–12."""
from collections import Counter
from itertools import combinations, product


def redei(p):
    # Two distinct constants normalized to 0 and 1.
    lines = [(a, b) for a, b in product(range(p), repeat=2)
             if (a, b) not in ((0, 0), (0, 1))]
    values = {line: tuple((line[0]*t+line[1]) % p for t in range(p))
              for line in lines}
    # Each bit records one argument with a collision.
    bad = [sum(1 << t for t, v in enumerate(values[line]) if v in (0, 1))
           for line in lines]
    collide = [[sum(1 << t for t in range(p) if values[l][t] == values[k][t])
                for k in lines] for l in lines]
    counts = {size: Counter() for size in range(3, p+1)}

    def visit(chosen, start, mask):
        for i in range(start, len(lines)):
            new = mask | bad[i]
            for j in chosen:
                new |= collide[i][j]
            size = len(chosen)+3
            if new:  # A nonconstant function always meets both constants.
                counts[size][new.bit_count()] += 1
            if size < p:
                visit(chosen+(i,), i+1, new)

    visit((), 0, 0)
    for size, hist in counts.items():
        assert 2*min(hist) >= size
        print(f'p={p} lines={size} families={hist.total()} min_bad={min(hist)}')


def bilinear():
    p = 5
    pairs = list(combinations(range(p), 2))
    hist = Counter()
    for a, b, c, d in product(range(p), repeat=4):
        # Output columns at t=x=y=0 are (1,1), (1,2), (1,3).
        rows = [(t, x, y, (t+x+y+t*(a*x+c*y)) % p,
                 (t+2*x+3*y+t*(b*x+d*y)) % p)
                for t, x, y in product(range(p), repeat=3)]
        loss = max(len(rows)-len({row[:i]+row[i+1:j]+row[j+1:] for row in rows})
                   for i, j in pairs)
        assert bool(loss) == any((a, b, c, d))
        hist[loss] += 1
    print(f'p={p} biaffine max_projection_loss={sorted(hist.items())}')


def singular(p):
    # Section 11: the singular leaf remains in the family.
    # A=(x+y-u, x+2y-v), F=(x+2y,x+4y).
    for i, lam in enumerate((1, 2)):
        covered = set()
        for t, x, y in product(range(p), repeat=3):
            u = (x+y+t*(x+2*y)) % p
            v = (x+2*y+t*(x+4*y)) % p
            covered.add(((x, y)[1-i], u, v))
        gaps = set()
        for z, u, v in product(range(p), repeat=3):
            x, y = (0, z) if i == 0 else (z, 0)
            a, b = x+y-u, x+2*y-v
            f, g = (x+2*y-lam*a) % p, (x+4*y-lam*b) % p
            if (b-(1+i)*a) % p and f and (g-(1+i)*f) % p == 0:
                gaps.add((z, u, v))
        assert not gaps & covered and len(gaps) >= (p-2)*p
        print(f'p={p} i={i} uncovered={p**3-len(covered)} strict={len(gaps)}')


def local_test():
    # All scalar functions on F_3^2, exact distance and four-point test.
    pts = list(product(range(3), repeat=2))
    models = [tuple((a*x+b*y+c) % 3 for x, y in pts)
              for a, b, c in product(range(3), repeat=3)]
    def add(i, j):
        x, y = pts[i]
        u, v = pts[j]
        return 3*((x+u) % 3)+(y+v) % 3

    tests = Counter()
    for z, s, t in product(range(9), repeat=3):
        left = tuple(sorted((z, add(add(z, s), t))))
        right = tuple(sorted((add(z, s), add(z, t))))
        if left != right:
            tests[tuple(sorted((left, right)))] += 1
    hist = Counter()
    for f in product(range(3), repeat=9):
        dist = min(sum(x != y for x, y in zip(f, g)) for g in models)
        fail = sum(n for ((i, j), (k, l)), n in tests.items()
                   if (f[i]+f[j]-f[k]-f[l]) % 3)
        assert dist*81 <= 12*fail and fail <= 4*dist*81
        hist[dist] += 1
    print(f'p=3 scalar functions={hist.total()} distances={sorted(hist.items())}')


if __name__ == '__main__':
    local_test()
    redei(5)
    redei(7)
    bilinear()
    singular(5)
    singular(7)
