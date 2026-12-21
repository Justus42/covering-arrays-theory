"""Projektive Ebenen kleiner Ordnung als Inzidenzlisten (Linien = Mengen von Punktindizes).
q=9: desarguessch, Hall (Fastkörperebene), dual Hall, Hughes (nach Sage HughesPlane).
q=7,8: desarguessch (einzige Ebenen dieser Ordnungen).
Jede Ebene wird beim Bau auf die Axiome geprüft."""
import itertools

# ---- endliche Körper GF(p^e) als Tabellen ----
def gf(q):
    if q in (2, 3, 5, 7):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    if q == 8:   # GF(2)[x]/(x^3+x+1), Elemente als Bitmasken
        def m(a, b):
            r = 0
            for i in range(3):
                if b >> i & 1: r ^= a << i
            for i in (4, 3):
                if r >> i & 1: r ^= 0b1011 << (i - 3)
            return r
        return [[a ^ b for b in range(8)] for a in range(8)], [[m(a, b) for b in range(8)] for a in range(8)]
    if q == 9:   # GF(3)[i]/(i^2+1), Element 3a+b = a*i+b
        def m(x, y):
            a, b = divmod(x, 3); c, d = divmod(y, 3)
            return 3 * ((a * d + b * c) % 3) + (b * d - a * c) % 3
        def ad(x, y):
            a, b = divmod(x, 3); c, d = divmod(y, 3)
            return 3 * ((a + c) % 3) + (b + d) % 3
        return [[ad(x, y) for y in range(9)] for x in range(9)], [[m(x, y) for y in range(9)] for x in range(9)]
    raise ValueError(q)

def check_plane(lines, q):
    n = q * q + q + 1
    assert len(lines) == n and all(len(L) == q + 1 for L in lines)
    seen = set()
    for L in lines:
        for a, b in itertools.combinations(sorted(L), 2):
            assert (a, b) not in seen
            seen.add((a, b))
    assert len(seen) == n * (n - 1) // 2
    return True

def canon_lines(lines):
    return sorted(tuple(sorted(L)) for L in lines)

def desarguesian(q):
    add, mul = gf(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    lines = []
    for l in pts:  # Linien = Punkte des dualen Raums
        L = [i for i, p in enumerate(pts)
             if add[add[mul[l[0]][p[0]]][mul[l[1]][p[1]]]][mul[l[2]][p[2]]] == 0]
        lines.append(L)
    check_plane(lines, q)
    return lines

def translation_plane(q, mulN):
    """Affine Ebene y = x o m + b, x = c über Quasikörper mit Addition des GF(q), projektiv abgeschlossen."""
    add, _ = gf(q)
    P = lambda x, y: x * q + y        # affine Punkte 0..q^2-1
    inf = lambda m: q * q + m          # Richtung Steigung m: q*q+m, vertikal: q*q+q
    lines = []
    for m in range(q):
        for b in range(q):
            lines.append([P(x, add[mulN(x, m)][b]) for x in range(q)] + [inf(m)])
    for c in range(q):
        lines.append([P(c, y) for y in range(q)] + [q * q + q])
    lines.append([q * q + i for i in range(q + 1)])
    check_plane(lines, q)
    return lines

def hall9():
    _, mul = gf(9)
    squares = {mul[a][a] for a in range(1, 9)}
    def nm(a, b):   # Dickson-Fastkörper der Ordnung 9
        if b == 0 or b in squares:
            return mul[a][b]
        return mul[mul[mul[a][a]][a]][b]
    return translation_plane(9, nm)

def dual(lines):
    n = len(lines)
    pts_on = [[] for _ in range(n)]
    for j, L in enumerate(lines):
        for p in L:
            pts_on[p].append(j)
    return pts_on

def hughes9():
    add, mul = gf(9)
    q, q2 = 3, 9
    inv = [None] + [next(b for b in range(1, 9) if mul[a][b] == 1) for a in range(1, 9)]
    pw = lambda a, e: 1 if e == 0 else mul[a][pw(a, e - 1)]
    sq = {mul[a][a] for a in range(1, 9)}
    neg = lambda a: next(b for b in range(9) if add[a][b] == 0)
    def norm(p):
        for i in (2, 1, 0):
            if p[i] == 1: return tuple(p)
            if p[i] != 0:
                k = inv[p[i]]
                if k in sq:
                    return tuple(mul[x][k] for x in p)
                return tuple(pw(mul[x][k], q) for x in p)
    pts = [(x, y, 1) for x in range(9) for y in range(9)] + [(x, 1, 0) for x in range(9)] + [(1, 0, 0)]
    rel = {p: i for i, p in enumerate(pts)}
    # Conway-Polynom x^3+2x+1 über GF(3): a,b,c = 1,2,0; A = [[0,0,-a],[1,0,-b],[0,1,-c]]
    A = [[0, 0, neg(1)], [1, 0, neg(2)], [0, 1, 0]]
    def Av(v):
        return tuple(add[add[mul[A[r][0]][v[0]]][mul[A[r][1]][v[1]]]][mul[A[r][2]][v[2]]] for r in range(3))
    F = {0, 1, 2}   # Teilkörper GF(3) = {0,1,2} in unserer Kodierung (a=0)
    blocks = []
    for a in range(9):
        if a not in F or a == 1:
            aa = inv[a]
            l = [(neg(a), 1, 0)]
            for x in range(9):
                y = neg(mul[aa][add[x][1]])
                if y != 0 and y not in sq:   # Sage: not is_square (0 gilt als Quadrat)
                    y = mul[y][pw(aa, q - 1)]
                l.append((x, y, 1))
            blocks.append(sorted(rel[norm(p)] for p in l))
            for _ in range(q2 + q):
                l = [Av(p) for p in l]
                blocks.append(sorted(rel[norm(p)] for p in l))
    check_plane(blocks, 9)
    return blocks

def all_planes(q):
    if q == 9:
        h = hall9()
        return {"desarg": desarguesian(9), "hall": h, "dualhall": dual(h), "hughes": hughes9()}
    return {"desarg": desarguesian(q)}

if __name__ == "__main__":
    for q in (7, 8, 9):
        for k, v in all_planes(q).items():
            print(q, k, "ok", len(v))
