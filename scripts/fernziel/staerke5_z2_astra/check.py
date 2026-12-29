"""Exact small checks over F_7[i], i^2=3. No external dependencies."""
from itertools import combinations
from math import prod as intprod

F = range(49)
add = [[(a%7+b%7)%7 + 7*((a//7+b//7)%7) for b in F] for a in F]
mul = [[(a%7*b%7+3*(a//7)*(b//7))%7 +
        7*((a%7*(b//7)+a//7*(b%7))%7) for b in F] for a in F]
neg = [row.index(0) for row in add]
inv = [None] + [row.index(1) for row in mul[1:]]
conj = [a%7 + 7*(-(a//7)%7) for a in F]
B = [a for a in F if mul[a][conj[a]] in (1, 2)]


def sub(x, y):
    return add[x][neg[y]]


def product(xs):
    a = 1
    for b in xs:
        a = mul[a][b]
    return a


def line(m, c, twist=False):
    return {(x, add[mul[m][conj[x] if twist else x]][c]) for x in F}


def gauss(rows, n):
    piv = {}
    for row in rows:
        for i, a in enumerate(row):
            if a:
                if i not in piv:
                    piv[i] = [mul[inv[a]][x] for x in row]
                    break
                row[:] = [sub(x, mul[a][y]) for x, y in zip(row, piv[i])]
    return n-len(piv)+int(n in piv), n in piv


def matrix(ls, weights, holes=None):
    rows = []
    for i, j in combinations(range(len(ls)), 2):
        m, c = ls[i]
        t, b = ls[j]
        x = mul[sub(b, c)][inv[sub(m, t)]]
        row = [0]*(2*len(ls)+1)
        for u, v in ((i, j), (j, i)):
            w = weights(u, v, x)
            assert w
            row[2*u:2*u+2] = [w, mul[w][x]]
            row[-1] = sub(row[-1], mul[w][mul[x][x]])
        if holes:
            assert add[mul[row[2*i]][product(sub(x, h) for h in holes[i])]][
                mul[row[2*j]][product(sub(x, h) for h in holes[j])]] == 0
        rows.append(row)
    return gauss(rows, 2*len(ls))


def segre(ls, block, missing, holes=None):
    # Vertical direction missing here or present in the ordinary set.
    # Its determinant factor for every finite slope equals one.
    pts = [line(*l) for l in ls]
    cross = [[(p & b).pop() for b in block] for p in pts]
    D = [product(sub(r, m) for r in missing) for m, c in ls]

    def weight(i, j, x):
        t, b = ls[j]
        return product([D[i], mul[sub(ls[i][0], t)][sub(ls[i][0], t)]] +
                       [sub(sub(y, mul[t][u]), b) for u, y in cross[i]])
    return matrix(ls, weight, holes)


def control():
    # Projective dual parabola, missing 0 and vertical.
    all_ls = [(m, mul[m][m]) for m in F if m]
    block = [line(*l) for l in all_ls[:14]]
    ls = all_ls[14:]
    holes = [[neg[m], neg[add[m][m]]] for m, c in ls]
    result = segre(ls, block, range(15), holes)
    assert result == (1, False)
    print("PG n=34 nullity", result[0])
    # Abstract weights from split quadratics. All roots avoid nodes.
    ls = all_ls[:13]
    for mode, expected in [('pair', 3), ('one-root', 2), ('exception', 1), ('generic', 0)]:
        holes = []
        for i, (m, c) in enumerate(ls):
            choices = [sub(neg[m], a) for a in range(17, 49)]
            start = {'pair': 0, 'one-root': int(i == 0), 'exception': 2*int(i == 0), 'generic': 2*i}[mode]
            holes.append(choices[start:start+2])

        def weight(i, j, x):
            h = product(sub(x, r) for r in holes[i])
            return inv[h] if i < j else neg[inv[h]]
        result = matrix(ls, weight, holes)
        print("abstract n=13", mode, "nullity", result[0])
        assert result == (expected, False)


def andre():
    offsets = [6, 19, 24, 3, 41, 14, 11, 23, 28, 43, 19, 33, 46, 23]
    block = [line(m, c, True) for m, c in zip(sorted(set(B)-{1, 3}), offsets)]
    doubles = set().union(*(a & b for a, b in combinations(block, 2)))
    assert len(doubles) == 91
    dirs = [30, 11, 8, 39, 46, 43]
    dom = {m: [c for c in F if not line(m, c) & doubles] for m in dirs}
    print("Andre domains", [len(dom[m]) for m in dirs])
    print("product", intprod(map(len, dom.values())))

    def visit(ms, ls, points, twice):
        if not ms:
            yield ls
            return
        m = ms[0]
        for c in dom[m]:
            l = line(m, c)
            if not l & twice:
                yield from visit(ms[1:], ls+[(m, c)], points | l, twice | (points & l))
    for ms in [*combinations(dirs, 5), dirs]:
        total = ok = 0
        for ls in visit(ms, [], set.union(*block), doubles):
            total += 1
            ok += not segre(ls, block, B)[1]
        assert (total > 0 and ok == 0) if len(ms) == 6 else ok > 0
        print("dirs", *ms, "triple-free", total, "linear", ok)


control()
andre()
