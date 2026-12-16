"""Ab Repo-Wurzel: python3 scripts/fernziel/j4_zw_464/check.py"""
from collections import Counter
from hashlib import sha256
from itertools import combinations, permutations, product
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
Q = "0123"
PAIRS = {a + b for a, b in product(Q, repeat=2)}
AXES = ("xy", "xz", "xw", "yz", "yw", "zw")


def show(points):
    return " ".join(sorted(points))


def holes(points, axes):
    i, j = map("xyzw".index, axes)
    return PAIRS - {p[i] + p[j] for p in points}


def check(points, left, right, axes):
    assert all(len(p) == 4 and set(p) <= set(Q) for p in points)
    assert {p for p in points if p[0] == "0"} == left
    assert {p for p in points if p[1] == "0"} == right
    for pair in axes:
        assert not holes(points, pair), pair


def control():
    data = (ROOT / "nachopt464/out/CA_328_4_6_4_start_c0.txt").read_bytes()
    assert sha256(data).hexdigest() == "2a16c13d2d32b08af0ed0071c335db1607d84f08557d1a3378e52df33d25d079"
    rows = {line.replace(" ", "") for line in data.decode().splitlines()}
    assert len(rows) == 328
    points = {p[:4] for p in rows if p[4:] == "00"}
    left = {p for p in points if p[0] == "0"}
    right = {p for p in points if p[1] == "0"}
    check(points, left, right, AXES)
    print("328, Spalten 5,6 = 00:", len(points), "Punkte, 6/6")


def equality(cube):
    z = r = 0
    lines = []
    for i in range(3):
        def drop(p):
            return p[:i] + p[i+1:]
        lines.append({drop(p) for p in cube})
        r += len(cube) - len(lines[-1])
        for v in Q:
            face = [drop(p) for p in cube if p[i] == v]
            assert face
            a, b = map(set, zip(*face))
            z += 5 * len(face) - 4 - len(a) * len(b)
    t = sum(all(p[:i] + p[i+1:] in lines[i] for i in range(3))
            for p in map("".join, product(Q, repeat=3)) if p not in cube)
    k = len(cube) - 4
    assert k == 2 and 5*z + 10*t - 8*r == 20*k
    print("k Z T r:", k, z, t, r)


def grids(fixed, axis):
    # Bei neun Zusatzpunkten genau ein Eintrag pro freier xy-Zelle.
    rows = [permutations(sorted(b for a, b in holes(fixed, "x"+axis) if a == x))
            for x in Q[1:]]
    for grid in product(*rows):
        values = "".join(map("".join, grid))
        assert len(values) == 9
        if holes(fixed, "y"+axis) <= set(map("".join, zip("123"*3, values))):
            yield values


def main():
    control()
    raw = (ROOT / "kopplung464_abnahme/raw.txt").read_text()
    line, = (s for s in raw.splitlines() if s.startswith("k=2 "))
    mask = int(line.split("witness=")[1])
    cube = {"".join(p) for i, p in enumerate(product(Q, repeat=3)) if mask >> i & 1}
    equality(cube)
    left = {"0"+p for p in cube}
    right = {p[0]+"0"+p[1:] for p in cube}
    overlap = {p for p in left if p[1] == "0"}
    assert overlap == {p for p in right if p[0] == "0"}
    fixed = left | right
    print("x=0:", show(left))
    print("y=0:", show(right))
    print("gemeinsam:", show(overlap))
    for pair in ("xy", "zw"):
        print(pair, "fehlt:", show(holes(fixed, pair)))

    gaps = Counter()
    cells = sorted(holes(fixed, "xy"))
    best = None
    for zs, ws in product(grids(fixed, "z"), grids(fixed, "w")):
        points = fixed | {c+z+w for c, z, w in zip(cells, zs, ws)}
        check(points, left, right, AXES[:-1])
        gap = holes(points, "zw")
        gaps[show(gap)] += 1
        if best is None or len(gap) < len(holes(best, "zw")):
            best = points
    print("Fünferoptima:", sum(gaps.values()))
    for gap, count in sorted(gaps.items()):
        print("  zw fehlt:", gap, "Anzahl:", count)
    assert not set.intersection(*(set(g.split()) for g in gaps))

    full = fixed | set("3301 2210 1112 3313 1221 2322 3123 2131 3232 1333".split())
    for axes, points in ((AXES[:-1], best), (AXES, full)):
        check(points, left, right, axes)
        # Jeder neue Punkt schließt pro Projektion höchstens eine Lücke.
        bound = len(fixed) + max(len(holes(fixed, pair)) for pair in axes)
        assert len(points) == bound
        print(len(axes), "Projektionen, Minimum", bound, show(points))
        print("  zw fehlt:", show(holes(points, "zw")) or "-")
    print("Aufpreis:", len(full) - len(best))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Ohne -O starten")
    main()
