"""Incidence ranks, sharpness witnesses and a cube control."""
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
import sys


def rank(rows, p):
    basis = {}
    for word in rows:
        row = [int(a == b) for a in word for b in range(p)]
        for j in range(len(row)):
            v = row[j]
            if not v:
                continue
            if j not in basis:
                basis[j] = [x * pow(v, -1, p) % p for x in row]
                break
            row = [(x-v*y) % p for x, y in zip(row, basis[j])]
    return len(basis)


def project(rows, cols):
    return [tuple(w[i] for i in cols) for w in rows]


def check_oa(rows, p, t):
    for cols in combinations(range(len(rows[0])), t):
        assert len(set(project(rows, cols))) == len(rows) == p**t


def witnesses():
    # Normalized nonlinear examples from mds_prim_unbedingt/output.txt.
    extra = {
        7: [[0, 2, 5, 1, 6, 4, 3]],
        11: [[0, 4, 8, 1, 5, 9, 2, 6, 10, 3, 7],
             [0, 3, 6, 9, 1, 4, 7, 10, 2, 5, 8],
             [0, 2, 10, 7, 6, 1, 9, 5, 3, 8, 4]],
        13: [[0, 6, 1, 9, 2, 12, 7, 10, 4, 11, 5, 8, 3],
             [0, 5, 12, 6, 11, 7, 1, 3, 9, 2, 8, 10, 4],
             [0, 4, 9, 1, 5, 11, 3, 12, 10, 8, 6, 2, 7],
             [0, 3, 7, 11, 1, 6, 10, 5, 2, 12, 9, 4, 8],
             [0, 2, 5, 8, 10, 1, 4, 11, 7, 3, 12, 6, 9]]
    }
    for p in (5, 7, 11, 13):
        rows = [(x, y, (x+y) % p, (2*x+y) % p) for x, y in product(range(p), repeat=2)]
        check_oa(rows, p, 2)
        assert rank(rows, p) == 4*p-6
        print(f'p={p} affine4_rank={rank(rows, p)}')
        if p == 5:
            continue
        net = [(x, y, (x+y) % p, *((y+g[x]) % p for g in extra[p]))
               for x, y in product(range(p), repeat=2)]
        check_oa(net, p, 2)
        k = len(net[0])
        triple = {c: rank(project(net, c), p) for c in combinations(range(k), 3)}
        assert set(triple.values()) == {3*p-3, 3*p-2}
        assert all(triple[0, 1, z] == 3*p-3 for z in range(2, k))
        hist = Counter(sum(triple[c] == 3*p-3 for c in combinations(q, 3))
                       for q in combinations(range(k), 4))
        assert hist[3] and not hist[2]
        print(f'p={p} k={k} cyclic={sum(v==3*p-3 for v in triple.values())}'
              f' four_subnets={dict(sorted(hist.items()))}')


def cube():
    square = ['01234', '10342', '23401', '34120', '42013']
    rows = [(x, y, int(square[x][y])) for x, y in product(range(5), repeat=2)]
    check_oa(rows, 5, 2)
    assert rank(rows, 5) == 13
    for t in (3, 4):
        code = []
        for args in product(range(5), repeat=t):
            y = args[0]
            for x in args[1:]:
                y = int(square[y][x])
            code.append((*args, y))
        check_oa(code, 5, t)
        ranks = Counter()
        for free in combinations(range(t+1), 3):
            fixed = sorted(set(range(t+1))-set(free))
            for vals in product(range(5), repeat=t-2):
                part = [w for w in code if all(w[i] == v for i, v in zip(fixed, vals))]
                ranks[rank(project(part, free), 5)] += 1
        assert ranks == {13: comb(t+1, 3)*5**(t-2)}
        print(f'p=5 t={t} n={t+1} triple_ranks={dict(ranks)}')


def verify(path):
    lines = Path(path).read_text().splitlines()
    assert len(lines) == 9
    for line in lines:
        _, p, k, case, _, pencils, feasible, packed = line.split()
        p, k, case = (int(x.split('=')[1]) for x in (p, k, case))
        if case == 2:
            assert int(pencils) == int(feasible) == int(packed) == (p-2)*comb(p-3, k-4)
        else:
            assert int(packed) == 0


if __name__ == '__main__':
    verify(sys.argv[1])
    witnesses()
    cube()
