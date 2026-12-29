"""Small exact checks for the cylinder proof. Python 3.9+, no dependencies."""
from collections import Counter
from itertools import combinations, product
from math import comb, prod


def variance(p):
    # At a=0, directly multiply every projective form with a unique
    # finite zero. Representatives are monic, with constant term 0.
    products = Counter()
    for degree in (1, 2, 3):
        for middle in product(range(p), repeat=degree-1):
            values = [sum(c*t**i for i, c in enumerate((*middle, 1), 1)) % p
                      for t in range(1, p)]
            if 0 not in values:
                products[prod(values) % p] += 1
    predicted = Counter({1: 1, p-1: 2})
    predicted[p-4] += (p-1)//2
    for u in range(1, p):
        if pow(u, (p-1)//2, p) == p-1:
            predicted[4*pow(u-1, -1, p) % p] += p-1
    assert products == predicted
    def cost(c):
        return sum(m * (c*x % p) * (p-c*x % p) for x, m in products.items())
    lower = min(map(cost, range(1, p)))
    upper = p*p*(p-1)+2*p
    assert lower > upper
    print(f"p={p} forms={sum(products.values())} min={lower} budget={upper} gap={lower-upper}")


def norm(x, p):
    s = pow(next(a for a in x if a % p), -1, p)
    return tuple(a*s % p for a in x)


def line(a, b, p):
    yield b
    for t in range(p):
        yield norm(tuple(x+t*y for x, y in zip(a, b)), p)


def rref(p):
    for i, j in combinations(range(4), 2):
        cells = [(s, k) for s, pivot in enumerate((i, j))
                 for k in range(pivot+1, 4) if k != j]
        for values in product(range(p), repeat=len(cells)):
            rows = [[0]*4 for _ in range(2)]
            rows[0][i] = rows[1][j] = 1
            for (s, k), v in zip(cells, values):
                rows[s][k] = v
            yield tuple(rows[0]), tuple(rows[1])


def safe_lines(p):
    columns = [(1, i, i*i % p, i**3 % p) for i in range(p)]
    forbidden = {x for a, b in combinations(columns, 2) for x in line(a, b, p)}
    count = Counter()
    total = safe = 0
    for a, b in rref(p):
        total += 1
        points = list(line(a, b, p))
        if forbidden.isdisjoint(points):
            safe += 1
            count.update(points)
    assert total == (p*p+1)*(p*p+p+1)
    assert safe == p*p-p+1 and max(count.values()) <= 3
    print(f"p={p} lines={total} safe={safe} max_through_point={max(count.values())}")


def cylinder_moments(p):
    # All univariate functions at p=5, projected cylinder z=h(x)+b*y.
    tested = zero = 0
    for h in product(range(p), repeat=p):
        for b in range(p):
            first = [sum(h[x]+b*(s*x % p) for x in range(p)) % p
                     for s in range(p)]
            first.append(sum(h[0]+b*y for y in range(p)) % p)
            tested += 1
            if first.count(0) >= 2:
                zero += 1
                assert sum(h) % p == 0 and not any(first)
    print(f"p={p} cylinder_parameters={tested} zero_on_two_or_more={zero}")


def restriction_rank(p):
    # H_0 in dual coordinates (u1,u2,u3). Old and new lines have
    # normals k_i mod k_0 and (k_1+k_2), (k_3+k_4) mod k_0.
    def column(i):
        return tuple(pow(i, d, p) for d in (1, 2, 3))

    normals = [column(i) for i in range(1, p)]
    normals += [tuple((a+b) % p for a, b in zip(column(i), column(j)))
                for i, j in [(1, 2), (3, 4)]]
    assert len({norm(x, p) for x in normals}) == p+1
    powers = [(i, j, p-i-j) for i in range(p+1) for j in range(p-i+1)]
    pivots = {}
    dims = []
    for idx, normal in enumerate(normals, 1):
        coeff = norm(normal, p)
        order = sorted(range(3), key=lambda t: coeff[t] == 0)
        a, b, c = (coeff[t] for t in order)
        assert a == 1
        # Coefficients of x^s y^(p-s) for the restriction
        # F(-b*x-c*y,x,y) must vanish for 0 < s < p.
        for s in range(1, p):
            row = []
            for power in powers:
                i, j, _ = (power[t] for t in order)
                d = s-j
                row.append(comb(i, d)*(-b)**d*(-c)**(i-d) % p if 0 <= d <= i else 0)
            for k in range(len(row)):
                if not row[k]:
                    continue
                if k not in pivots:
                    inv = pow(row[k], -1, p)
                    pivots[k] = [v*inv % p for v in row]
                    break
                row = [(v-row[k]*w) % p for v, w in zip(row, pivots[k])]
        if idx >= p-1:
            dims.append(len(powers)-len(pivots))
    assert dims == [6, 4, 3]
    print(f"p={p} degree_p_kernel_dimensions={dims}")


for prime in (13, 19, 31):
    variance(prime)
safe_lines(13)
cylinder_moments(5)
for prime in (7, 13, 19):
    restriction_rank(prime)
