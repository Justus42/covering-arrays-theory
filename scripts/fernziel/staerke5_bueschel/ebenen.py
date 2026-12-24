#!/usr/bin/env python3
"""ebenen.py -- projektive Ebenen fuer STAERKE5-BUESCHEL (eigener Bau, nur Standardbibliothek).

Aufruf:  python3 ebenen.py <name> <datei>     schreibt die Ebene als Geradenliste
Namen und Bauarten: siehe BAU am Ende; <name>d ist die duale Ebene.
GF, axiome, dual: uebernommen aus staerke5_r_pn/ebenen.py.
Dateiformat: erste Zeile "n q", dann n Zeilen mit je q+1 Punktnummern (0..n-1).
Affine Bauten: Punkt (x,y) -> x + Q*y, Fernpunkt (m) -> Q^2 + m, (unendlich) -> Q^2 + Q;
Geraden y = x*m + t (Nummer Q*m + t), x = c (Nummer Q^2 + c), Ferngerade (Nummer Q^2 + Q).
Jede Ebene wird vollstaendig auf die Axiome geprueft.
"""
import itertools
import sys


class GF:
    """GF(p^n): Elemente 0..q-1 (Ziffern zur Basis p, niedrigster Grad zuerst)."""

    def __init__(self, q):
        p = next(d for d in range(2, q + 1) if q % d == 0)
        n, t = 0, 1
        while t < q:
            t *= p
            n += 1
        assert t == q
        self.q, self.p, self.n = q, p, n

        def dig(a):
            return [(a // p ** i) % p for i in range(n)]

        def num(d):
            return sum((d[i] % p) * p ** i for i in range(n))
        # Modulpolynom: erstes normiertes irreduzibles x^n - sum c_i x^i (Probe: keine Nullteiler)
        mod = None
        for c in itertools.product(range(p), repeat=n):
            if n > 1 and c[0] == 0:
                continue
            ok = True
            # irreduzibel genau dann, wenn die Multiplikation nullteilerfrei ist (Probe unten)
            mod = list(c)

            def mul(a, b, mod=mod):
                da, db = dig(a), dig(b)
                r = [0] * (2 * n - 1)
                for i in range(n):
                    for j in range(n):
                        r[i + j] += da[i] * db[j]
                for k in range(2 * n - 2, n - 1, -1):
                    cc = r[k]
                    r[k] = 0
                    for i in range(n):
                        r[k - n + i] += cc * mod[i]
                return num(r[:n])
            M = [[mul(a, b) for b in range(q)] for a in range(q)]
            if all(M[a][b] != 0 for a in range(1, q) for b in range(1, q)):
                break
            ok = False
        assert ok
        self.mul = M
        self.add = [[num([x + y for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
        self.neg = [num([-x for x in dig(a)]) for a in range(q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.inv = [None] + [next(b for b in range(1, q) if M[a][b] == 1) for a in range(1, q)]
        self.sq = set(M[a][a] for a in range(1, q))

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r


def axiome(geraden, q):
    n = q * q + q + 1
    assert len(geraden) == n
    seen = bytearray(n * n)
    for g in geraden:
        assert len(g) == q + 1 and len(set(g)) == q + 1
        for a in g:
            for b in g:
                if a != b:
                    assert not seen[a * n + b], 'Punktpaar auf zwei Geraden'
                    seen[a * n + b] = 1
    assert sum(seen) == n * (n - 1)


def dual(geraden):
    n = len(geraden)
    durch = [[] for _ in range(n)]
    for L, g in enumerate(geraden):
        for p in g:
            durch[p].append(L)
    return [sorted(d) for d in durch]


# ---------------------------------------------------------------- Ende der aus staerke5_r_pn uebernommenen Teile
# (Kopf oben ist der von staerke5_r_pn/ebenen.py; die Liste der Ebenen steht in BAU unten.)


def affin(Q, add, mulxm):
    """Ebene mit Geraden y = x*m + t (Nummer Q*m + t), x = c (Q^2 + c), Ferngerade (Q^2 + Q).
    Punkt (x,y) -> x + Q*y, (m) -> Q^2 + m, (unendlich) -> Q^2 + Q."""
    g = []
    for m in range(Q):
        for t in range(Q):
            g.append(sorted([x + Q * add[mulxm[x][m]][t] for x in range(Q)] + [Q * Q + m]))
    for c in range(Q):
        g.append(sorted([c + Q * y for y in range(Q)] + [Q * Q + Q]))
    g.append(list(range(Q * Q, Q * Q + Q + 1)))
    return g


def pruefe_quasi(Q, add, mul, links):
    """x*0 = 0, x*1 = x (1 = Element 1), x -> x*m additiv (rechtsdistributiv, Translationsebene) bzw.
    m -> x*m additiv (links=True: Translationspunkt (unendlich))."""
    R = range(Q)
    assert all(mul[x][0] == 0 and mul[0][x] == 0 for x in R)
    if links:
        assert all(mul[x][add[a][b]] == add[mul[x][a]][mul[x][b]] for x in R for a in R for b in R)
    else:
        assert all(mul[add[a][b]][m] == add[mul[a][m]][mul[b][m]] for m in R for a in R for b in R)


def pg(q):
    F = GF(q)
    return affin(q, F.add, F.mul)


def q_pg(q):
    F = GF(q)
    return q, F.add, F.mul


def andre(q0, J):
    return affin(*q_andre(q0, J))


def q_andre(q0, J):
    """Andre-Quasikoerper ueber GF(q0^2): x*m = x m, falls N(m) = m^(q0+1) nicht in R, sonst x^q0 m;
    R = {w^j : j in J}, w = N(g) fuer das erste primitive Element g.  J = {0}: Hall-Ebene,
    J = gerade j: regulaerer Fastkoerper.  x -> x*m ist additiv: Translationsebene mit Ferngerade."""
    F = GF(q0 * q0)
    Q = q0 * q0
    g = next(a for a in range(2, Q) if len({F.pw(a, e) for e in range(Q - 1)}) == Q - 1)
    w = F.pw(g, q0 + 1)
    R = {F.pw(w, j) for j in J}
    fr = [F.pw(a, q0) for a in range(Q)]
    mul = [[0 if m == 0 else (F.mul[fr[x]][m] if F.pw(m, q0 + 1) in R else F.mul[x][m]) for m in range(Q)]
           for x in range(Q)]
    pruefe_quasi(Q, F.add, mul, False)
    return Q, F.add, mul


def matmul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
            (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)


def ausnahme_fastkoerper(p):
    """Ausnahme-Fastkoerper der Ordnung p^2 (p = 5, 7): eine Untergruppe G von SL(2,p) der Ordnung
    p^2 - 1 ohne Element der Ordnung (p^2-1)/2 (also nicht die Gruppe des regulaeren Fastkoerpers).
    Jede solche Untergruppe hat keine Eigenwerte 1 ausser in I (Ordnung prim zu p), wirkt also scharf
    transitiv auf GF(p)^2 \\ 0, und {0} + G ist eine Spreizmenge.  Suche: erstes Paar (A, B) in
    lexikographischer Ordnung mit |<A,B>| = p^2 - 1."""
    I = (1, 0, 0, 1)
    SL = [M for M in itertools.product(range(p), repeat=4) if (M[0] * M[3] - M[1] * M[2]) % p == 1]

    def ordn(M):
        o, X = 1, M
        while X != I:
            X = matmul(X, M, p)
            o += 1
        return o

    def erzeuge(gens, schranke):
        G = {I}
        rand = [I]
        while rand:
            neu = []
            for X in rand:
                for S in gens:
                    Y = matmul(X, S, p)
                    if Y not in G:
                        G.add(Y)
                        neu.append(Y)
                        if len(G) > schranke:
                            return None
            rand = neu
        return G
    N = p * p - 1
    o = {M: ordn(M) for M in SL}
    for A in SL:
        if o[A] != (4 if p == 5 else 8):
            continue
        for Bm in SL:
            if o[Bm] != 3:
                continue
            G = erzeuge([A, Bm], N)
            if G is not None and len(G) == N and max(o[X] for X in G) < N // 2:
                return sorted(G)
    raise AssertionError('keine Untergruppe gefunden')


def matrix_ebene(p, G):
    return affin(*q_matrix(p, G))


def q_matrix(p, G):
    """Spreizmenge {0} + G (2x2-Matrizen ueber GF(p)), x = (x0, x1) -> x0 + p x1, x*m = G[m-1] x."""
    Q = p * p
    add = [[((a % p + b % p) % p) + p * ((a // p + b // p) % p) for b in range(Q)] for a in range(Q)]

    def app(M, x):
        x0, x1 = x % p, x // p
        return (M[0] * x0 + M[1] * x1) % p + p * ((M[2] * x0 + M[3] * x1) % p)
    I = (1, 0, 0, 1)
    G = [I] + [M for M in G if M != I]
    mul = [[0] + [app(M, x) for M in G] for x in range(Q)]
    pruefe_quasi(Q, add, mul, False)
    return Q, add, mul


def zwilling(q, a, b, c):
    """Verdrehter Koerper (Albert) ueber GF(q): x*m = x m - c x^a m^b (Exponenten a, b; c != x^(a-1) m^(b-1))."""
    F = GF(q)
    mul = [[F.sub[F.mul[x][m]][F.mul[c][F.mul[F.pw(x, a)][F.pw(m, b)]]] for m in range(q)] for x in range(q)]
    assert all(mul[x][m] != 0 for x in range(1, q) for m in range(1, q)), 'Nullteiler'
    pruefe_quasi(q, F.add, mul, False)
    pruefe_quasi(q, F.add, mul, True)
    return F, mul


def gen_andre27(k):
    return affin(*q_gandre27(k))


def q_gandre27(k):
    """Verallgemeinerte Andre-Ebene der Ordnung 27: x*m = x m (N(m) = m^13 = 1), x^(3^k) m (N(m) = -1)."""
    F = GF(27)
    mul = [[0 if m == 0 else (F.mul[x][m] if F.pw(m, 13) == 1 else F.mul[F.pw(x, 3 ** k)][m]) for m in range(27)]
           for x in range(27)]
    pruefe_quasi(27, F.add, mul, False)
    return 27, F.add, mul


def dickson81():
    return affin(*q_dickson81())


def q_dickson81():
    """Dickson-Halbkoerper GF(9)^2: (a,b) o (c,d) = (ac + j (bd)^3, ad + bc), j Nichtquadrat
    (wie staerke5_r_pn/dickson81.c); Element (a,b) -> a + 9 b."""
    F = GF(9)
    j = next(x for x in range(1, 9) if x not in F.sq)
    Q = 81
    add = [[F.add[a % 9][b % 9] + 9 * F.add[a // 9][b // 9] for b in range(Q)] for a in range(Q)]

    def m(x, y):
        a, b, c, d = x % 9, x // 9, y % 9, y // 9
        return F.add[F.mul[a][c]][F.mul[j][F.pw(F.mul[b][d], 3)]] + 9 * F.add[F.mul[a][d]][F.mul[b][c]]
    mul = [[m(x, y) for y in range(Q)] for x in range(Q)]
    assert all(mul[x][y] != 0 for x in range(1, Q) for y in range(1, Q))
    assert any(mul[mul[x][y]][z] != mul[x][mul[y][z]] for x in range(Q) for y in range(Q) for z in (9, 10))
    pruefe_quasi(Q, add, mul, False)
    pruefe_quasi(Q, add, mul, True)
    return Q, add, mul


def tw27():
    F, mul = zwilling(27, 3, 9, F_minus1())
    return affin(27, F.add, mul)


def F_minus1():
    return GF(27).neg[1]


# Aus staerke5_r_pn/ebenen.py uebernommen (Hughes-Ebene der Ordnung 9):
def fastkoerper(q):
    """Regulaerer Fastkoerper der Ordnung q^2: a o b = a b (b Quadrat oder 0), a^q b sonst."""
    F = GF(q * q)
    Q = q * q
    fr = [F.pw(a, q) for a in range(Q)]
    M = [[F.mul[a][b] if (b == 0 or b in F.sq) else F.mul[fr[a]][b] for b in range(Q)] for a in range(Q)]
    R = range(Q)
    assert all(M[M[a][b]][c] == M[a][M[b][c]] for a in R for b in R for c in R)
    assert all(M[F.add[a][b]][c] == F.add[M[a][c]][M[b][c]] for a in R for b in R for c in R)
    return F, M, fr


def hughes(q):
    """Hughes-Ebene der Ordnung q^2 ueber dem regulaeren Fastkoerper N.
    Punkte: (x,y,z) != 0 modulo Rechtsmultiplikation (x o k, y o k, z o k).
    Geraden: Bilder von L(t) = {x + t o y + z = 0} (t = 1 oder t ausserhalb GF(q)) unter der
    Singer-Gruppe einer Begleitmatrix ueber GF(q) (linksseitig angewandt)."""
    F, N, fr = fastkoerper(q)
    Q = q * q
    A = F.add
    kern = [a for a in range(Q) if fr[a] == a]
    rep, pts = {}, []
    for v in itertools.product(range(Q), repeat=3):
        if v == (0, 0, 0) or v in rep:
            continue
        i = len(pts)
        pts.append(v)
        for k in range(1, Q):
            rep[(N[v[0]][k], N[v[1]][k], N[v[2]][k])] = i
    n = Q * Q + Q + 1
    assert len(pts) == n
    ns = q * q + q + 1               # Ordnung des Singer-Zyklus auf PG(2,q)

    def app(X, v):
        return tuple(A[A[F.mul[X[i][0]][v[0]]][F.mul[X[i][1]][v[1]]]][F.mul[X[i][2]][v[2]]] for i in range(3))
    S = None
    for c0, c1, c2 in itertools.product(kern, repeat=3):
        if c0 == 0:
            continue
        X = [[0, 0, c0], [1, 0, c1], [0, 1, c2]]
        v = w = (1, 0, 0)
        o = 0
        while True:
            w = app(X, w)
            o += 1
            if rep[w] == rep[v]:
                break
        if o == ns:
            S = X
            break
    assert S is not None
    ts = [1] + [t for t in range(Q) if t not in kern]
    gs = set()
    for t in ts:
        cur = [v for v in pts if A[A[v[0]][N[t][v[1]]]][v[2]] == 0]
        assert len(cur) == Q + 1
        for _ in range(ns):
            gs.add(frozenset(rep[v] for v in cur))
            cur = [app(S, v) for v in cur]
    return sorted(sorted(g) for g in gs)


def gegen(Qam):
    """Gegen-Halbkoerper x o' m = m o x (die duale Ebene einer Halbkoerperebene)."""
    Q, add, mul = Qam
    m2 = [[mul[m][x] for m in range(Q)] for x in range(Q)]
    pruefe_quasi(Q, add, m2, False)
    return Q, add, m2


def q_zw(q, a, b, c):
    F, mul = zwilling(q, a, b, c)
    return q, F.add, mul


# Quasikoerper (x*m additiv in x): Translationsebene mit Ferngerade (Ausgangspunkt fuer koord.py)
QUASI = {
    'pg9': lambda: q_pg(9), 'pg11': lambda: q_pg(11), 'pg13': lambda: q_pg(13), 'pg17': lambda: q_pg(17),
    'pg19': lambda: q_pg(19), 'pg23': lambda: q_pg(23), 'pg25': lambda: q_pg(25), 'pg27': lambda: q_pg(27),
    'pg49': lambda: q_pg(49), 'pg81': lambda: q_pg(81),
    'hall9': lambda: q_andre(3, [0]),
    'hall25': lambda: q_andre(5, [0]), 'nf25': lambda: q_andre(5, [0, 2]), 'andre25': lambda: q_andre(5, [0, 1]),
    'anf25': lambda: q_matrix(5, ausnahme_fastkoerper(5)),
    'tw27': lambda: q_zw(27, 3, 9, F_minus1()), 'tw27op': lambda: gegen(q_zw(27, 3, 9, F_minus1())),
    'gandre27a': lambda: q_gandre27(1), 'gandre27b': lambda: q_gandre27(2),
    'hall49': lambda: q_andre(7, [0]), 'nf49': lambda: q_andre(7, [0, 2, 4]),
    'andre49a': lambda: q_andre(7, [0, 1]), 'andre49b': lambda: q_andre(7, [0, 3]),
    'andre49c': lambda: q_andre(7, [0, 1, 2]),
    'anf49': lambda: q_matrix(7, ausnahme_fastkoerper(7)),
    'dickson81': q_dickson81, 'dickson81op': lambda: gegen(q_dickson81()),
}


BAU = {
    'hughes9': (lambda: hughes(3), 9),
    'pg9': (lambda: pg(9), 9), 'pg25': (lambda: pg(25), 25), 'pg27': (lambda: pg(27), 27),
    'pg49': (lambda: pg(49), 49),
    'hall9': (lambda: andre(3, [0]), 9),
    'hall25': (lambda: andre(5, [0]), 25), 'nf25': (lambda: andre(5, [0, 2]), 25),
    'andre25': (lambda: andre(5, [0, 1]), 25),
    'anf25': (lambda: matrix_ebene(5, ausnahme_fastkoerper(5)), 25),
    'tw27': (tw27, 27),
    'tw27b': (lambda: affin(27, GF(27).add, zwilling(27, 9, 3, F_minus1())[1]), 27),
    'gandre27a': (lambda: gen_andre27(1), 27), 'gandre27b': (lambda: gen_andre27(2), 27),
    'hall49': (lambda: andre(7, [0]), 49), 'nf49': (lambda: andre(7, [0, 2, 4]), 49),
    'andre49a': (lambda: andre(7, [0, 1]), 49), 'andre49b': (lambda: andre(7, [0, 3]), 49),
    'andre49c': (lambda: andre(7, [0, 1, 2]), 49),
    'anf49': (lambda: matrix_ebene(7, ausnahme_fastkoerper(7)), 49),
    'dickson81': (dickson81, 81),
}


def ebene(name):
    if name.startswith('pg') and name[2:].isdigit() and name not in BAU:
        q = int(name[2:])
        g = pg(q)
        axiome(g, q)
        return g, q
    if name.endswith('d') and name[:-1] in BAU:
        g, q = ebene(name[:-1])
        g = dual(g)
        axiome(g, q)
        return g, q
    f, q = BAU[name]
    g = f()
    axiome(g, q)
    return g, q


if __name__ == '__main__':
    name, pfad = sys.argv[1], sys.argv[2]
    g, q = ebene(name)
    with open(pfad, 'w') as f:
        f.write('%d %d\n' % (len(g), q))
        for L in g:
            f.write(' '.join(map(str, L)) + '\n')
