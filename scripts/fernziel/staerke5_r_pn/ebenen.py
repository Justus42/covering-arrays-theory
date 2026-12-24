#!/usr/bin/env python3
"""ebenen.py -- projektive Ebenen fuer STAERKE5-R-PN (eigener Bau, nur Standardbibliothek).

Aufruf:  python3 ebenen.py <name> <datei>     schreibt die Ebene als Geradenliste
Namen:   pg5 pg7 pg8 pg9 pg11 pg13 pg25 pg27  PG(2,q) ueber GF(q)
         hall9    Translationsebene des regulaeren Fastkoerpers der Ordnung 9 (Hall-Ebene)
         hughes9  Hughes-Ebene der Ordnung 9 (Fastkoerper-Koordinaten, Singer-Zyklus)
         nf25     Translationsebene des regulaeren Fastkoerpers der Ordnung 25
         tw27     Halbkoerper-Ebene x*m = x m + x^3 m^9 ueber GF(27)
         <name>d  duale Ebene
Dateiformat: erste Zeile "n q", dann n Zeilen mit je q+1 Punktnummern (0..n-1).
Bei affinen Bauten: Punkt (x,y) -> x + q*y, Fernpunkt (m) -> q^2 + m, (unendlich) -> q^2 + q;
Geraden y = x*m + t (Nummer q*m + t), x = c (Nummer q^2 + c), Ferngerade (Nummer q^2 + q).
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


def affin(Q, add, mulxm):
    """Ebene mit Geraden y = x*m + t, x = c, Ferngerade (Reihenfolge wie im Kopf beschrieben)."""
    g = []
    for m in range(Q):
        for t in range(Q):
            g.append(sorted([x + Q * add[mulxm[x][m]][t] for x in range(Q)] + [Q * Q + m]))
    for c in range(Q):
        g.append(sorted([c + Q * y for y in range(Q)] + [Q * Q + Q]))
    g.append(list(range(Q * Q, Q * Q + Q + 1)))
    return g


def pg(q):
    F = GF(q)
    return affin(q, F.add, F.mul)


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


def nahfeld(q):
    F, M, _ = fastkoerper(q)
    return affin(q * q, F.add, M)


def tw27():
    F = GF(27)
    mul = [[F.add[F.mul[x][m]][F.mul[F.pw(x, 3)][F.pw(m, 9)]] for m in range(27)] for x in range(27)]
    assert all(mul[x][m] != 0 for x in range(1, 27) for m in range(1, 27))
    return affin(27, F.add, mul)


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


BAU = {
    'pg5': (lambda: pg(5), 5), 'pg7': (lambda: pg(7), 7), 'pg8': (lambda: pg(8), 8),
    'pg9': (lambda: pg(9), 9), 'pg11': (lambda: pg(11), 11), 'pg13': (lambda: pg(13), 13),
    'pg25': (lambda: pg(25), 25), 'pg27': (lambda: pg(27), 27),
    'hall9': (lambda: nahfeld(3), 9), 'hughes9': (lambda: hughes(3), 9),
    'nf25': (lambda: nahfeld(5), 25), 'tw27': (tw27, 27),
}


def ebene(name):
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
