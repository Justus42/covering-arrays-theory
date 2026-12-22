"""Generate positive controls as actual partitions. No non-affine search."""
from itertools import combinations
from math import comb, factorial
from pathlib import Path
import sys


def canonical(partition):
    # Number each fibre by its first occurrence in lexicographic grid order.
    labels = {}
    return bytes(labels.setdefault(z, len(labels)) for z in partition)


def controls(p, k, step):
    h = (p-1)//2
    grid = [(x, y) for x in range(p) for y in range(p)]
    all_nets = set()
    for power in range(1, h):
        for image in range(1, p):
            a = [0]*p
            for i in range(h):
                a[pow(step, i, p)] = pow(step, power*i, p)
            other = a.index(0, 1)
            for i in range(h):
                a[other*pow(step, i, p) % p] = image*pow(step, power*i, p) % p
            if len(set(a)) != p:
                continue
            classes = [canonical((a[y]-m*a[x]) % p for x, y in grid)
                       for m in range(1, p)]
            for c in classes:
                assert canonical(c[(x*step % p)*p+(y*step % p)] for x, y in grid) == c
            for c, d in combinations(classes, 2):
                assert len(set(zip(c, d))) == p*p
            for sub in combinations(classes[1:], k-3):
                all_nets.add(tuple(sorted((classes[0],)+sub)))
    assert len(all_nets) == h*(h-1)*comb(p-2, k-3)
    return len(all_nets)


def sharpness(p, step):
    # Evans/Pott type. x, y, y-x and the graph translates of theta.
    squares = {i*i % p for i in range(1, p)}
    for a, b in combinations(range(2, p), 2):
        theta = [x*(a if x in squares else b) % p for x in range(p)]
        slopes = [c for c in range(p) if len({(theta[x]-c*x) % p for x in range(p)}) == p]
        if 0 in slopes and 1 in slopes:
            assert len(slopes)+2 == (p+1)//2
            assert any(theta[x] != a*x % p for x in range(p))
            assert all(theta[x*step % p] == step*theta[x] % p for x in range(p))
            print(f'p={p} example k={len(slopes)+2} a={a} b={b} slopes={slopes}')
            return
    raise AssertionError('no sharpness example')


def main():
    lines = Path(sys.argv[1]).read_text().splitlines()
    assert len(lines) == 12
    for i, (p, k) in enumerate([(7, 4), (7, 5), (11, 8), (11, 7)]):
        record = dict(token.split('=') for line in lines[3*i:3*i+3] for token in line.split())
        assert (int(record['p']), int(record['k'])) == (p, k)
        assert record['representatives'] == record['processed']
        h = (p-1)//2
        # The identity uses one of h phases in each of two diagonal blocks.
        count = sum(comb(h-1, j)**2 * factorial(j) * comb(h, l)**2 * factorial(l)
                    for j in range(h) for l in range(h+1) if j+l == k-3)
        assert int(record['pencils']) == count
        affine = controls(p, k, 2 if p == 7 else 3)
        delta = int(record['weighted'])-affine
        assert delta >= 0
        print(f'p={p} k={k} affine={affine} remaining={delta}')
    sharpness(7, 2)
    sharpness(11, 3)


if __name__ == '__main__':
    main()
