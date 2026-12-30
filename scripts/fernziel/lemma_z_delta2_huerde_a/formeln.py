"""Pruefung der geschlossenen Formeln und Hilfslemmata (Dokument §2, §3, §5). Nur Standardbibliothek.

(a) Fuer generische freie g (g irreduzibel quadratisch): N(g) = D/(g0 g2), D = g1^2 - 4 g0 g2,
    Psi(g) = sum_{b != 0} d_b / f(b) = (g2 Q, g0 g1 g2, g0 Q)/(g0 g2 D), Q = 2 g0 g2 - g1^2.
(b) Z(v): generischer Teil hat <= 2 Punkte, ausser v ~ (0,1,0) und p = 3 mod 4; dann genau die
    generischen Punkte des Kegelschnitts Q = 0. Jede Gerade trifft Z(v) in <= 4 Punkten.
(c) Radon-Identitaet in F_p^3: Summe der Ebenenmassen durch x = p^2 m(x) + (p+1) Sum m.
(d) Funktionen F_p^2 -> F_p mit Summe 0 auf jeder affinen Geraden: Dimension p(p-1)/2,
    aufgespannt von den Monomen vom Grad <= p-2.
(e) Drei Vektoren e1, e2, e3 != 0 in F_p^2 mit sum_{i != j} e_i (x) e_j = 0 liegen auf einer Geraden.
"""
import random
from itertools import product

from kleine_p import proj_points, setup


def check_a_b(p):
    inv = lambda x: pow(x % p, p - 2, p)
    sq = {x*x % p for x in range(1, p)}
    P, free, N, Psi = setup(p)
    gen = [g for g in free if g[0] and g[2]]
    assert len(gen) == p*(p - 1)//2 and len(free) - len(gen) == 3
    for g in gen:
        g0, g1, g2 = g
        D = (g1*g1 - 4*g0*g2) % p
        assert D and D not in sq
        assert N[g] == D*inv(g0*g2) % p
        Q = (2*g0*g2 - g1*g1) % p
        c = inv(g0*g2*D)
        assert Psi[g] == ((g2*Q) % p*c % p, g0*g1*g2 % p*c % p, (g0*Q) % p*c % p)
    lines = [[g for g in P if (l[0]*g[0] + l[1]*g[1] + l[2]*g[2]) % p == 0] for l in P]
    maxgen, maxline, special = 0, 0, []
    for v in P:
        Z = []
        for g in free:
            l = (v[0]*g[0] + v[1]*g[1] + v[2]*g[2]) % p
            if l and all((v[i] + l*Psi[g][i]) % p == 0 for i in range(3)):
                Z.append(g)
        zg = [g for g in Z if g[0] and g[2]]
        if len(zg) > 2:
            assert v == (0, 1, 0) and p % 4 == 3
            assert set(zg) == {g for g in gen if (2*g[0]*g[2] - g[1]*g[1]) % p == 0}
            special.append(len(zg))
        maxgen = max(maxgen, len(zg) if len(zg) <= 2 else 0)
        zs = set(Z)
        maxline = max(maxline, max(len(zs.intersection(L)) for L in lines))
    print(f"p={p}: (a) N und Psi geschlossen an {len(gen)} generischen Formen ok; "
          f"(b) generischer Teil von Z <= {maxgen} ausser v~(0,1,0): {special or 'keiner'}; "
          f"max |Z cap Gerade| = {maxline}")
    assert maxline <= 4


def check_c(p, rng):
    pts = list(product(range(p), repeat=3))
    m = {x: rng.randrange(-3, 4) for x in pts}
    tot = sum(m.values())
    P = proj_points(p)
    for x in rng.sample(pts, 20):
        s = 0
        for u in P:
            t = (u[0]*x[0] + u[1]*x[1] + u[2]*x[2]) % p
            s += sum(m[y] for y in pts if (u[0]*y[0] + u[1]*y[1] + u[2]*y[2]) % p == t)
        assert s == p*p*m[x] + (p + 1)*tot
    print(f"p={p}: (c) Radon-Identitaet an 20 Punkten einer Zufallsgewichtung ok")


def rank_mod(rows, p):
    M = [list(r) for r in rows]
    r = 0
    ncol = len(M[0])
    for c in range(ncol):
        i0 = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if i0 is None:
            continue
        M[r], M[i0] = M[i0], M[r]
        iv = pow(M[r][c], p - 2, p)
        M[r] = [x*iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f*y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r


def check_d(p):
    pts = list(product(range(p), repeat=2))
    idx = {x: i for i, x in enumerate(pts)}
    rows = []
    for d in [(0, 1)] + [(1, s) for s in range(p)]:
        for x0 in pts:
            row = [0]*len(pts)
            for t in range(p):
                row[idx[((x0[0] + t*d[0]) % p, (x0[1] + t*d[1]) % p)]] = 1
            rows.append(tuple(row))
    rows = list(set(rows))
    assert len(rows) == p*p + p
    rk = rank_mod(rows, p)
    mons = [(i, j) for i in range(p) for j in range(p) if i + j <= p - 2]
    for (i, j) in mons:
        vec = [pow(x, i, p)*pow(y, j, p) % p for (x, y) in pts]
        for row in rows:
            assert sum(a*b for a, b in zip(row, vec)) % p == 0
    assert rank_mod([[pow(x, i, p)*pow(y, j, p) % p for (x, y) in pts] for (i, j) in mons], p) == len(mons)
    assert len(pts) - rk == len(mons)
    print(f"p={p}: (d) Rang der Geradeninzidenz {rk} = p(p+1)/2, Kern = Monome vom Grad <= p-2 ({len(mons)})")


def check_e(p):
    vecs = [v for v in product(range(p), repeat=2) if v != (0, 0)]
    sols = 0
    for e1 in vecs:
        for e2 in vecs:
            for e3 in vecs:
                S = [[0, 0], [0, 0]]
                for a, b in ((e1, e2), (e1, e3), (e2, e3)):
                    for i in range(2):
                        for j in range(2):
                            S[i][j] += a[i]*b[j] + b[i]*a[j]
                if all(S[i][j] % p == 0 for i in range(2) for j in range(2)):
                    sols += 1
                    for a, b in ((e1, e2), (e1, e3)):
                        assert (a[0]*b[1] - a[1]*b[0]) % p == 0
    print(f"p={p}: (e) {sols} geordnete Tripel mit sigma_2 = 0, alle kollinear")


if __name__ == "__main__":
    rng = random.Random(20261230)
    for p in (7, 11, 13, 17, 19, 23):
        check_a_b(p)
    for p in (5, 7):
        check_c(p, rng)
    for p in (5, 7, 11):
        check_d(p)
    for p in (5, 7, 11):
        check_e(p)
