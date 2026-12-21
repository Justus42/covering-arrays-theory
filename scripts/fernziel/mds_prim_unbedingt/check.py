"""Alle normalisierten Familien ohne Symmetriereduktion, Python >= 3.9."""
from collections import Counter
from itertools import combinations
from math import comb


def candidates(p):
    # Etappenweise alle partiellen Permutationen mit verschiedenen f(x)-x.
    partial = [((0,), 1, 1)]
    for x in range(1, p):
        partial = [(f+(y,), used | 1 << y, diffs | 1 << ((y-x) % p))
                   for f, used, diffs in partial for y in range(1, p)
                   if not (used >> y & 1 or diffs >> ((y-x) % p) & 1)]
    return [f for f, _, _ in partial]


def count(p):
    maps = candidates(p)
    pairs = list(combinations(range(p), 2))
    # In jeder Zeile markieren die Bits die Abbildungen mit gleicher Differenz.
    rows = [[bytearray((len(maps)+7)//8) for _ in range(p)] for _ in pairs]
    for i, f in enumerate(maps):
        for row, (x, y) in zip(rows, pairs):
            row[(f[x]-f[y]) % p][i//8] |= 1 << (i % 8)
    masks = [[int.from_bytes(b, 'little') for b in row] for row in rows]
    slopes = {tuple(a*x % p for x in range(p)) for a in range(2, p)}
    counts = Counter()
    links = []
    witness = []

    def visit(pool, chosen, linear):
        k = len(chosen)+3
        counts[k, linear] += 1
        if not linear and len(chosen) > len(witness):
            witness[:] = chosen
        while pool:
            j = pool.bit_length()-1
            pool ^= 1 << j
            visit(pool & links[j], chosen+[maps[j]], linear and maps[j] in slopes)

    counts[3, True] = 1
    for i, f in enumerate(maps):
        forbidden = 0
        for row, (x, y) in zip(masks, pairs):
            forbidden |= row[(f[x]-f[y]) % p]
        links.append(((1 << i)-1) & ~forbidden)
        visit(links[i], [f], f in slopes)

    print(f'p={p} candidates={len(maps)}')
    for k in range(3, p+2):
        assert counts[k, True] == comb(p-2, k-3)
        print(f'k={k} linear={counts[k, True]} nonlinear={counts[k, False]}')
    if witness:
        print('Witness (additional maps):')
        for f in witness:
            print(*f)
        for f, g in combinations([(0,)*p, tuple(range(p))]+witness, 2):
            assert len({(a-b) % p for a, b in zip(f, g)}) == p


for prime in (5, 7, 11, 13):
    count(prime)
