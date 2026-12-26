"""Endliche Koerper GF(q) und die projektive Ebene PG(2, q), nur Standardbibliothek.

Elemente von GF(q) sind ganze Zahlen 0..q-1. Bei q = p (Primzahl) ist das die
Restklasse; bei q = p^h die Koeffizientenfolge zur Basis p eines Polynoms vom
Grad < h, reduziert mit einem festen irreduziblen Polynom (Tabelle IRRED).
"""

IRRED = {  # Koeffizienten (niedrigster Grad zuerst) eines normierten irreduziblen Polynoms
    4: (2, [1, 1, 1]),            # x^2 + x + 1
    8: (2, [1, 1, 0, 1]),         # x^3 + x + 1
    9: (3, [1, 0, 1]),            # x^2 + 1  (irreduzibel ueber F_3)
    16: (2, [1, 1, 0, 0, 1]),     # x^4 + x + 1
    25: (5, [2, 0, 1]),           # x^2 + 2  (2 ist kein Quadrat mod 5)
    27: (3, [1, 2, 0, 1]),        # x^3 + 2x + 1
    32: (2, [1, 0, 1, 0, 0, 1]),  # x^5 + x^2 + 1
    49: (7, [1, 0, 1]),           # x^2 + 1  (-1 ist kein Quadrat mod 7)
}


def is_prime(n):
    if n < 2:
        return False
    i = 2
    while i * i <= n:
        if n % i == 0:
            return False
        i += 1
    return True


class GF:
    def __init__(self, q):
        self.q = q
        if is_prime(q):
            self.p, self.h = q, 1
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        elif q in IRRED:
            p, poly = IRRED[q]
            h = len(poly) - 1
            self.p, self.h = p, h

            def to_vec(a):
                return [(a // p ** i) % p for i in range(h)]

            def to_int(v):
                return sum(c * p ** i for i, c in enumerate(v))

            def pmul(a, b):
                va, vb = to_vec(a), to_vec(b)
                prod = [0] * (2 * h - 1)
                for i, x in enumerate(va):
                    for j, y in enumerate(vb):
                        prod[i + j] = (prod[i + j] + x * y) % p
                for d in range(2 * h - 2, h - 1, -1):  # Reduktion mit dem normierten poly
                    c = prod[d]
                    if c:
                        for i in range(h + 1):
                            prod[d - h + i] = (prod[d - h + i] - c * poly[i]) % p
                return to_int(prod[:h])

            self.add = [[to_int([(x + y) % p for x, y in zip(to_vec(a), to_vec(b))])
                         for b in range(q)] for a in range(q)]
            self.mul = [[pmul(a, b) for b in range(q)] for a in range(q)]
        else:
            raise ValueError("q = %d nicht unterstuetzt" % q)
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        # Selbsttest der Koerperaxiome (Assoziativitaet stichprobenfrei fuer kleine q)
        for a in range(q):
            for b in range(q):
                assert self.add[a][b] == self.add[b][a] and self.mul[a][b] == self.mul[b][a]
        for a in range(1, q):
            assert self.mul[a][self.inv[a]] == 1
        if q <= 16:
            for a in range(q):
                for b in range(q):
                    for c in range(q):
                        assert self.mul[a][self.add[b][c]] == self.add[self.mul[a][b]][self.mul[a][c]]
                        assert self.mul[self.mul[a][b]][c] == self.mul[a][self.mul[b][c]]
        self.squares = sorted({self.mul[a][a] for a in range(1, q)})

    def pw(self, x, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][x]
        return r

    def dot(self, u, v):
        s = 0
        for a, b in zip(u, v):
            s = self.add[s][self.mul[a][b]]
        return s

    def vsub(self, u, v):
        return tuple(self.sub[a][b] for a, b in zip(u, v))

    def vadd(self, u, v):
        return tuple(self.add[a][b] for a, b in zip(u, v))

    def smul(self, c, u):
        return tuple(self.mul[c][a] for a in u)

    def normalize(self, u):
        """Projektiver Repraesentant: erste von 0 verschiedene Koordinate = 1."""
        for a in u:
            if a:
                return self.smul(self.inv[a], u)
        return None


class PG2:
    """Projektive Ebene PG(2, q): Punkte und Geraden als normierte Tripel."""

    def __init__(self, F):
        self.F = F
        q = F.q
        pts = []
        for a in range(q):
            for b in range(q):
                pts.append((1, a, b))
        for b in range(q):
            pts.append((0, 1, b))
        pts.append((0, 0, 1))
        self.points = pts
        self.index = {p: i for i, p in enumerate(pts)}
        self.lines = pts  # dual: Gerade [l] = {x : l . x = 0}
        self.on = [[j for j, x in enumerate(pts) if F.dot(l, x) == 0] for l in self.lines]
        self.through = [[] for _ in pts]
        for li, pl in enumerate(self.on):
            for j in pl:
                self.through[j].append(li)

    def pidx(self, u):
        return self.index[self.F.normalize(u)]

    def join(self, i, j):
        """Index der Geraden durch die Punkte i != j."""
        a = set(self.through[i]) & set(self.through[j])
        assert len(a) == 1
        return a.pop()


if __name__ == "__main__":
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27):
        F = GF(q)
        P = PG2(F) if q <= 16 else None
        if P:
            assert len(P.points) == q * q + q + 1
            assert all(len(l) == q + 1 for l in P.on)
            assert all(len(t) == q + 1 for t in P.through)
        print("GF(%d) ok%s" % (q, ", PG(2,%d) ok" % q if P else ""))
