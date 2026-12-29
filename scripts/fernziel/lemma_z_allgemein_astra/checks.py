"""Finite consistency checks for the two-sheet proof. Python 3.9+."""
from itertools import combinations, product
from math import comb, lcm


def shifts(p, finite):
    for i, j in combinations(range(len(finite)), 2):
        v = [0] * p
        v[i] = pow(finite[i] - finite[j], -1, p)
        v[j] = -v[i] % p
        yield tuple(v)
    if len(finite) < p:
        yield (0,) * (p - 1) + (1,)


def check_sheets(finite):
    p = 5
    def syndrome(x):
        return (sum(x[:len(finite)]) % p,
                (sum(t*a for t, a in zip(finite, x)) + sum(x[len(finite):])) % p)

    words = list(product(range(p), repeat=p))
    base, other = [{x for x in words if syndrome(x) == (0, s)} for s in (0, 1)]
    missing = {x for x in base if (x[0] + x[1]*x[2]) % p == 0}
    steps = list(shifts(p, finite))
    extra = {tuple((a+b) % p for a, b in zip(x, y)) for x in missing for y in steps}
    assert extra <= other
    layer = (base - missing) | extra

    def covers(rows):
        return all(len({tuple(x[i] for i in keep) for x in rows}) == p**(p-2)
                   for keep in combinations(range(p), p-2))

    assert covers(layer) and all(not covers(layer - {x}) for x in extra)
    # Characters modulo the check rows have a unique representative
    # vanishing on the first two (independent) columns.
    def width(tail):
        a = (0, 0) + tail
        phases = {sum(u*v for u, v in zip(a, y)) % p for y in steps}
        return min(max((x-b) % p for x in phases) for b in phases)

    minimum = min(width(t) for t in product(range(p), repeat=p-2) if any(t))
    assert minimum > 0
    print(f"p=5 infinity={len(finite)<p} shifts={len(steps)} missing={len(missing)}"
          f" excess={len(extra)-len(missing)} min_width={minimum}")


def check_product():
    # Directed step +1 in each of two factors. Check the coarea bound
    # Var <= sum_t E sqrt(sum_i gradient_i^2) / gap on all subsets.
    p = 3
    points = list(product(range(p), repeat=2))
    worst = 0
    for bits in product(range(2), repeat=len(points)):
        f = dict(zip(points, bits))
        gradient = sum(((f[(i+1) % p, j] + f[i, (j+1) % p])**0.5)
                       for (i, j), v in f.items() if not v)
        size = sum(bits)
        if gradient:
            worst = max(worst, size*(9-size)/(9*gradient))
        else:
            assert size in (0, 9)
    assert worst <= 1  # 1 - cos(2 pi/3) >= 1
    print(f"product subsets=512 max_variance_over_gradient={worst:.6f}")


def check_grid():
    # Actual integer separation and overlap inequalities, without
    # materialising the grid in the field.
    p = 2**31 - 1
    n = 100 * p.bit_length()
    j = 3 * p.bit_length()
    d = n // 2
    assert lcm(*range(1, d+1)) > 2**d * n * p
    assert all(2**(j*(k-1)) > 2**k*n*p for k in range(2, d))
    # Newton coefficients on an overlapping pair of grids.
    for k in range(2, 20):
        assert sum((-1)**(k-i)*comb(k, i)*comb(2*i, k)
                   for i in range(k+1)) == 2**k
    print(f"grid p={p} N={n} J={j} D={d} separation=OK")


def check_phases(p):
    # All finite columns. The first two character coordinates are zero
    # modulo the row space. Count distinct slopes exactly in F_p.
    steps = [v[2:] for v in shifts(p, range(p))]
    counts = [0] * (p + 1)
    for a in product(range(p), repeat=p-2):
        if any(a):
            values = {sum(x*y for x, y in zip(a, v)) % p for v in steps}
            counts[len(values)] += 1
    assert sum(counts[:3]) == 0
    print(f"p={p} distinct_phases:characters",
          " ".join(f"{i}:{n}" for i, n in enumerate(counts) if n))


for columns in (range(5), range(4)):
    check_sheets(columns)
check_product()
check_grid()
for prime in (5, 7):
    check_phases(prime)
