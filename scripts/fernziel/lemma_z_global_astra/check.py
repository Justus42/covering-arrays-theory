"""Finite controls for LEMMA_Z_GLOBAL_ASTRA. Python 3.10+, standard library."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]


def read(path):
    return [tuple(map(int, line.split())) for line in (ROOT / path).read_text().splitlines()
            if line and not line.startswith("#")]


def lift(q, representatives):
    for c, d, a, b in representatives:
        for low in product(range(q), repeat=q - 2):
            coeff = low + (c, d)
            values = []
            for t in range(q):
                v = 0
                for u in reversed(coeff):
                    v = (v * t + u) % q
                values.append(v)
            yield (*values, a, b)


def geometry(q):
    # Identity for q=4, polynomial coefficient quotient for q=5 and 7.
    n = q + 2
    r = n if q == 4 else 4
    if q == 4:
        columns = [tuple(int(i == j) for j in range(n)) for i in range(n)]
    else:
        columns = [(t, 1, 0, 0) for t in range(q)] + [(0, 0, 1, 0), (0, 0, 0, 1)]
    points = list(product(range(q), repeat=r))

    def move(x, v, t):
        return tuple((a + t*b) % q for a, b in zip(x, v))

    # Index all plane cosets without field division (Z/4 for the identity).
    classes = []
    for u, v in combinations(columns, 2):
        index = {}
        for x in points:
            if x in index:
                continue
            for s, t in product(range(q), repeat=2):
                z = move(move(x, u, s), v, t)
                assert z not in index
                index[z] = x
        assert len(index) == len(points)
        classes.append(index)
    balls = {x: {x} | {move(x, v, t) for v in columns for t in range(1, q)}
             for x in points}
    assert all(len(b) == 1+n*(q-1) for b in balls.values())
    return classes, balls


def measure(q, rows, classes, balls, name):
    assert len(set(rows)) == len(rows)
    scale = q**(q+2)//len(balls)
    B = q**q
    d = scale*len(rows)-B
    hist = Counter()
    for plane in classes:
        occ = Counter(plane[x] for x in rows)
        assert len(occ)*scale == B and max(occ.values()) <= q
        assert sum(v-1 for v in occ.values())*scale == d
        hist.update(occ.values())
    h = Counter(z for x in rows for z in balls[x])
    assert all(h[x] == 1 for x in rows)
    holes = set(balls)-h.keys()
    D = scale*sum(t-1 for t in h.values())
    bound = (q-1)*B+(q*q+q-1)*d
    assert D == bound + scale*len(holes)
    assert sum(comb(t, 2) for t in h.values()) == sum(m*(m-1)*f for m, f in hist.items())
    print(f"{name}: q={q} N={B+d} d/Q={Fraction(d,B//q**2)} "
          f"D={D} RHS={bound} holes={D-bound} RHS/D={Fraction(bound,D)}")
    counts = Counter(h.values())
    counts[0] = len(holes)
    print("  h[0..n] =", [scale*counts[t] for t in range(q+3)])
    print("  faces[1..q] =", [scale*hist[t] for t in range(1, q+1)])
    return holes


def line_checks(q, rows, classes, balls):
    """Check (2) and the double count in (8) using a finite size cutoff."""
    n = q + 2
    reps = set(rows)
    h = {x: len(balls[x] & reps) for x in balls}
    pairs = list(combinations(range(n), 2))
    index = dict(zip(pairs, classes))
    occ = {e: Counter(index[e][x] for x in rows) for e in pairs}
    # Intersect all planes through the line to recover its coset.
    plane_sets = {e: {} for e in pairs}
    for e in pairs:
        for x, label in index[e].items():
            plane_sets[e].setdefault(label, []).append(x)
    degree = Counter()
    meet = Counter()
    regular = set()
    for i in range(n):
        edges = [e for e in pairs if i in e]
        lines = {}
        for x in balls:
            key = tuple(index[e][x] for e in edges)
            lines.setdefault(key, []).append(x)
        for line in lines.values():
            assert len(line) == q
            x = line[0]
            sizes = {e: occ[e][index[e][x]] for e in edges}
            assert sum(h[y]-1 for y in line) == 1-len(reps.intersection(line)) + sum(
                m-1 for m in sizes.values())
            heavy = [e for e in edges if sizes[e] >= 2]
            degree[len(heavy)] += 1
            for a, b in combinations(heavy, 2):
                triple = tuple(sorted(set(a+b)))
                # In the quotient several orientations may have the same span.
                # Index both the orientation and the affine coset.
                if (triple, x) in regular:
                    meet[len(heavy)] += 1
                    continue
                planes = list(combinations(triple, 2))
                # Span the cube by translating the i-line along the opposite plane.
                opposite = next(e for e in planes if i not in e)
                cube = {z for y in line for z in plane_sets[opposite][index[opposite][y]]}
                # A rank-two triple has q-fold fibers in the affine image.
                if len(cube) != q**3:
                    continue
                if all(sum(occ[e][label] >= 2 for label in {index[e][z] for z in cube}) == 1
                       for e in planes):
                    regular.update((triple, z) for z in cube)
                    meet[len(heavy)] += 1
    assert sum(meet.values()) * q**3 == 3*len(regular)
    assert sum(t*c for t,c in degree.items()) == 2*q*sum(
        m >= 2 for counts in occ.values() for m in counts.values())
    print("  quotient lines by degree", sorted(degree.items()),
          "regular pairs by degree", sorted(meet.items()))


def exchange(q, rows, classes, balls, depth):
    """Exhaust deletion sets. Exclude all deleted points from replacements.

    For equal sizes this tests symmetric differences up to 2*depth.
    Search only for strict improvement of hole count, or smaller size.
    """
    base = set(rows)
    atoms = {}
    labels = {}
    for x in balls:
        labels[x] = sum(1 << atoms.setdefault((i, p[x]), len(atoms))
                        for i, p in enumerate(classes))
    assert len(atoms) == len(classes)*len(balls)//(q**2)
    holes = set(balls)-set.union(*(balls[x] for x in rows))
    blockers = {x: b & base for x, b in balls.items()}
    # Use integer bitsets for point sets as well as for plane classes.
    bit = {x: 1 << j for j, x in enumerate(balls)}
    point = {v: x for x, v in bit.items()}
    options = {1 << t: 0 for t in range(len(atoms))}
    blocked = {x: sum(bit[z] for z in balls[x]) for x in balls}
    for x, mask in labels.items():
        while mask:
            low = mask & -mask
            options[low] |= bit[x]
            mask -= low
    holders = {low: set() for low in options}
    for x in base:
        mask = labels[x]
        while mask:
            low = mask & -mask
            holders[low].add(x)
            mask -= low
    lost = {x: [(low, owners) for low, owners in holders.items()
                if x in owners and len(owners) <= depth] for x in base}
    assert all(holders.values())
    for size in range(1, depth+1):
        possible = 0
        for deleted in combinations(rows, size):
            rem = set(deleted)
            allowed = holes | {z for x in rem for z in balls[x] if blockers[z] <= rem}
            choices = allowed-rem
            miss = 0
            for x in rem:
                for low, owners in lost[x]:
                    if owners <= rem:
                        miss |= low
            union = 0
            for x in choices:
                union |= labels[x]
            if miss & ~union:
                continue
            possible += 1

            def visit(pool, need, uncovered, left):
                if not need and (left or uncovered.bit_count() < len(holes)):
                    return True
                if not left:
                    return False
                candidates = pool
                pending = need
                while pending:
                    low = pending & -pending
                    hits = options[low] & pool
                    if not hits:
                        return False
                    if left == 1:
                        candidates &= hits
                        if not candidates:
                            return False
                    elif hits.bit_count() < candidates.bit_count():
                        candidates = hits
                    pending -= low
                while candidates:
                    low = candidates & -candidates
                    candidates -= low
                    x = point[low]
                    if visit(pool & ~blocked[x], need & ~labels[x],
                             uncovered & ~blocked[x], left-1):
                        return True
                    pool -= low  # earlier branches exhausted all sets containing x
                return False

            assert not visit(sum(bit[x] for x in choices), miss,
                             sum(bit[x] for x in allowed), size)
        print(f"  delete={size} sets={comb(len(rows),size)} pass-union={possible} improvements=0")


def local_models():
    # In a 4-cycle the two occupied vertices must be adjacent.
    cycle = {(i, (i+1) % 4) for i in range(4)}
    ok = [h for h in product(range(2), repeat=4)
          if all(h[(i-1) % 4]+h[(i+1) % 4] == 1 for i in range(4))]
    assert len(ok) == len(cycle) and all(sum(h[i]*h[j] for i,j in cycle)==1 for h in ok)
    # Complete the link of vertex 0, cycle 1-2-3-4. The four edges
    # require one more triangle each, using one of 1..8 (up to 4 new).
    edges = [(i+1, j+1) for i,j in sorted(cycle)]
    valid = []
    for tips in product(range(1,9), repeat=4):
        if any(t in e for t,e in zip(tips,edges)):
            continue
        triangles = {frozenset((*e,t)) for e,t in zip(edges,tips)}
        triangles.update(frozenset((*e,0)) for e in edges)
        for i in range(1,5):
            link = [f-{i} for f in triangles if i in f]
            if len(link)!=4 or sorted(Counter(v for e in link for v in e).values())!=[2]*4:
                break
        else:
            valid.append(tips)
    assert valid == [(i,)*4 for i in range(5,9)]
    print("cycle hit patterns", len(ok), "octahedron tips", valid)


def sources(q):
    if q == 4:
        return ["scripts/fernziel/konstruktiv464/out/best_fam2_d3n0_B43_344.txt",
                "scripts/fernziel/konstruktiv464/out/best_fam1_fall2_B22_352.txt"]
    return [f"data/phase7/R_q{q}_m{34 if q == 5 else 68}.txt"]


def main():
    if not __debug__:
        raise RuntimeError("Run without -O to keep all assertions enabled")
    local_models()
    bad = set(read("scripts/fernziel/konstruktiv464/out/best_fam2_d2n0_B85_340.txt"))
    assert any(len({x[:i]+x[i+1:] for x in bad}) < len(bad) for i in range(6))
    for q in (4,5,7):
        classes, balls = geometry(q)
        for path in sources(q):
            rows = read(path)
            if q == 5:
                assert set(lift(q, rows)) == set(read("results/phase7/CA_4250_5_7_5.txt"))
            holes = measure(q, rows, classes, balls, Path(path).stem)
            line_checks(q, rows, classes, balls)
            if holes:
                assert all(balls[z] & holes == {z} for z in holes)
                assert not measure(q, rows+sorted(holes), classes, balls, "filled")
            exchange(q, rows, classes, balls, 2 if q==4 else 3)


if __name__ == "__main__":
    main()
