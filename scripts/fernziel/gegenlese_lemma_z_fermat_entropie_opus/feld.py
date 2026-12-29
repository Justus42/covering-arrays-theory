"""Kleine endliche Koerper F_n (n prim oder 2^k) und der Fermat-Bau aus #867.
Eigener Code (Opus), unabhaengig von scripts/fernziel/lemma_z_kopplung_astra/."""

IRRED = {4: 0b111, 8: 0b1011, 16: 0b10011, 32: 0b100101}


def is_prime(m):
    if m < 2:
        return False
    d = 2
    while d * d <= m:
        if m % d == 0:
            return False
        d += 1
    return True


class Feld:
    def __init__(self, n):
        self.n = n
        if is_prime(n):
            self.char2 = False
            self.add = lambda a, b: (a + b) % n
            self.neg = lambda a: (-a) % n
            self.mul = lambda a, b: (a * b) % n
        elif n in IRRED:
            self.char2 = True
            poly, k = IRRED[n], n.bit_length() - 1

            def mul(a, b):
                r = 0
                while b:
                    if b & 1:
                        r ^= a
                    b >>= 1
                    a <<= 1
                    if a >> k:
                        a ^= poly
                return r
            self.add = lambda a, b: a ^ b
            self.neg = lambda a: a
            self.mul = mul
        else:
            raise ValueError(n)
        self.one = 1
        self.minus_one = self.neg(1)
        # Probe: Koerperaxiome stichprobenhaft (Inverse existieren)
        for a in range(1, n):
            assert any(self.mul(a, b) == 1 for b in range(1, n)), (n, a)


class Bau:
    """Achsen 0..n-1 (endlich, Achse i = Koerperelement i), n = unendlich.
    Symbole 0..n-1 gewoehnlich, n = Stern.  Beitraege in F^2, codiert als a*n+b."""

    def __init__(self, n):
        self.F = F = Feld(n)
        self.n = n
        self.p = n + 1
        self.STAR = n
        self.INF = n
        self.v = []
        for i in range(n):
            row = [self.enc(t, F.mul(i, t)) for t in range(n)] + [self.enc(0, 1)]
            self.v.append(row)
        self.v.append([self.enc(0, t) for t in range(n)] + [self.enc(1, 0)])

    def enc(self, a, b):
        return a * self.n + b

    def dec(self, z):
        return divmod(z, self.n)

    def addv(self, z, w):
        a, b = self.dec(z)
        c, d = self.dec(w)
        return self.enc(self.F.add(a, c), self.F.add(b, d))

    def negv(self, z):
        a, b = self.dec(z)
        return self.enc(self.F.neg(a), self.F.neg(b))

    def syndrom(self, word):
        s = 0
        for ax, sym in enumerate(word):
            s = self.addv(s, self.v[ax][sym])
        return s

    def face_solutions(self, k, l, s):
        """alle (a,b) mit v_k(a)+v_l(b) = s"""
        out = []
        for a in range(self.p):
            r = self.addv(s, self.negv(self.v[k][a]))
            for b in range(self.p):
                if self.v[l][b] == r:
                    out.append((a, b))
        return out
