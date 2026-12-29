"""Small exact checks for the slice argument. Standard library only."""
from itertools import combinations, combinations_with_replacement, product
from math import comb


def phase_test(p, columns, labels):
    # H_i=(1,i). A character has a unique representative with two leading zeros.
    pairs = list(combinations(range(len(columns)), 2))
    directions = [(a-c, b-d) for (a, b), (c, d) in combinations(labels, 2)]
    minimum = len(pairs)
    count = 0
    for u, v in directions:
        assert all((v-i*u) % p for i in columns)
        vectors = []
        for i, j in pairs:
            # Solve on the two columns by exhaustive substitution.
            (s, t), = [(a, b) for a, b in product(range(p), repeat=2)
                       if (a+b-u) % p == (columns[i]*a+columns[j]*b-v) % p == 0]
            vectors.append((i, j, s, t))
        for tail in product(range(p), repeat=len(columns)-2):
            if not any(tail):
                continue
            character = (0, 0) + tail
            phases = {(s*character[i]+t*character[j]) % p
                      for i, j, s, t in vectors}
            minimum = min(minimum, len(phases))
            assert len(phases) >= 3
            count += 1
    print(f"phases p={p} n={len(columns)} labels={labels} tests={count} min={minimum}")


def plane():
    # r=1, four free directions and two missing directions.
    p = 5
    coords = list(product(range(p), repeat=2))
    images = [[(b-i*a) % p for a, b in coords] for i in range(4)]
    total = distinct = zeros = 0
    for multiset in combinations_with_replacement(range(len(coords)), p):
        total += 1
        points = set(multiset)
        distinct += len(points) == p
        excess = [p-len({image[x] for x in points}) for image in images]
        for j, image in enumerate(images):
            # One representative per occupied parallel is free.
            pairs = sum(image[x] == image[y] for x, y in combinations(points, 2))
            longest = max(sum(image[x] == z for x in points) for z in range(p))
            loss = excess[j] - (p-len(points))
            assert 0 <= 2*pairs <= longest*loss
        if not any(excess):
            zeros += 1
            # Every pair has one of two missing directions, hence collinear.
            assert len(points) == p
            assert (len({coords[x][0] for x in points}) == 1 or
                    len({(coords[x][1]-4*coords[x][0]) % p for x in points}) == 1)
    assert total == comb(29, 5) and zeros == 10
    print(f"plane p=5 multisets={total} sets={distinct} no_loss={zeros}")


def slices():
    p = 5
    def syn(x):
        return sum(x) % p, sum(i*v for i, v in enumerate(x)) % p

    def project(x, j):
        return x[:j] + x[j+1:]

    words = list(product(range(p), repeat=p-1))
    # Every slice contains its original sheet except for selected deletions.
    # The sheet of syndrome (0,w) in each slice ensures blocking.
    Y = [(0, 0), (0, 1), (0, 1), (0, 3), (0, 4)]
    rows = []
    for w in range(p):
        core = {x for x in words if syn(x) == Y[w]}
        if w == 2:
            core = set(sorted(core)[6:])
        rows.append(core | {x for x in words if syn(x) == (0, w)})
    B = p**(p-3)
    c = sum(map(len, rows))-p*B
    assert all(len({(x[i], x[j]) for x in layer}) == B
               for layer in rows for i, j in combinations(range(p-1), 2))
    losses = []
    for j in range(p-1):
        assert len({project(x, j) for layer in rows for x in layer}) == p*B
        occupied = []
        for w, layer in enumerate(rows):
            image = {project(x, j) for x in layer if syn(x) == Y[w]}
            assert 4*len(image) >= 3*B
            occupied.append(image)
        loss = sum(map(len, occupied))-len(set.union(*occupied))
        D = p-len({(v-j*u) % p for u, v in Y})
        assert D*B <= 2*loss <= 2*c
        losses.append(loss)
    print(f"slices p=5 excess={c} occupied_projection_losses={losses}")


phase_test(7, list(range(5)), [(0, 0), (1, 5), (1, 6)])
phase_test(11, list(range(5)), [(0, 0), (0, 1), (0, 3)])
plane()
slices()
