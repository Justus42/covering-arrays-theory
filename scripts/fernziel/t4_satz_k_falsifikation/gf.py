"""Endliche Koerper GF(q) fuer kleine q, Elemente als ganze Zahlen 0..q-1.

Darstellung: Polynombasis ueber GF(p), Element = sum c_i p^i, Reduktion mit einem
fest gewaehlten irreduziblen Polynom (Irreduzibilitaet wird beim Aufbau geprueft:
die Multiplikationstabelle muss eine Gruppe auf GF(q)^* ergeben).
"""

IRRED = {  # q: (p, n, Koeffizienten des normierten Minimalpolynoms, niedrigster zuerst, ohne Leitterm)
    4: (2, 2, [1, 1]),        # x^2 + x + 1
    8: (2, 3, [1, 1, 0]),     # x^3 + x + 1
    9: (3, 2, [1, 2]),        # x^2 + 2x + 1? wird geprueft; Ersatz unten
    16: (2, 4, [1, 1, 0, 0]),  # x^4 + x + 1
    25: (5, 2, [2, 1]),       # x^2 + x + 2
    27: (3, 3, [1, 2, 0]),    # x^3 + 2x + 1
}


def _factor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            n, r = 0, q
            while r % p == 0:
                r //= p
                n += 1
            assert r == 1, "keine Primzahlpotenz"
            return p, n


class GF:
    def __init__(self, q):
        self.q = q
        p, n = _factor(q)
        self.p, self.n = p, n
        if n == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            for poly in self._candidates(p, n):
                if self._build(poly):
                    break
            else:
                raise ValueError("kein irreduzibles Polynom gefunden")
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        sq = {self.mul[a][a] for a in range(1, q)}
        self.is_square = [a == 0 or a in sq for a in range(q)]
        self.frob = [self.pow(a, p) for a in range(q)]

    def _candidates(self, p, n):
        if self.q in IRRED:
            yield IRRED[self.q][2]
        # alle normierten Polynome vom Grad n
        for code in range(p ** n):
            yield [(code // p ** i) % p for i in range(n)]

    def _digits(self, a):
        return [(a // self.p ** i) % self.p for i in range(self.n)]

    def _num(self, d):
        return sum(c * self.p ** i for i, c in enumerate(d))

    def _build(self, poly):
        p, n, q = self.p, self.n, self.q
        add = [[self._num([(x + y) % p for x, y in zip(self._digits(a), self._digits(b))])
                for b in range(q)] for a in range(q)]
        mul = [[0] * q for _ in range(q)]
        for a in range(q):
            da = self._digits(a)
            for b in range(q):
                db = self._digits(b)
                prod = [0] * (2 * n - 1)
                for i, x in enumerate(da):
                    for j, y in enumerate(db):
                        prod[i + j] = (prod[i + j] + x * y) % p
                for k in range(2 * n - 2, n - 1, -1):
                    c = prod[k]
                    if c:
                        prod[k] = 0
                        for i, m in enumerate(poly):
                            prod[k - n + i] = (prod[k - n + i] - c * m) % p
                mul[a][b] = self._num(prod[:n])
        # Koerpertest: jedes a != 0 hat ein Inverses
        for a in range(1, q):
            if 1 not in mul[a][1:]:
                return False
        self.add, self.mul = add, mul
        return True

    def pow(self, a, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][a]
        return r
