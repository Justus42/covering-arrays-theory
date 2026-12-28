"""Gegenlese Opus zu STAERKE5_NACHBAR_STRUKTUR_DOT §1 (eigener Code, Standardbibliothek).

Teil A (§1.1, ZB): echte DD-Auswahlen (Zeugen der Groesse 10 und 12 auf Royle 885,
  Markierung (oo,0); Eingabe als Daten, DD hier selbst per 6x6-Rang geprueft).
  Fuer jedes u != 0: K(u) Bogen, keine Sekante aus Pi0/Pi1, K(u) cap Pi_j = {V},
  Tangentenzahl in Pi0 und Pi1 = |K| + p. Dazu Stichprobe der Uebersetzung
  "Rang6 < 6  <=>  es gibt u mit drei konkurrenten L_m(u)" auf Zufallsdreiern.
Teil B (§1.2): Zufallskegelschnitte durch V in PG(2,49): nicht ueber beiden
  Teilebenen definiert, |C cap Pi| <= 4, <= 4 Pi-Tangenten, 2S+T-Identitaet.
Teil C (§1.3/§1.4): zyklischer Bogen in PG(2,p^2), p = 5, 7: Bogen, Tangenten =
  Normkegelschnittbeschreibung, Tangenten je Baer-Teilebene (Zufall und alle
  Teilebenen c*L), hermitescher Veronese-Rang.
"""
import random
import sys
from itertools import combinations

# ---------------------------------------------------------------- Teil A
P = 7
N = 3  # theta^2 = 3, Nichtquadrat mod 7; mu = 1/N = 5


def fmul(x, y):  # F_49 = F_7(theta), Paare (a,b) = a + b theta
    return ((x[0] * y[0] + N * x[1] * y[1]) % P, (x[0] * y[1] + x[1] * y[0]) % P)


def fadd(x, y):
    return ((x[0] + y[0]) % P, (x[1] + y[1]) % P)


def fsub(x, y):
    return ((x[0] - y[0]) % P, (x[1] - y[1]) % P)


def finv(x):
    for a in range(P):
        for b in range(P):
            if fmul(x, (a, b)) == (1, 0):
                return (a, b)
    raise ZeroDivisionError


def dec(k):
    a = []
    for _ in range(4):
        a.append(k % 7)
        k //= 7
    return a[::-1]  # [m00, m01, m10, m11]


def rank7(rows):
    rows = [list(r) for r in rows]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % P), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        z = pow(rows[r][c], P - 2, P)
        rows[r] = [v * z % P for v in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % P:
                f = rows[i][c]
                rows[i] = [(a - f * b) % P for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def mm(A, B):
    return [(A[0] * B[0] + A[1] * B[2]) % P, (A[0] * B[1] + A[1] * B[3]) % P,
            (A[2] * B[0] + A[3] * B[2]) % P, (A[2] * B[1] + A[3] * B[3]) % P]


def rank6(trip):
    """trip = [(D, A)] x 3; Gleichungen x D + y - u B = 0, B = A D (Zeilenvektoren)."""
    cols = []
    for D, A in trip:
        B = mm(A, D)
        for j in range(2):
            col = [D[0 * 2 + j], D[1 * 2 + j], 1 if j == 0 else 0, 1 if j == 1 else 0,
                   -B[0 * 2 + j] % P, -B[1 * 2 + j] % P]
            cols.append(col)
    return rank7(cols)


def slope(D):
    """m = a + b theta aus D = 1/(bN) [[a, a^2-b^2 N], [-1, -a]] (Dot §1.1)."""
    b = (-pow(N * D[2], P - 2, P)) % P
    a = D[0] * b * N % P
    assert D[1] == (a * a - b * b * N) * pow(b * N, P - 2, P) % P
    assert D[3] == (-D[0]) % P
    return (a, b)


def lines_u(sel, u):
    pts = []
    for D, A in sel:
        m = slope(D)
        X = (u[0] * A[0] + u[1] * A[2]) % P
        Y = (u[0] * A[1] + u[1] * A[3]) % P
        c = fsub((Y, 0), fmul(m, (X, 0)))
        # Probe: L_m(u) geht durch theta*(X',Y') mit (X',Y') = (X,Y) D
        Xp = (X * D[0] + Y * D[2]) % P
        Yp = (X * D[1] + Y * D[3]) % P
        th = (0, 1)
        assert fmul(th, (Yp, 0)) == fadd(fmul(m, fmul(th, (Xp, 0))), c)
        pts.append((m, c, (1, 0)))
    return pts


def det3(a, b, c):
    def d2(x, y, z, w):
        return fsub(fmul(x, w), fmul(y, z))
    t1 = fmul(a[0], d2(b[1], b[2], c[1], c[2]))
    t2 = fmul(a[1], d2(b[0], b[2], c[0], c[2]))
    t3 = fmul(a[2], d2(b[0], b[1], c[0], c[1]))
    return fadd(fsub(t1, t2), t3)


def pi_lines():
    """Linien von PG(2,7) als Koeffizienten (al, be, ga) mod Skalar."""
    out = []
    for al in range(P):
        for be in range(P):
            for ga in range(P):
                v = (al, be, ga)
                if v == (0, 0, 0):
                    continue
                f = next(x for x in v if x)
                if f == 1:
                    out.append(v)
    assert len(out) == P * P + P + 1
    return out


PIL = pi_lines()
THINV = finv((0, 1))


def on_line(pt, ln, which):
    m, c, z = pt
    if which == 1:
        c = fmul(c, THINV)  # Pi1 = diag(1, theta, 1) Pi0
    s = fadd(fadd(fmul((ln[0], 0), m), fmul((ln[1], 0), c)), fmul((ln[2], 0), z))
    return s == (0, 0)


def in_pi(pt, which):
    m, c, z = pt
    if which == 1:
        c = fmul(c, THINV)
    v = [m, c, z]
    f = next(x for x in v if x != (0, 0))
    fi = finv(f)
    return all(fmul(x, fi)[1] == 0 for x in v)


def conj7(x):
    return (x[0], (-x[1]) % P)


def herm(pt):
    x = list(pt)
    row = [fmul(conj7(v), v)[0] for v in x]
    for i, j in ((0, 1), (0, 2), (1, 2)):
        row.extend(fmul(conj7(x[i]), x[j]))
    return row


def teil_a(witnesses, graph):
    print("Teil A: Zwei-Baer-Bogenlemma an echten DD-Auswahlen (Royle 885, Markierung (oo,0))")
    for name, wit in witnesses:
        sel = []
        for tok in wit.split():
            d, a = map(int, tok.split("/"))
            D, A = dec(d), dec(a)
            assert (D[0] + D[3]) % P == 0 and (D[0] * D[3] - D[1] * D[2]) % P == 2  # Spur 0, D^2 = 5 I
            assert tuple(A) in graph
            sel.append((D, A))
        ok = all(rank6(t) == 6 for t in combinations(sel, 3))
        V = ((0, 0), (1, 0), (0, 0))
        res = set()
        ranks = set()
        for u in [(x, y) for x in range(P) for y in range(P) if (x, y) != (0, 0)]:
            K = lines_u(sel, u) + [V]
            arc = all(det3(a, b, c) != (0, 0) for a, b, c in combinations(K, 3))
            info = []
            for w in (0, 1):
                inter = [pt for pt in K if in_pi(pt, w)]
                assert inter == [V]
                tang = sec = 0
                for ln in PIL:
                    k = sum(on_line(pt, ln, w) for pt in K)
                    tang += k == 1
                    sec += k >= 2
                info.append((tang, sec))
            res.add((arc, len(K), tuple(info)))
            ranks.add(rank7([herm(pt) for pt in K]))
        print(" ", name, "|M| =", len(sel), "DD (alle Dreier Rang 6):", ok,
              "| je u: (Bogen, |K|, ((Tangenten, Sekanten) in Pi0, Pi1)):", sorted(res))
        print("    hermitescher Veronese-Rang (9 Spalten) der Scheiben K(u):", sorted(ranks))
        assert res == {(True, len(sel) + 1, ((len(sel) + 1 + P, 0), (len(sel) + 1 + P, 0)))}
    # Uebersetzung DD <=> Bogen an Zufallsdreiern
    Ds = [dec(k) for k in range(2401)
          if (dec(k)[0] + dec(k)[3]) % P == 0 and (dec(k)[0] * dec(k)[3] - dec(k)[1] * dec(k)[2]) % P == 2]
    assert len(Ds) == 42
    rnd = random.Random(20261228)
    gl = sorted(graph)
    stat = {}
    for _ in range(3000):
        tr = rnd.sample(range(42), 3)
        ta = rnd.sample(range(len(gl)), 3)
        trip = [(Ds[i], list(gl[j])) for i, j in zip(tr, ta)]
        r6 = rank6(trip) == 6
        conc = False
        for u in [(x, y) for x in range(P) for y in range(P) if (x, y) != (0, 0)]:
            a, b, c = lines_u(trip, u)
            if det3(a, b, c) == (0, 0):
                conc = True
                break
        assert r6 != conc
        stat[r6] = stat.get(r6, 0) + 1
    print("  Zufallsdreier: Rang6 = 6 genau dann, wenn kein u drei konkurrente Geraden gibt:",
          "3000/3000, davon Rang 6:", stat.get(True, 0))
    print("  Labels: 42 spurfreie D mit D^2 = 5I <-> m in F_49 \\ F_7:",
          len({slope(D) for D in Ds}) == 42 and all(slope(D)[1] for D in Ds))


# ---------------------------------------------------------------- Teil B
def teil_b():
    print("Teil B: Kegelschnitte durch V=[0:1:0] in PG(2,49) gegen Pi0, Pi1")
    rnd = random.Random(7)
    pts = []
    for a in range(P):
        for b in range(P):
            m = (a, b)
            for a2 in range(P):
                for b2 in range(P):
                    pts.append((m, (a2, b2), (1, 0)))
    for a in range(P):
        for b in range(P):
            pts.append(((1, 0), (a, b), (0, 0)))
    pts.append(((0, 0), (1, 0), (0, 0)))
    assert len(pts) == 49 * 49 + 49 + 1
    stats = {}
    done = 0
    while done < 30:
        co = [(rnd.randrange(P), rnd.randrange(P)) for _ in range(5)]  # c*(al m + be z) + Q(m,z)
        al, be, q0, q1, q2 = co

        def F(pt):
            m, c, z = pt
            s = fmul(c, fadd(fmul(al, m), fmul(be, z)))
            s = fadd(s, fmul(q0, fmul(m, m)))
            s = fadd(s, fmul(q1, fmul(m, z)))
            return fadd(s, fmul(q2, fmul(z, z)))
        h = finv((2, 0))
        Mx = [[q0, fmul(al, h), fmul(q1, h)], [fmul(al, h), (0, 0), fmul(be, h)], [fmul(q1, h), fmul(be, h), q2]]
        if det3(*Mx) == (0, 0):
            continue  # ausgeartet
        C = [pt for pt in pts if F(pt) == (0, 0)]
        assert len(C) == 50
        row = []
        for w in (0, 1):
            inter = [pt for pt in C if in_pi(pt, w)]
            S = T = 0
            for ln in PIL:
                k = sum(on_line(pt, ln, w) for pt in C)
                S += k == 2
                T += k == 1
            assert 2 * S + T == 49 + 1 + P * len(inter)
            row.append((len(inter), T))
        # hoechstens eine der beiden Teilebenen mit (C cap Pi = p+1) i.e. ueber F_p definiert
        assert not (row[0][0] == P + 1 and row[1][0] == P + 1)
        for r in row:
            if r[0] != P + 1:
                assert r[0] <= 4 and r[1] <= 4
        key = tuple(row)
        stats[key] = stats.get(key, 0) + 1
        done += 1
    print("  30 nichtausgeartete Kegelschnitte; (|C cap Pi|, Pi-Tangenten) fuer (Pi0, Pi1):",
          sorted(stats.items()))


# ---------------------------------------------------------------- Teil C
class E6:
    """F_{p^6} als F_p[x]/(f), Elemente als Ganzzahl (Ziffern = Koeffizienten)."""

    def __init__(self, p):
        self.p = p
        self.n = p ** 6
        self.o = self.n - 1
        for f in self._polys():
            exp = self._try(f)
            if exp:
                break
        self.exp = exp
        self.log = [0] * self.n
        for k, v in enumerate(exp[:-1]):
            self.log[v] = k

    def _polys(self):
        p = self.p
        rnd = random.Random(p)
        while True:
            yield [rnd.randrange(p) for _ in range(6)]  # x^6 = sum c_i x^i

    def _try(self, f):
        p = self.p
        v = [1, 0, 0, 0, 0, 0]
        exp = []
        seen = set()
        for _ in range(self.o):
            k = sum(c * p ** i for i, c in enumerate(v))
            if k in seen or k == 0:
                return None
            seen.add(k)
            exp.append(k)
            top = v[5]
            v = [0] + v[:5]
            v = [(v[i] + top * f[i]) % p for i in range(6)]
        k = sum(c * p ** i for i, c in enumerate(v))
        if k != 1:
            return None
        return exp + [1]

    def add(self, a, b):
        p = self.p
        r = 0
        q = 1
        for _ in range(6):
            r += ((a % p + b % p) % p) * q
            a //= p
            b //= p
            q *= p
        return r

    def smul(self, s, a):  # Skalar aus F_p
        p = self.p
        r = 0
        q = 1
        for _ in range(6):
            r += (s * (a % p) % p) * q
            a //= p
            q *= p
        return r

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.exp[(self.log[a] + self.log[b]) % self.o]

    def pw(self, a, e):
        if a == 0:
            return 0
        return self.exp[self.log[a] * e % self.o]


def teil_c(p):
    E = E6(p)
    q = p * p
    o = E.o
    s = p ** 4 + p * p + 1          # |E*/F*|
    p3 = p ** 3
    one = 1

    def tr_EF(y):
        return E.add(E.add(y, E.pw(y, q)), E.pw(y, q * q))

    def norm(x):
        return E.pw(x, 1 + p3)

    def in_Fp(y):
        return y == 0 or E.log[y] % ((p ** 6 - 1) // (p - 1)) == 0

    # Punkte (Klassen k mod s) und Bogen
    Kc = sorted({k % s for k in range(o) if in_Fp(norm(E.exp[k]))})
    assert len(Kc) == q - p + 1
    # Inzidenzen: Gerade a = g^j, Punkt g^k: Tr_{E/F}(g^(j+k)) = 0
    zero_tr = [tr_EF(E.exp[k]) == 0 for k in range(o)]
    hist = {}
    tang = set()
    for j in range(s):
        k = sum(zero_tr[(j + c) % o] for c in Kc)
        hist[k] = hist.get(k, 0) + 1
        if k == 1:
            tang.add(j)
    assert max(hist) <= 2 and len(tang) == (p + 1) * len(Kc)
    # Normkegelschnitt: V = {b in L : Tr_{L/F_p} b = 0}
    L = [0] + [E.exp[k] for k in range(0, o, (p ** 6 - 1) // (p3 - 1))]
    assert len(L) == p3
    V = [b for b in L if E.add(E.add(b, E.pw(b, p)), E.pw(b, q)) == 0]
    assert len(V) == q
    tang2 = {(E.log[b] + p3 * c) % s for b in V if b for c in Kc}
    # Normklassen ueber F_p: [N(a)]_{F_p} in C_V
    fpcls = (p ** 6 - 1) // (p - 1)
    CV = {E.log[E.mul(b, b)] % fpcls for b in V if b}
    tang3 = {j for j in range(s) if E.log[norm(E.exp[j])] % fpcls in CV}
    print(f"Teil C, p = {p}: |K| = {len(Kc)}, Geraden nach Treffern {sorted(hist.items())},"
          f" Tangenten {len(tang)}; = {{[b xbar]}}: {tang == tang2}; = {{[a]: [N(a)] in C_V}}: {tang == tang3}")
    # Baer-Teilebenen der dualen Ebene: W = F_p-Spann von w1,w2,w3 (F-Basis)
    trip = [(a, b, c) for a in range(p) for b in range(p) for c in range(p)
            if (a, b, c) != (0, 0, 0) and next(x for x in (a, b, c) if x) == 1]

    def baer(ws):
        cls = []
        for a, b, c in trip:
            w = E.add(E.add(E.smul(a, ws[0]), E.smul(b, ws[1])), E.smul(c, ws[2]))
            if w == 0:
                return None
            cls.append(E.log[w] % s)
        if len(set(cls)) != len(trip):
            return None  # F-linear abhaengig: keine Baer-Teilebene
        return cls
    rnd = random.Random(1000 + p)
    vals = []
    rejected = 0
    while len(vals) < 300:
        ws = [rnd.randrange(1, E.n) for _ in range(3)]
        cls = baer(ws)
        if cls is None:
            rejected += 1
            continue
        vals.append(sum(c in tang for c in cls))
    # alle Teilebenen c*L
    alpha = next(x for x in L if x not in (0, 1) and E.log[x] % fpcls != 0)
    basis = [1, alpha, E.mul(alpha, alpha)]
    assert baer(basis) is not None
    cl = []
    for j in range(s):
        c = E.exp[j]
        cl.append(sum(x in tang for x in baer([E.mul(c, w) for w in basis])))
    print(f"  Tangenten je Baer-Teilebene: 300 zufaellige: min {min(vals)} max {max(vals)};"
          f" alle {s} Teilebenen c*L: min {min(cl)} max {max(cl)}; Schranke N4: 4p+1 = {4 * p + 1};"
          f" verworfen (abhaengig): {rejected}")
    assert max(vals) <= 4 * p + 1 and max(cl) <= 4 * p + 1
    # hermitescher Veronese-Rang: F-Koordinaten bzgl. Basis 1, x, x^2 (x = g)
    # Loese z = f1 + f2 g + f3 g^2, f_i in F = {0} u {g^(k s)}
    Fel = [0] + [E.exp[k * s % o] for k in range(q - 1)]
    coord = {}
    g = E.exp[1]
    g2 = E.exp[2]
    for f1 in Fel:
        for f2 in Fel:
            t = E.add(f1, E.mul(f2, g))
            for f3 in Fel:
                coord[E.add(t, E.mul(f3, g2))] = (f1, f2, f3)
    assert len(coord) == E.n
    # F_p-Koordinaten eines F-Elements: Basis 1, phi
    phi = Fel[2]
    fcoord = {}
    for a in range(p):
        for b in range(p):
            fcoord[E.add(E.smul(a, 1), E.smul(b, phi))] = (a, b)

    def conj(f):  # Konjugation von F: f^p
        return E.pw(f, p)

    def fpv(f):
        return fcoord[f]

    def ver(x):
        c = coord[x]
        row = []
        for i in range(3):
            row.append(fpv(E.mul(conj(c[i]), c[i]))[0])
        for i, j in ((0, 1), (0, 2), (1, 2)):
            row.extend(fpv(E.mul(conj(c[i]), c[j])))
        return row

    def rankp(rows):
        rows = [list(r) for r in rows]
        r = 0
        for col in range(9):
            piv = next((i for i in range(r, len(rows)) if rows[i][col] % p), None)
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            z = pow(rows[r][col], p - 2, p)
            rows[r] = [v * z % p for v in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col] % p:
                    f = rows[i][col]
                    rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
            r += 1
        return r
    rk = rankp([ver(E.exp[k]) for k in Kc])
    outside = next(k for k in range(s) if k not in Kc)
    rk2 = rankp([ver(E.exp[k]) for k in Kc] + [ver(E.exp[outside])])
    print(f"  hermitescher Veronese-Rang: K {rk}, K + ein Aussenpunkt {rk2}")
    assert rk == 7 and rk2 == 8


if __name__ == "__main__":
    graph_file, wfile = sys.argv[1], sys.argv[2]
    graph = set()
    for line in open(graph_file):
        graph.add(tuple(int(x) for x in line.split()))
    assert len(graph) == 48
    wits = []
    for line in open(wfile):
        if line.strip() and not line.startswith("#"):
            name, w = line.split(":", 1)
            wits.append((name.strip(), w.strip()))
    teil_a(wits, graph)
    teil_b()
    teil_c(5)
    teil_c(7)
