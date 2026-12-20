"""Finite checks for R3_TQ_ZT_RANG8_CODEX.md. Python 3, no dependencies."""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


def times(x, y):
    """F_8 in the polynomial basis modulo X^3 + X + 1."""
    result = 0
    while y:
        if y & 1:
            result ^= x
        y >>= 1
        x <<= 1
        if x & 8:
            x ^= 11
    return result


def fourth_moment(histogram, q, size):
    h = comb(size, 2)
    p = Fraction(1, q)
    u = p * (1 - p)
    expected = (h * u * (1 - 3 * u) + 6 * comb(h, 2) * u**2
                + 36 * comb(size, 3) * (1 - 2 * p) * p**2 * (1 - p)
                + 72 * comb(size, 4) * p**3 * (1 - p))
    actual = sum(count * (q * z - h)**4 for z, count in histogram.items())
    actual = Fraction(actual, sum(histogram.values()) * q**4)
    assert actual == expected
    return actual


def moment_curve():
    # Projective representatives of all nonzero forms on F_8^7.
    # Appending e_7 gives nine points. Count collisions on the first eight.
    q = 8
    mul = [[times(x, y) for y in range(q)] for x in range(q)]
    assert all(len(set(row)) == q for row in mul[1:])
    hist = Counter({28: 1})  # zero form
    for degree in range(1, 8):
        for coeffs in product(range(q), repeat=degree - 1):
            values = []
            for row in mul:
                y = 1
                for c in coeffs:
                    y = row[y] ^ c
                values.append(row[y])
            z = sum(comb(n, 2) for n in Counter(values).values())
            hist[z] += q - 1
    assert sum(hist.values()) == q**7
    assert hist[0] == 5040  # permutations fixing zero
    print("F8 moment curve", sum(hist.values()), "forms, M4 =",
          fourth_moment(hist, q, 8))

    # Odd characteristic, direct enumeration of independent colours.
    hist = Counter(sum(comb(n, 2) for n in Counter(word).values())
                   for word in product(range(3), repeat=8))
    print("3 colours", sum(hist.values()), "words, M4 =", fourth_moment(hist, 3, 8))


def space(basis):
    points = {0}
    for v in basis:
        points |= {x ^ v for x in points}
    return frozenset(points)


def three_spaces(d):
    # All reduced row echelon bases over F_2.
    for pivots in combinations(range(d), 3):
        slots = [(i, j) for i, p in enumerate(pivots)
                 for j in range(p + 1, d) if j not in pivots]
        for bits in product(range(2), repeat=len(slots)):
            rows = [1 << p for p in pivots]
            for (i, j), bit in zip(slots, bits):
                rows[i] |= bit << j
            yield space(rows)


def dual_cases():
    spaces = set(three_spaces(7))
    assert len(spaces) == 11811
    a = space([1, 2, 4])
    for dim in range(4):
        b = space([1 << i for i in range(dim)] +
                  [1 << i for i in range(3, 6 - dim)])
        span = {x ^ y for x in a for y in b}
        eligible = [u for u in spaces if len(u & a) >= 4 and len(u & b) >= 4]
        if dim == 0:
            assert not eligible
        if dim in (1, 2):
            assert all(u <= span or (dim == 2 and a & b <= u) for u in eligible)
        if dim == 2:
            assert any(not u <= span for u in eligible)
        if dim == 3:  # control: omitting the adaptive choice breaks the conclusion
            assert any(not u <= span and not a <= u for u in eligible)
        print("F2^7 intersection dimension", dim, "eligible", len(eligible))


def line_checks():
    # A spanning D in F_3^6. The four directions in the first two
    # coordinates meet every kernel. Two hyperplanes cover every D-line.
    q, d = 3, 6
    points = list(product(range(q), repeat=d))
    axes = [tuple(int(i == j) for i in range(d)) for j in range(d)]
    directions = axes + [(1, t, 0, 0, 0, 0) for t in (1, 2)]

    def dot(f, x):
        return sum(a * b for a, b in zip(f, x)) % q

    def inside(x):
        return sum(x) % q == 0 or x[0] == 0 or x == (1,) * 5 + (2,)

    weights = {x: q * int(inside(x)) - 1 for x in points}
    delta = sum(weights.values()) // q
    spectrum = {}
    for f in points:
        h = [0] * q
        for x, val in weights.items():
            h[dot(f, x)] += val
        assert min(h) >= 0
        # |h0 + h1*z + h2*z^2|^2, z a primitive cube root.
        square = sum(t*t for t in h) - sum(a*b for a, b in combinations(h, 2))
        assert square % (q*q) == 0
        spectrum[f] = square // (q*q)
        assert spectrum[f] <= delta**2
        if any(f):
            assert 2 * spectrum[f] + delta**2 == sum(t*t for t in h) // q
    assert sum(spectrum.values()) * q*q == q**d * sum(t*t for t in weights.values())

    def project(x, v):
        t = x[v.index(1)]
        return tuple((a - t * b) % q for a, b in zip(x, v))

    excess = {}
    for v in directions:
        lines = Counter(project(x, v) for x in points if inside(x))
        assert len(lines) == q**(d-1)
        excess[v] = {x: n - 1 for x, n in lines.items()}
        assert sum(excess[v].values()) == delta
        tv = sum(s for f, s in spectrum.items() if not dot(f, v))
        assert tv == q**(d-1) * sum(t*t for t in excess[v].values())

    # Test the transfer and weighted intersection step on all coordinate
    # 3-flats containing a given direction, including zero-excess flats.
    tests = 0
    for w in directions:
        counts = Counter()
        for v in directions:
            for fixed in combinations([i for i in range(d) if v[i] == 0], 3):
                masses = Counter()
                projections = {}
                for x in points:
                    key = tuple(x[i] for i in fixed)
                    masses[key] += weights[x]
                    projections.setdefault(key, set()).add(project(x, w))
                for key, image in projections.items():
                    mass = sum(excess[w][x] for x in image)
                    assert 0 <= masses[key] <= q * mass
                    counts.update(image)
                    tests += 1
        total = sum(excess[w][x] * n for x, n in counts.items())
        pairs = sum(excess[w][x] * n*n for x, n in counts.items())
        assert total**2 <= delta * pairs
    print("F3^6 delta", delta, "transfers", tests)


def outliers():
    # W3 from ../zt_robust/zt_robust.py. Vary the affine height.
    words = "0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220"
    rows = [tuple(map(int, w)) for w in words.split()]
    columns = [tuple(int(i == j) for j in range(3)) for i in range(4)]
    points = list(product(range(3), repeat=3))

    def move(x, t, v):
        return tuple((a + t*b) % 3 for a, b in zip(x, v))

    def line(x, v):
        return frozenset(move(x, t, v) for t in range(3))

    checks = strict = 0
    for a0, a1, a2, height in product((1, 2), (1, 2), (1, 2), range(3)):
        # Normalize the first three columns by scaling the original symbols.
        scaled = [tuple(x*y % 3 for x, y in zip(r, (a0, a1, a2, 1))) for r in rows]
        data = [((sum(r) - height) % 3, r[:3]) for r in scaled]
        core = {x for z, x in data if z == 0}
        holes = {}
        for a, b in combinations(columns, 2):
            v = move(a, -1, b)
            lines = {line(x, v) for x in points}
            for c in (a, b):
                image = Counter(move(x, -z, c) for z, x in data)
                assert all(image[x] >= 1 for x in core)
                assert all(sum(image[x] for x in ell) >= 1 for ell in lines)
            holes[v] = {ell for ell in lines if not core & ell}
            assert len(holes[v]) <= len(rows) - len(core)
            assert sum(max(0, len(ell & core)-1) for ell in lines) <= len(rows)-9

        for v in holes:
            for flat in {line(x, v) for x in points}:
                before = len(core & flat) - 1
                for w in holes:
                    image = {line(x, w) for x in flat}
                    expanded = frozenset.union(*image)
                    lost = sum(ell <= expanded - flat for ell in holes[v])
                    after = sum(max(0, len(core & ell)-1) for ell in image)
                    assert after >= before - lost
                    strict += after < before
                    checks += 1
    assert strict > 0  # omitting the loss really fails
    print("W3 transfers", checks, "decreases", strict)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O to enable assertions")
    moment_curve()
    dual_cases()
    line_checks()
    outliers()
