"""Endliche Koerper GF(p^h) fuer kleine Ordnungen (nur Standardbibliothek).

Element = ganze Zahl 0..q-1, Ziffern zur Basis p = Koeffizienten im Polynombasis-
Modell GF(p)[X]/(f). f ist fest gewaehlt und wird beim Bau auf Irreduzibilitaet
geprueft (keine Nullteiler in der Multiplikationstafel)."""

IRRED = {  # Koeffizienten von f, niedrigster Grad zuerst, normiert
    (3, 2): (1, 0, 1),        # X^2 + 1
    (5, 2): (3, 0, 1),        # X^2 + 3   (= X^2 - 2)
    (7, 2): (4, 0, 1),        # X^2 + 4   (= X^2 - 3)
    (11, 2): (1, 0, 1),       # X^2 + 1   (-1 Nichtquadrat mod 11)
    (13, 2): (11, 0, 1),      # X^2 - 2
    (17, 2): (14, 0, 1),      # X^2 - 3
    (19, 2): (1, 0, 1),       # X^2 + 1
    (23, 2): (1, 0, 1),       # X^2 + 1
    (3, 3): (2, 2, 0, 1),     # X^3 + 2X + 2  (= X^3 - X - 1)
}


class GF:
    def __init__(self, p, h):
        self.p, self.h, self.q = p, h, p ** h
        f = IRRED[(p, h)]
        q = self.q
        dig = [[(a // p ** i) % p for i in range(h)] for a in range(q)]
        self.dig = dig

        def enc(v):
            return sum((v[i] % p) * p ** i for i in range(h))
        self.enc = enc
        self.add = [[enc([dig[a][i] + dig[b][i] for i in range(h)]) for b in range(q)] for a in range(q)]
        self.neg = [enc([-dig[a][i] for i in range(h)]) for a in range(q)]
        mul = [[0] * q for _ in range(q)]
        for a in range(q):
            for b in range(q):
                prod = [0] * (2 * h - 1)
                for i in range(h):
                    for j in range(h):
                        prod[i + j] += dig[a][i] * dig[b][j]
                for d in range(2 * h - 2, h - 1, -1):   # Reduktion mod f
                    c = prod[d] % p
                    if c:
                        for i in range(h + 1):
                            prod[d - h + i] -= c * f[i]
                mul[a][b] = enc(prod[:h])
        self.mul = mul
        for a in range(1, q):  # Koerper: keine Nullteiler
            assert all(mul[a][b] for b in range(1, q)), "f nicht irreduzibel"
        self.inv = [0] * q
        for a in range(1, q):
            self.inv[a] = next(b for b in range(1, q) if mul[a][b] == 1)
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.frob = [self.pw(a, p) for a in range(q)]
        self.sub_field = [a for a in range(q) if self.frob[a] == a]   # GF(p)
        assert len(self.sub_field) == p

    def pw(self, a, e):
        r = 1
        while e:
            if e & 1:
                r = self.mul[r][a]
            a = self.mul[a][a]
            e >>= 1
        return r if e == 0 else r

    def norm(self, a):  # N: GF(p^h) -> GF(p), a^((q-1)/(p-1))
        return self.pw(a, (self.q - 1) // (self.p - 1))

    def ip(self, a):   # GF(p)-Element als ganze Zahl 0..p-1
        assert a < self.p
        return a
