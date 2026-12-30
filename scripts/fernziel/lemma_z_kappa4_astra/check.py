"""Direct counts from projections and closed balls, independent of the C++ scores."""
import sys
from collections import Counter
from fractions import Fraction
from itertools import combinations, product


def counts(q, dim, words):
    assert len(set(words)) == len(words)
    assert all(len(x) == dim and all(0 <= i < q for i in x) for x in words)
    for r in (dim-1, dim-2):
        for axes in combinations(range(dim), r):
            size = len({tuple(x[i] for i in axes) for x in words})
            assert size == (len(words) if r == dim-1 else q**r)
    balls = Counter(words)
    for x in words:
        for i in range(dim):
            for a in range(q):
                if a != x[i]:
                    balls[x[:i]+(a,)+x[i+1:]] += 1
    hist = Counter(balls.values())
    d = sum((h-1)*n for h, n in hist.items())
    return len(words)-q**(dim-2), d, hist


def local(q, v):
    k, d, h = counts(q, 3, v)
    sizes = [m for col in zip(*v) for m in Counter(col).values()]
    p = sum(m*(m-1) for m in sizes)
    t = h[3]
    assert p-t == d and 2*p-3*t <= 3*(q-1)*len(v)
    m2 = sorted(sizes)[-2]-1
    assert p <= k*(q+k+3)
    assert (q-1)*p <= (q-1)**2*(q+k)+3*k*k
    if m2:
        assert m2*p <= m2*(q*(q-1)+k*m2+2*k)+3*k*k
    return k, p, t, sizes


def check_bounds():
    # A row, a column, and one additional word at the threshold.
    q = 200
    cross = {(0, i, i) for i in range(q)} | {(i, 0, i) for i in range(q)}
    k, p, t, _ = local(q, cross | {(1, 2, 3)})
    assert 0 < p-2*q*k <= 12 and t >= q-3
    print("extra", q, k, p-2*q*k, t)
    # Worst endpoint estimates from (2) and (3), valid for q >= 200.
    f = Fraction
    assert 48*f(q, q-1) < 49 and 3*f(q+49, q)*f(q+49, q-1) < 5
    assert 2-f(q-1, q-2) >= f(3, 4)
    assert f(q, q-2)+2+12*f(q+4, q) < 16
    assert f(q, q-2)+2+3*f(q+4, q-16) < 7
    for s in range(2, 16):
        assert -400*(s-1)+3*s*s+13*s+4 < 0
    # Propagation in section 5.
    assert f(96, 101*3) >= f(31, 100)
    assert f(96, 100)-f(4, 31) > f(82, 100)
    assert f(99*82, 10000) >= f(8, 10)
    assert f(95*96, 10100) >= f(9, 10)
    assert f(96*8, 1010) >= f(76, 100)
    assert f(76, 100)-f(5*100, 90*99) >= f(70, 100)
    assert f(106, 1000)+2*(1+f(100, 56)) < 6
    print("bounds OK")


def slices(q, words, e, d, hist):
    """Check (1) and the classification of the slices of the construction."""
    total = crosses = 0
    for i, a in product(range(4), range(q)):
        v = [x[:i]+x[i+1:] for x in words if x[i] == a]
        k, p, t, sizes = local(q, v)
        total += p-2*t
        if not a:
            assert k == p == t == 0
        else:
            assert k == t == q-1 and p == (2*q+2)*k
            assert sizes.count(q) == 2 or q == 2
            crosses += 1
    assert total == 8*q*e and 2*d == total+2*hist[4]
    assert crosses == 4*(q-1)


def family(q):
    active = range(1, q)
    w = {(0,)*4}
    for a in active:
        for i in range(4):
            w.add(tuple(0 if i == j else a for j in range(4)))
        for b in active:
            if a != b:
                w.update(((a, a, b, b), (a, b, b, a)))
    e, d, hist = counts(q, 4, w)
    slices(q, w, e, d, hist)
    assert e == (q-1)**2 and d == 4*q*e+q-1
    assert hist[4] == q-1 and hist[3] == 4*(q-1)*(q-2)
    print(q, len(w), e, hist[2], hist[3], hist[4], d, Fraction(d, q*e))


def grid(q, r, a, b):
    # Small prime fields. Include the first row and first column first.
    cols = sorted(product(range(a), range(b)), key=lambda p: all(p))[:r]
    w = []
    for z in product(range(q), repeat=r-1):
        x = z+(-sum(z) % q,)
        if any(sum(u*v for u, v in zip(x, col)) % q == 0 for col in zip(*cols)):
            w.append(x)
    e, d, _ = counts(q, r, w)
    assert e == (q-1)*q**(r-3)
    assert d == e*((2*r-a-b)*q+a*b-r)
    if r == 5:
        total = excess = 0
        for i, j in combinations(range(r), 2):
            for u, v in product(range(q), repeat=2):
                block = [tuple(x[l] for l in range(r) if l not in (i, j))
                         for x in w if x[i] == u and x[j] == v]
                k, p, t, _ = local(q, block)
                total += 2*p-3*t
                excess += k
        assert excess == 10*e and 6*d <= total
    print(q, r, a, b, e, d, Fraction(d, q*e))


def check_search(path):
    with open(path, encoding="utf-8") as f:
        print(next(f).strip())
        for expected, line in zip((3, 4, 5), f, strict=True):
            q, e, d, *indices = map(int, line.split())
            assert q == expected and all(0 <= i < q**4 for i in indices)
            w = [tuple(i//q**k % q for k in (3, 2, 1, 0)) for i in indices]
            assert counts(q, 4, w)[:2] == (e, d)
            assert d <= 4*q*e+e//(q-1)
            if q == 3:
                assert Fraction(d, q*e) == Fraction(25, 6)
            print(line.strip())
            print("checked", q, Fraction(d, q*e))


if __name__ == "__main__":
    check_bounds()
    print("q N e h2 h3 h4 D ratio")
    for order in (*range(2, 11), 16, 25):
        family(order)
    print("grid q r a b e D ratio")
    for args in [(3, 4, 2, 2), (5, 5, 2, 3), (3, 6, 2, 3), (3, 8, 3, 3),
                 (3, 9, 3, 3)]:
        grid(*args)
    check_search(sys.argv[1])
