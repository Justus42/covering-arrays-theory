from collections import Counter, defaultdict
from itertools import permutations, product
from pathlib import Path
import sys
import check


def catalog(path):
    groups = defaultdict(set)
    reduced = Counter()
    reference = (check.ROOT / "kopplung464_abnahme/raw.txt").read_text().splitlines()
    lines = Path(path).read_text().splitlines()
    assert [s for s in lines if not s.startswith("eq ")] == [
        s for s in reference if s.startswith(("m=", "k=2 ", "k=3 "))]
    for line in lines:
        if not line.startswith("eq "):
            continue
        _, k, mask = line.split()
        reduced[k] += 1
        cube = ["".join(p) for i, p in enumerate(product(check.Q, repeat=3))
                if int(mask) >> i & 1]
        assert len(cube) == 4 + int(k)
        # Vor dem Paaren alle Beschriftungen wiederherstellen.
        for z, w in product(permutations(check.Q), repeat=2):
            planes = [set() for _ in check.Q]
            for a, b, c in cube:
                planes[int(a)].add(z[int(b)]+w[int(c)])
            for perm in permutations(tuple(sorted(p)) for p in planes):
                groups[perm[0]].add(perm)
    assert reduced == {"2": 88, "3": 56}
    print("reduziert", sorted(reduced.items()))
    return groups


def profile(cube):
    return sum(map(len,cube))-4, frozenset().union(*cube)


def margins(cube, j):
    # Ein vorhandener Randwert je Ebene, nur das Multiset zählt.
    return {tuple(sorted(p[j] for p in choice)) for choice in product(*cube[1:])}


def blocked(cube, support):
    # Bei zehn neuen Punkten muss jedes fehlende zw genau einmal kommen.
    # Bei Gleichheit muss jedes Vorkommen in eine Ebene, der der Wert fehlt.
    free = cube[1:]
    for pair in sorted(check.PAIRS - support):
        allowed = set(range(3))
        for j in (0, 1):
            missing = {i for i, plane in enumerate(free)
                       if all(p[j] != pair[j] for p in plane)}
            if len(missing) != sum(p[j] == pair[j] for p in check.PAIRS - support):
                continue
            allowed &= missing
        if not allowed:
            return pair
    return None


def count(groups):
    # Direkte Vorlagen für alle Multisettypen, Zeilen und Spalten gleich.
    for edge, grid in [('000', '123231312'), ('003', '231312120'), ('123', '230301012')]:
        for i, v in enumerate(edge):
            assert set(grid[3*i:3*i+3]+v) == set(grid[i::3]+v) == set(check.Q)

    counts = Counter()
    sizes = Counter()
    lower = Counter()
    for face, cubes in groups.items():
        buckets = defaultdict(list)
        for cube in cubes:
            k, support = profile(cube)
            assert all(cube) and len(support) == k+4
            sizes[k] += 1
            buckets[k, support].append(cube)
        for ((k, a), left), ((l, b), right) in product(buckets.items(), repeat=2):
            u = len(a | b)
            counts[k, l, len(face), u] += len(left)*len(right)
            if u > 6:
                continue
            assert k == l == 2 and a == b and u == 6
            # Keine Suche nach Ergänzungen. Prüfe nur Randdaten.
            data = [(margins(c, 0), margins(c, 1), blocked(c, a)) for c in left]
            for (z, w, stop), (zz, ww, other) in product(data, repeat=2):
                assert z & zz and w & ww
                lower[len(face), 11 if stop or other else 10] += 1

    assert len(groups) == 208 and sizes == {2: 34560, 3: 6912}
    assert sum(counts.values()) == sum(len(cubes)**2 for cubes in groups.values())
    print("Schnitte", sorted(sizes.items()), "Flächenbelegungen", len(groups))
    print("k l |F| |zw| Anzahl")
    for key, n in sorted(counts.items()):
        print(*key, n)
    print("gesamt", sum(counts.values()))
    print("zw <= 6", sum(lower.values()), "zw >= 7", sum(counts.values())-sum(lower.values()))
    print("zw <= 6: |F|, Untergrenze neu (6 Projektionen), Anzahl")
    for key, n in sorted(lower.items()):
        print(*key, n)


def witness(groups, triple, five, full):
    cube = tuple(tuple(sorted(p[1:] for p in triple.split() if p[0] == v))
                 for v in check.Q)
    assert cube in groups[cube[0]]
    left = {"0"+p for p in triple.split()}
    right = {p[0]+"0"+p[1:] for p in triple.split()}
    fixed = left | right
    print("x=0", check.show(left), "y=0", check.show(right))
    print("zw fehlt", check.show(check.holes(fixed, 'zw')))
    assert len(check.holes(fixed, 'xy')) == 9
    bound = len(check.holes(fixed, 'zw'))
    if bound == 10:
        obstruction = blocked(cube, profile(cube)[1])
        assert obstruction
        print("kein Platz bei 10 für", obstruction)
    else:
        # Nur beim zweiten Paar gibt es genau einen Randwert pro Zeile/Spalte.
        assert bound == 9 and all(len(plane) == 1 for plane in cube[1:])
        gaps = Counter()
        for z, w in product(check.grids(fixed, 'z'), check.grids(fixed, 'w')):
            points = fixed | {c+a+b for c, a, b in zip(sorted(check.holes(fixed, 'xy')), z, w)}
            check.check(points, left, right, check.AXES[:-1])
            gaps[len(check.holes(points, 'zw'))] += 1
        assert gaps and min(gaps) > 0
        print("9 neue Punkte, Lücken und Häufigkeit", sorted(gaps.items()))
    for axes, extra, n in [(check.AXES[:-1], five, 9), (check.AXES, full, bound+1)]:
        points = fixed | set(extra.split())
        check.check(points, left, right, axes)
        assert len(points) == len(fixed)+n
        print(len(axes), "Projektionen, neu", n, "Minimum", len(points), check.show(points))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Ohne -O starten")
    groups = catalog(sys.argv[1])
    count(groups)
    witness(groups, "001 010 102 203 220 330",
            "1110 1231 1323 2133 2222 2311 3121 3213 3302",
            "1100 1211 2312 3113 3321 3222 1123 2131 1332 2233 3303")
    witness(groups, "000 011 022 033 101 202 303",
            "1112 1223 1330 2133 2210 2321 3120 3231 3312",
            "1210 3112 2213 3320 2221 1123 2130 3231 1332 2311")
