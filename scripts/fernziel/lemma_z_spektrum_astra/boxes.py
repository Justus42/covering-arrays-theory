"""Exact controls for local partitions and projective collisions."""
from collections import Counter, defaultdict
from fractions import Fraction as F
from itertools import combinations, product
from math import comb


def remove(x, indices):
    return tuple(t for i, t in enumerate(x) if i not in indices)


def boxes(q, S, projective=False, full=False):
    n = q+2
    d = len(S)-q**q
    a = [1, 2, 3, 4, 5, 6]
    h = Counter()
    for x in S:
        for j in range(n):
            for t in range(q):
                if t != x[j]:
                    h[x[:j]+(t,)+x[j+1:]] += 1
    assert not set(h).intersection(S)
    D = sum(t-1 for t in h.values())
    total = weighted = bound = 0
    global_mass = 0
    for j in range(n):
        partners = [i for i in range(n) if i != j]
        if projective:
            groups = defaultdict(list)
            for i in partners:
                groups[min(a[i], a[i]^a[j])].append(i)
            groups = list(groups.values())
            # Classes in the quotient by column j, here represented by minima.
            label = {}
            for x in S:
                z = 0
                for i in partners:
                    if x[i] % 2:
                        z ^= a[i]
                label[x] = tuple(x[i]//2 for i in partners), min(z, z ^ a[j])
            pop = Counter(label.values())
            assert max(pop.values()) <= 8
            if full:
                assert min(pop.values()) == 8
            miss = sum(F(m*(8-m), 8) for m in pop.values())
            assert miss <= sum(min(m, 8-m) for m in pop.values())
            global_mass += miss
        else:
            groups = [partners[:3], partners[3:]]
        for G in groups:
            # Slices in the projection deleting j, then split each alphabet.
            r = 2 if projective else (q+1)//2
            s = (q+r-1)//r
            counts = defaultdict(Counter)
            keys = {}
            for x in S:
                colors = tuple(x[i]//r for i in G)
                block = remove(x, G+[j]), colors
                length = max(min(q-r*t, r) for t in colors)
                z = sum(x[i] % r for i in G) % length
                counts[block][z] += 1
                keys[x] = block, z
            weights = {}
            budget = fees = 0
            for block, row in counts.items():
                sizes = [min(q-r*t, r) for t in block[1]]
                size = 1
                for m in sizes:
                    size *= m
                K = size//sizes[0]
                assert max(row.values()) <= K
                budget += max(0, sum(row.values())-K)
                den = max(K, sum(row.values()))
                for z, m in row.items():
                    weights[block, z] = F(m, K), F(m, den)
            assert budget <= d
            A = U = savings = 0
            if projective:
                direction = a[G[0]]
                packs = Counter()
                for (v, z), m in pop.items():
                    packs[v, min(z, z^direction, z^a[j], z^direction^a[j])] += m
                cost = sum(max(m-8, 0) for m in packs.values())
                assert cost <= d
                glob = {}
                for x, (v, z) in label.items():
                    pack = v, min(z, z^direction, z^a[j], z^direction^a[j])
                    glob[x] = F(pop[v, z], 8), F(pop[v, z], max(8, packs[pack]))
                base = extra = 0
            for i in G:
                faces = defaultdict(list)
                for x in S:
                    faces[remove(x, [i,j])].append(x)
                assert len(faces) == q**q
                for face in faces.values():
                    if len(face) == 1:
                        continue
                    assert sum(weights[keys[x]][1] for x in face) <= s
                    for x in face:
                        w, b = weights[keys[x]]
                        if full:
                            assert w == 1
                        charge = sum(F(1, h[x[:j]+(y[j],)+x[j+1:]]) for y in face if y != x)
                        if projective:
                            rate, reduced = glob[x]
                            base += reduced*charge
                            extra += (rate-reduced)*charge
                        A += charge
                        U += w*charge
                        savings += (w-b)*charge
                        fees += b*charge
            if projective:
                assert base <= F(s*len(G)*d, 2)
                assert extra <= (q-1)*cost
            assert savings <= (q-1)*budget
            assert fees <= F(s*len(G)*d, 2)
            assert U == savings+fees
            total += A
            weighted += U
            bound += (q-1)*d+F(s*len(G)*d, 2)
    assert total == D and weighted <= bound
    if projective:
        print(f"  quotient loss={global_mass}")
    print(f"  boxes projective={int(projective)} D={D} weighted={weighted} bound={bound}")


def collisions(r, s, S):
    # Projective plane over F_2, symbols x + 2y.
    assert r == s == 2
    n = 6
    cols = [1, 2, 3, 4, 5, 6]
    K = 2**(n-3)
    weights = defaultdict(Counter)
    for x in S:
        z = 0
        for i, t in enumerate(x):
            if t % 2:
                z ^= cols[i]
        weights[tuple(t//2 for t in x)][z] += F(1, K)
    exact = all(w == 1 for row in weights.values() for w in row.values())
    major = {y: {z: 2*w-1 for z, w in row.items() if 2*w > 1}
             for y, row in weights.items()}
    J = comb(n, 2)
    sums = costs = 0
    for i, j in combinations(range(n), 2):
        plane = {0, cols[i], cols[j], cols[i]^cols[j]}
        cells = Counter()
        for y, row in weights.items():
            label = remove(y, [i,j])
            for z, w in row.items():
                cells[label, min(z ^ t for t in plane)] += w
            for z, t in combinations(major[y], 2):
                if z ^ t in plane:
                    sums += 2*major[y][z]*major[y][t]
        assert len(cells) == r*s**(n-2) and min(cells.values()) >= 1
        costs += sum(w-1 for w in cells.values())
    mu0 = F(r, s*s)
    c = F(len(S)-4**4, 16)
    assert costs == s**n*J*mu0*c/16
    nu = sum((sum(row.values()) for row in major.values()), F(0))/s**n
    assert s**n*(n-r-1)*nu*(nu-1) <= sums <= (1 if exact else 2)*(r-1)*costs
    print(f"  majority exact={int(exact)} nu={nu} pairs={sums} excess={costs}")


def planes():
    # Minimum number of secants for small point sets, including external points.
    for r, s in [(2, 2), (3, 2), (3, 3)]:
        pts = [(1,i,j) for i,j in product(range(r), repeat=2)]
        pts += [(0,1,j) for j in range(r)] + [(0,0,1)]
        def incident(x, y, z):
            (a,b,c),(d,e,f),(g,h,k) = x,y,z
            return (a*(e*k-f*h)-b*(d*k-f*g)+c*(d*h-e*g)) % r == 0
        lines = {(x,y): [z for z in pts if incident(x,y,z)]
                 for x,y in combinations(pts,2)}
        n = r*s+2
        minimum = comb(n,2)
        num = 0
        for cols in combinations(pts, n):
            counts = Counter(z for pair in combinations(cols, 2) for z in lines[pair])
            minimum = min(minimum, min(counts[z] for z in pts))
            num += 1
        assert minimum >= n-r-1
        print(f"PG(2,{r}) n={n} subsets={num} min={minimum} bound={n-r-1}")
