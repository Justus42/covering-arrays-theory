"""Small incidence and counting checks. No external dependencies."""
from collections import Counter, defaultdict
from itertools import combinations, product
from math import log


def project(x, indices):
    return tuple(x[i] for i in indices)


def distance(x, y):
    return sum(a != b for a, b in zip(x, y))


def entropy(counts):
    total = sum(counts.values())
    return sum(v/total * log(total/v) for v in counts.values() if v)


def transfer(q):
    # Remove redundant rows from a Latin hypercube, preserving all projections.
    axes = range(q+2)
    pairs = list(combinations(axes, 2))
    keep = [tuple(i for i in axes if i not in e) for e in pairs]
    rows = [x+((-sum(x)) % q,) for x in product(range(q), repeat=q+1)]
    counts = [Counter(project(x, k) for x in rows) for k in keep]
    S = []
    for x in rows:
        keys = [project(x, k) for k in keep]
        if all(c[z] > 1 for c, z in zip(counts, keys)):
            for c, z in zip(counts, keys):
                c[z] -= 1
        else:
            S.append(x)
    B = q**q
    d = len(S)-B
    assert all(len(c) == B and min(c.values()) == 1 for c in counts)
    edges = []
    used = set()
    matching = []
    for x, y in combinations(S, 2):
        r = distance(x, y)
        assert r >= 2
        if r == 2:
            edges.append((x, y))
            if x not in used and y not in used:
                matching.append((x, y))
                used.update((x, y))
    assert len(S)-len(used) <= B*(q*q-q+2)//(q*(q+1))
    assert 2*len(edges) >= 2*(q-1)*B
    inside = Counter()
    for family in (matching, edges):
        heads = Counter(x for x, _ in family)
        marginal_deficit = 0.
        for e, k in zip(pairs, keep):
            labels = Counter(project(x, e) for x, _ in family)
            marginal_deficit += 2*log(q)-entropy(labels)
            retained = Counter(project(x, e) for x,y in family
                               if project(x, e) == project(y, e))
            inside[len(family)] += sum(retained.values())
            assert all(retained[z] <= labels[z] for z in retained)
            if family is edges:
                layers = defaultdict(list)
                for x in S:
                    layers[project(x, e)].append(project(x, k))
                for z, layer in layers.items():
                    assert retained[z] == sum(distance(x,y) == 2
                                               for x,y in combinations(layer, 2))
        assert inside[len(family)] == len(family)*q*(q-1)//2
        assert marginal_deficit <= (q+1)*((q+2)*log(q)-entropy(heads))+1e-8

    # Every old q-coordinate projection is used as an excess distribution.
    checks = 0
    for k, c in zip(keep, counts):
        excess = Counter({z: v-1 for z,v in c.items()})
        assert sum(excess.values()) == d
        deficit = 0.
        for i,j in combinations(range(q), 2):
            marginal = Counter()
            for z, v in excess.items():
                marginal[z[i],z[j]] += v
            actual = Counter((x[k[i]],x[k[j]]) for x in S)
            assert all(marginal[z] == actual[z]-q**(q-2)
                       for z in product(range(q), repeat=2))
            deficit += 2*log(q)-entropy(marginal)
            checks += 1
        assert deficit <= (q-1)*(q*log(q)-entropy(excess))+1e-8
    print("q", q, "rows", len(S), "d", d, "matching", len(matching),
          "P2", len(edges), "marginals", checks)


def carriers():
    # Construction of PR 867, additive group F4^2 encoded using XOR.
    q = 5
    mul = ((0,1,2,3), (0,2,3,1), (0,3,1,2))
    cols = [[4*x for x in range(4)]+[1]]
    cols += [[4*x+y for x,y in enumerate(row)]+[1] for row in mul]
    cols += [[0,1,2,3,4]]
    rows = []
    for x in product(range(q), repeat=q):
        a,b,c,d,e = [col[z] for col,z in zip(cols,x)]
        if a ^ b ^ c ^ d ^ e == 0:
            rows.append(x)
    D = 9
    energy = 0
    for i, a in enumerate(cols):
        diff = Counter(x ^ y for x in a for y in a if x != y)
        energy += sum(r*(q-r) for r in diff.values())
        groups = []
        for j, b in enumerate(cols):
            if i == j:
                continue
            sums = Counter(x ^ y for x in a for y in b)
            assert len(sums) == q*q-D
            assert sum(v*(v-1) for v in sums.values()) <= D*(D+1)
            z = max(sums, key=sums.get)
            groups.append(set(a) & {z ^ y for y in b})
        for u,v in combinations(groups, 2):
            t = len(u & v)
            assert t*(t-1) <= 2*D
    assert energy <= q**3+q*q*D*(D+1)
    p2 = sum(distance(x,y) == 2 for x,y in combinations(rows, 2))
    print("one-star q=5 rows", len(rows), "P2", p2, "energy deficit", energy)


transfer(3)
transfer(4)
carriers()
