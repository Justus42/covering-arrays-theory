#!/usr/bin/env python3
"""Projektive Ebenen fuer STAERKE5-OHNE-E (nur Standardbibliothek, eigene Bauten).

Ebenen (Name -> Bau):
  pg9, pg25, pg27   PG(2,q), homogene Koordinaten
  hall9             Translationsebene des regulaeren Fastkoerpers der Ordnung 9 (= Hall-Ebene)
  hughes9, hughes25 Hughes-Ebenen (Fastkoerper-Koordinaten, Singer-Zyklus)
  nf25              Translationsebene des regulaeren Fastkoerpers der Ordnung 25
  tw27              Halbkoerper-Ebene zum verallgemeinerten getwisteten Koerper x*m = x m + x^3 m^9 ueber GF(27)
  <name>d           duale Ebene

Format einer Ebene: Liste von Geraden, jede eine sortierte Liste von q+1 Punktnummern.
Jede Ebene wird vollstaendig auf die Axiome geprueft (axiome()).
"""
import itertools
import random

# ------------------------------------------------------------------ Koerper

class GF:
    """GF(p^n) als Zahlen 0..q-1 (Ziffern zur Basis p = Koeffizienten), Tabellen."""

    def __init__(self, p, n, mod):
        # mod: Koeffizienten c_0..c_{n-1} mit x^n = sum c_i x^i
        self.p, self.n, self.q = p, n, p ** n
        q = self.q

        def dig(a):
            return [(a // p ** i) % p for i in range(n)]

        def num(d):
            return sum((d[i] % p) * p ** i for i in range(n))

        def mul(a, b):
            da, db = dig(a), dig(b)
            r = [0] * (2 * n - 1)
            for i in range(n):
                for j in range(n):
                    r[i + j] += da[i] * db[j]
            for k in range(2 * n - 2, n - 1, -1):
                c = r[k]
                r[k] = 0
                for i in range(n):
                    r[k - n + i] += c * mod[i]
            return num(r[:n])

        self.add = [[num([x + y for x, y in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
        self.mul = [[mul(a, b) for b in range(q)] for a in range(q)]
        self.neg = [num([-x for x in dig(a)]) for a in range(q)]
        self.inv = [None] + [next(b for b in range(1, q) if self.mul[a][b] == 1) for a in range(1, q)]
        R = range(q)
        A, M = self.add, self.mul
        assert all(M[a][b] == M[b][a] for a in R for b in R)
        assert all(M[M[a][b]][c] == M[a][M[b][c]] for a in R for b in R for c in R)
        assert all(M[a][A[b][c]] == A[M[a][b]][M[a][c]] for a in R for b in R for c in R)
        self.sq = set(M[a][a] for a in range(1, q))

    def pw(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r


def gf(q):
    if q == 3:
        return GF(3, 1, [0])
    if q == 5:
        return GF(5, 1, [0])
    if q == 7:
        return GF(7, 1, [0])
    if q == 9:
        return GF(3, 2, [2, 0])          # i^2 = -1
    if q == 25:
        return GF(5, 2, [2, 0])          # w^2 = 2
    if q == 27:
        return GF(3, 3, [1, 1, 0])       # t^3 = t + 1
    raise ValueError(q)

# ------------------------------------------------------------------ Hilfen


def normalisiere(geraden):
    return sorted(sorted(g) for g in geraden)


def axiome(geraden, q):
    """Vollstaendiger Test: q^2+q+1 Geraden mit q+1 Punkten, jedes Punktpaar auf genau einer Geraden."""
    n = q * q + q + 1
    assert len(geraden) == n, (len(geraden), n)
    seen = bytearray(n * n)
    for g in geraden:
        assert len(g) == q + 1 and len(set(g)) == q + 1
        for a in g:
            assert 0 <= a < n
            for b in g:
                if a != b:
                    assert not seen[a * n + b], "Punktpaar auf zwei Geraden"
                    seen[a * n + b] = 1
    assert sum(seen) == n * (n - 1)
    return True


def dual(geraden):
    n = len(geraden)
    durch = [[] for _ in range(n)]
    for L, g in enumerate(geraden):
        for p in g:
            durch[p].append(L)
    return [sorted(d) for d in durch]       # Gerade p der dualen Ebene = Geraden durch p


def desargues_verletzungen(geraden, q, versuche, seed):
    """Zaehlt Verletzungen des Satzes von Desargues unter zufaelligen perspektiven Dreieckspaaren."""
    n = q * q + q + 1
    lin = {}
    for L, g in enumerate(geraden):
        for a in g:
            for b in g:
                if a != b:
                    lin[(a, b)] = L
    gs = [set(g) for g in geraden]

    def schnitt(L, M):
        return next(iter(gs[L] & gs[M]))
    rng = random.Random(seed)
    verl = tests = 0
    while tests < versuche:
        z = rng.randrange(n)
        durch = [L for L in range(n) if z in gs[L]]
        l1, l2, l3 = rng.sample(durch, 3)
        try:
            a1, a2 = rng.sample([p for p in geraden[l1] if p != z], 2)
            b1, b2 = rng.sample([p for p in geraden[l2] if p != z], 2)
            c1, c2 = rng.sample([p for p in geraden[l3] if p != z], 2)
        except ValueError:
            continue
        p = schnitt(lin[(a1, b1)], lin[(a2, b2)])
        r = schnitt(lin[(a1, c1)], lin[(a2, c2)])
        s = schnitt(lin[(b1, c1)], lin[(b2, c2)])
        if len({p, r, s}) < 3:
            continue
        tests += 1
        if lin[(p, r)] != lin[(p, s)]:
            verl += 1
    return verl

# ------------------------------------------------------------------ PG(2,q)


def pg(q):
    F = gf(q)
    pts = []
    for x in range(q):
        for y in range(q):
            pts.append((x, y, 1))
    for x in range(q):
        pts.append((x, 1, 0))
    pts.append((1, 0, 0))
    idx = {p: i for i, p in enumerate(pts)}
    geraden = []
    for (a, b, c) in pts:                   # Gerade a x + b y + c z = 0
        g = [idx[p] for p in pts
             if F.add[F.add[F.mul[a][p[0]]][F.mul[b][p[1]]]][F.mul[c][p[2]]] == 0]
        geraden.append(g)
    return normalisiere(geraden)

# ------------------------------------------------------------------ Fastkoerper, Halbkoerper


class Fastkoerper:
    """Regulaerer Fastkoerper der Ordnung q^2: a o b = a b (b Quadrat), a^q b sonst.
    Rechtsdistributiv: (a + a') o b = a o b + a' o b.  Zentrum/Kern GF(q)."""

    def __init__(self, q):
        self.q = q
        self.F = F = gf(q * q)
        Q = q * q
        frob = [F.pw(a, q) for a in range(Q)]
        self.frob = frob
        self.mul = [[(F.mul[a][b] if (b == 0 or b in F.sq) else F.mul[frob[a]][b]) for b in range(Q)]
                    for a in range(Q)]
        M, A = self.mul, F.add
        R = range(Q)
        assert all(M[M[a][b]][c] == M[a][M[b][c]] for a in R for b in R for c in R)
        assert all(M[A[a][b]][c] == A[M[a][c]][M[b][c]] for a in R for b in R for c in R)
        self.inv = [None] + [next(b for b in range(1, Q) if M[b][a] == 1) for a in range(1, Q)]
        assert all(M[a][self.inv[a]] == 1 for a in range(1, Q))
        # Kern: Elemente von GF(q)
        self.kern = [a for a in R if frob[a] == a]
        assert len(self.kern) == q
        assert all(M[k][a] == F.mul[k][a] and M[a][k] == F.mul[a][k] for k in self.kern for a in R)


def translationsebene(Q, add, mulxm):
    """Translationsebene zur Faserung {(x, x*m)} (m beliebig) und {(0, y)}.
    Punkte: (x, y) -> x + Q y; Fernpunkt (m) -> Q^2 + m; (unendlich) -> Q^2 + Q.
    Geraden: y = x*m + b; x = c; Ferngerade."""
    geraden = []
    for m in range(Q):
        for b in range(Q):
            geraden.append([x + Q * add[mulxm[x][m]][b] for x in range(Q)] + [Q * Q + m])
    for c in range(Q):
        geraden.append([c + Q * y for y in range(Q)] + [Q * Q + Q])
    geraden.append([Q * Q + m for m in range(Q + 1)])
    return normalisiere(geraden)


def hughes(q):
    """Hughes-Ebene der Ordnung q^2 (q = 3, 5).  Punkte: Klassen (x, y, z) ~ (x k, y k, z k).
    Geraden: Bilder von L_t: x + t o y + z = 0 (t = 1 oder t nicht in GF(q)) unter einem Singer-Zyklus."""
    N = Fastkoerper(q)
    Q = q * q
    F = N.F
    A, M = F.add, N.mul
    rep = {}
    pts = []
    for v in itertools.product(range(Q), repeat=3):
        if v == (0, 0, 0) or v in rep:
            continue
        i = len(pts)
        pts.append(v)
        for k in range(1, Q):
            rep[(M[v[0]][k], M[v[1]][k], M[v[2]][k])] = i
    assert len(pts) == Q * Q + Q + 1
    # Singer-Matrix ueber GF(q): Begleitmatrix eines primitiven kubischen Polynoms
    kern = N.kern
    n = q * q + q + 1

    def matmul(X, Y):
        return [[A[A[F.mul[X[i][0]][Y[0][j]]][F.mul[X[i][1]][Y[1][j]]]][F.mul[X[i][2]][Y[2][j]]]
                 for j in range(3)] for i in range(3)]

    def apply(X, v):
        return tuple(A[A[F.mul[X[i][0]][v[0]]][F.mul[X[i][1]][v[1]]]][F.mul[X[i][2]][v[2]]] for i in range(3))
    S = None
    for c0, c1, c2 in itertools.product(kern, repeat=3):
        if c0 == 0:
            continue
        X = [[0, 0, c0], [1, 0, c1], [0, 1, c2]]
        # Ordnung auf den Punkten des Unterraums GF(q)^3 muss n sein
        v = (1, 0, 0)
        w = v
        o = 0
        while True:
            w = apply(X, w)
            o += 1
            if rep[w] == rep[v]:
                break
        if o == n:
            S = X
            break
    assert S is not None
    ts = [1] + [t for t in range(Q) if t not in kern]
    geraden = set()
    for t in ts:
        g = frozenset(i for i, v in enumerate(pts) if A[A[v[0]][M[t][v[1]]]][v[2]] == 0)
        assert len(g) == Q + 1
        cur = [pts[i] for i in g]
        for _ in range(n):
            geraden.add(frozenset(rep[v] for v in cur))
            cur = [apply(S, v) for v in cur]
    info = dict(N=N, pts=pts, rep=rep, apply=apply, S=S)
    return normalisiere(geraden), info


def nahfeldebene(q):
    N = Fastkoerper(q)
    return translationsebene(q * q, N.F.add, N.mul)


def twist27():
    F = gf(27)
    mul = [[F.add[F.mul[x][m]][F.mul[F.pw(x, 3)][F.pw(m, 9)]] for m in range(27)] for x in range(27)]
    # Praehalbkoerper: x*m = 0 nur fuer x = 0 oder m = 0; additiv in beiden Argumenten
    assert all(mul[x][m] != 0 for x in range(1, 27) for m in range(1, 27))
    R = range(27)
    assert all(mul[F.add[x][y]][m] == F.add[mul[x][m]][mul[y][m]] for x in R for y in R for m in R)
    assert all(mul[x][F.add[m][k]] == F.add[mul[x][m]][mul[x][k]] for x in R for m in R for k in R)
    return translationsebene(27, F.add, mul), F, mul


def ebene(name):
    """Liefert (Geraden, q)."""
    if name.endswith('d') and name[:-1] in BAU:
        g, q = ebene(name[:-1])
        g = dual(g)
        axiome(g, q)
        return g, q
    g, q = BAU[name]()
    axiome(g, q)
    return g, q


BAU = {
    'pg5': lambda: (pg(5), 5),
    'pg7': lambda: (pg(7), 7),
    'pg9': lambda: (pg(9), 9),
    'pg25': lambda: (pg(25), 25),
    'pg27': lambda: (pg(27), 27),
    'hall9': lambda: (nahfeldebene(3), 9),
    'hughes9': lambda: (hughes(3)[0], 9),
    'hughes25': lambda: (hughes(5)[0], 25),
    'nf25': lambda: (nahfeldebene(5), 25),
    'tw27': lambda: (twist27()[0], 27),
}


def schreibe(geraden, q, pfad):
    with open(pfad, 'w') as f:
        f.write('%d %d\n' % (len(geraden), q + 1))
        for g in geraden:
            f.write(' '.join(map(str, g)) + '\n')


if __name__ == '__main__':
    import sys
    for name in sys.argv[1:]:
        g, q = ebene(name)
        v = desargues_verletzungen(g, q, 300, 1)
        print('%-9s q=%d Axiome ok, Desargues-Verletzungen %d/300' % (name, q, v))
