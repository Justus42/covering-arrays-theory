"""Small exact checks for the two-layer identities. Python 3 and NumPy."""
from collections import Counter
from itertools import combinations, product

import numpy as np


def operations(q):
    if q != 4:
        return lambda x, y: (x+y) % q, lambda x, y: (x*y) % q
    # F_4 in the basis 1,z with z^2=z+1.
    def mul(x, y):
        v = (x if y & 1 else 0) ^ (x << 1 if y & 2 else 0)
        return v ^ 7 if v & 4 else v
    return lambda x, y: x ^ y, mul


def rs(q):
    add, mul = operations(q)
    return np.array([[add(mul(add(mul(a, x), b), x), c) for x in range(q)]+[a]
                     for a, b, c in product(range(q), repeat=3)], dtype=np.int32)


def matches(a, b):
    return (a[:, None, :] == b[None, :, :]).sum(axis=2, dtype=np.int32)


def exterior(q):
    # Normalize three coordinates to 0 by subtracting an RS word.
    code = rs(q)
    for cols in combinations(range(q+1), 3):
        assert len(set(map(tuple, code[:, cols]))) == q**3
    count = 0
    for v in product(range(q), repeat=q-2):
        count += int(np.max(np.sum(code == (0, 0, 0)+v, axis=1)) <= 3)
    print(f'RS q={q} normalized={q**(q-2)} exterior={count} total={count*q**3}')
    assert count == (2 if q == 3 else 0)


def matrices(planes, q):
    # Rows are lines, columns are points (coordinate, symbol).
    n = [(a[:, :, None] == np.arange(q)).reshape(q*q, q*q).astype(np.int32)
         for a in planes]
    eye = np.eye(q*q, dtype=np.int32)
    groups = [q*eye+1-a@a.T for a in n]
    groups.append(np.kron(np.eye(q, dtype=np.int32), np.ones((q, q), dtype=np.int32)))
    infinity = len(planes)
    x = {}
    for i, a in enumerate(n):
        x[i, infinity] = a
        x[infinity, i] = a.T
        for j in range(i):
            m = a@n[j].T
            assert np.max(m) <= 2
            x[i, j] = m % 2
            x[j, i] = x[i, j].T
    for (i, j), a in x.items():
        assert np.all(a@x[j, i] == q*eye+1-groups[i])
        assert np.all(a@groups[j] == 1)
    for i, k in combinations(range(infinity+1), 2):
        total = np.zeros_like(eye)
        for j in range(infinity+1):
            if j in (i, k):
                continue
            z = x[i, j]@x[j, k]
            assert np.all((z == 1) == x[i, k]) and np.max(z) <= 2
            total += z
        if infinity == q:
            assert np.all(total == q-1)
    return x


def local(q):
    # One common point. These are local planes, not full compatible layers.
    rows = rs(q)
    planes = [rows[rows[:, -1] == i, :-1] for i in range(q)]
    x = matrices(planes, q)
    m = matches(planes[0], planes[1])
    tang = x[0, 1]
    within = matches(planes[0], planes[0])
    count = Counter()
    for i, j in combinations(range(q*q), 2):
        h = int(within[i, j])
        count[h, int(tang[i]@tang[j])] += 1
    print(f'local q={q} M22 (extra_shared,common)={sorted(count.items())} '
          f'cross={np.bincount(m.ravel()).tolist()} triangle=OK balance=OK')


def missing_layer(layers, q):
    # Reconstruct each proposed word once per triple. Conflicting proposals
    # or overlaps in four coordinates invalidate the completion.
    triples = list(combinations(range(q+1), 3))
    words = Counter()
    for cols in triples:
        for vals in product(range(q), repeat=3):
            block = np.vstack([a[np.all(a[:, cols] == vals, axis=1)] for a in layers])
            assert len(block) == q-1
            w = dict(zip(cols, vals))
            for x in range(q+1):
                if x not in cols:
                    w[x], = set(range(q))-set(block[:, x])
            words[tuple(w[x] for x in range(q+1))] += 1
    assert len(words) == q**3 and set(words.values()) == {len(triples)}
    return set(words)


def link_example():
    # A single link of size 3 x 4, not three Laguerre layers.
    rows = [np.array([list(map(int, w)) for w in line.split()]) for line in
            ('000 111 222 333', '012 103 231 320', '021 130 213 302')]
    maps = []
    for a in rows:
        assert all(sorted(col) == list(range(4)) for col in a.T)
    for i, j in ((0, 1), (0, 2), (1, 2)):
        m = matches(rows[i], rows[j])
        assert np.max(m) == 1
        maps.append(np.argmin(m, axis=1).tolist())
    ab, ac, bc = maps
    assert [bc[y] for y in ab] != ac
    print(f'link q=4 AB,AC,BC={maps} composition=FAIL (expected)')


def full_three():
    q = 3
    layers = [np.array([w for w in product(range(3), repeat=4) if sum(w) % 3 == a])
              for a in range(q)]
    for i, j in combinations(range(q), 2):
        assert np.max(matches(layers[i], layers[j])) == 3
    for col, val in product(range(4), range(q)):
        planes = [np.delete(layer[layer[:, col] == val], col, axis=1) for layer in layers]
        matrices(planes, q)
    for i in range(3):
        others = [a for j, a in enumerate(layers) if j != i]
        assert missing_layer(others, q) == set(map(tuple, layers[i]))
    tests = 0
    for cols in combinations(range(4), 2):
        for vals in product(range(q), repeat=2):
            rows = [a[np.all(a[:, cols] == vals, axis=1)] for a in layers]
            u, v, w = [(matches(rows[i], rows[j]) == 2).astype(int)
                       for i, j in ((0, 1), (1, 2), (0, 2))]
            assert np.all(u@v == w)
            tests += 1
    print(f'full q=3 points=12 completions=3 matching_compositions={tests} OK')


def hl(q):
    # Projective brackets over prime fields. Last ordinary coordinate is infinity.
    points = [(a, 1) for a in range(q)]+[(1, 0)]
    def det(i, j):
        x, y = points[i]
        u, v = points[j]
        return (x*v-y*u) % q
    words = []
    for a, b in combinations(range(q+2), 2):
        for scale in range(1, q):
            w = []
            for t in range(q+1):
                if t in (a, b):
                    w.append(0)
                elif b == q+1:
                    w.append(scale*pow(det(t, a), -4, q) % q)
                else:
                    w.append(scale*det(a, b)**2*pow(det(t, a)*det(t, b), -2, q) % q)
            words.append(w+[scale if b != q+1 else 0])
    a = np.array(words, dtype=np.int32)
    vals = [a[a[:, -1] == i, :-1] for i in range(q)]
    hist = Counter()
    for i in range(q):
        for j in range(i, q):
            m = matches(vals[i], vals[j])
            if i == j:
                hist['same'] += int(np.sum(np.triu(m > 2, 1)))
            else:
                hist['zero' if i == 0 else 'distinct'] += int(np.sum(m > 3))
    # For A=infinity, rows through A=0 become affine lines after inversion
    # of nonzero values, arranged as quadratic polynomials with fixed lead.
    local_rows = a[a[:, q] == 0]
    residue = np.array([0]+[pow(i, -1, q) for i in range(1, q)])
    polynomials = {tuple(w) for w in rs(q)}
    assert all(tuple(residue[np.delete(w, q)]) in polynomials for w in local_rows)
    print(f"HL q={q} same={hist['same']} zero={hist['zero']} distinct={hist['distinct']} "
          f'infinity_local={len(local_rows)} OK')


if __name__ == '__main__':
    full_three()
    link_example()
    for order in (3, 4, 5, 7):
        exterior(order)
    for order in (3, 5, 7, 11):
        local(order)
    for order in (3, 7, 11, 19):
        hl(order)
