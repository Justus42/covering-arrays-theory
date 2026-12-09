"""KORANG4-SUCHE: endliche Koerper F_q fuer q in {3,4,5,7,8,9} und Vektoren in F_q^4.

Darstellung: Element = ganze Zahl 0..q-1.
- q prim: Restklasse mod q.
- q = p^m (m >= 2): Koeffizientenvektor (c_0, ..., c_{m-1}) eines Polynoms vom Grad < m
  ueber F_p, kodiert als sum c_i p^i. Multiplikation = Polynommultiplikation modulo
  dem irreduziblen Polynom IRRED[q].
    F_4 = F_2[x]/(x^2 + x + 1)
    F_8 = F_2[x]/(x^3 + x + 1)
    F_9 = F_3[x]/(x^2 + 1)
Nur Standardbibliothek.
"""
# irreduzibles Polynom als Koeffizientenliste (c_0, ..., c_m), normiert
IRRED = {4: (2, 2, (1, 1, 1)), 8: (2, 3, (1, 1, 0, 1)), 9: (3, 2, (1, 0, 1))}
PRIMES = {3, 5, 7}


def _digits(a, p, m):
    out = []
    for _ in range(m):
        out.append(a % p)
        a //= p
    return out


def _undigits(c, p):
    a = 0
    for i in reversed(range(len(c))):
        a = a * p + c[i]
    return a


def _polymul_mod(a, b, p, m, f):
    """Produkt zweier Polynome (Koeffizientenlisten Laenge m) modulo f (Grad m, normiert)."""
    prod = [0] * (2 * m - 1)
    for i in range(m):
        if a[i]:
            for j in range(m):
                prod[i + j] = (prod[i + j] + a[i] * b[j]) % p
    for d in range(2 * m - 2, m - 1, -1):
        c = prod[d]
        if c:
            # x^d = x^{d-m} * x^m, x^m = -(f_0 + ... + f_{m-1} x^{m-1})
            for i in range(m):
                prod[d - m + i] = (prod[d - m + i] - c * f[i]) % p
            prod[d] = 0
    return prod[:m]


class GF:
    def __init__(self, q, irred=None):
        """irred = (p, m, f) erzwingt ein Polynom (nur fuer die Negativkontrolle)."""
        self.q = q
        if irred is not None:
            p, m, f = irred
            self.p, self.m, self.poly = p, m, f
            D = [_digits(a, p, m) for a in range(q)]
            self.add = [[_undigits([(x + y) % p for x, y in zip(D[a], D[b])], p)
                         for b in range(q)] for a in range(q)]
            self.mul = [[_undigits(_polymul_mod(D[a], D[b], p, m, f), p)
                         for b in range(q)] for a in range(q)]
        elif q in PRIMES:
            self.p, self.m, self.poly = q, 1, None
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        elif q in IRRED:
            p, m, f = IRRED[q]
            self.p, self.m, self.poly = p, m, f
            D = [_digits(a, p, m) for a in range(q)]
            self.add = [[_undigits([(x + y) % p for x, y in zip(D[a], D[b])], p)
                         for b in range(q)] for a in range(q)]
            self.mul = [[_undigits(_polymul_mod(D[a], D[b], p, m, f), p)
                         for b in range(q)] for a in range(q)]
        else:
            raise ValueError(f"q = {q} nicht vorgesehen")
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
        self.inv = [None] + [next((b for b in range(q) if self.mul[a][b] == 1), None)
                             for a in range(1, q)]

    def poly_name(self):
        if self.poly is None:
            return f"Z/{self.q}"
        names = []
        for i in reversed(range(len(self.poly))):
            c = self.poly[i]
            if c == 0:
                continue
            mono = "1" if i == 0 else ("x" if i == 1 else f"x^{i}")
            if i == 0:
                names.append(str(c))
            else:
                names.append(mono if c == 1 else f"{c}{mono}")
        return f"F_{self.p}[x]/({' + '.join(names)})"

    def check(self):
        """Pruefung der Tabellen: Ring-Axiome, Inverse. Gibt Zahl der Fehler zurueck."""
        q, A, M = self.q, self.add, self.mul
        err = 0
        R = range(q)
        for a in R:
            if A[a][0] != a or M[a][1] != a:
                err += 1
            for b in R:
                if A[a][b] != A[b][a] or M[a][b] != M[b][a]:
                    err += 1
                for c in R:
                    if A[A[a][b]][c] != A[a][A[b][c]]:
                        err += 1
                    if M[M[a][b]][c] != M[a][M[b][c]]:
                        err += 1
                    if M[a][A[b][c]] != A[M[a][b]][M[a][c]]:
                        err += 1
        for a in range(1, q):
            if self.inv[a] is None or M[a][self.inv[a]] != 1:
                err += 1
        # additive Gruppe: jedes Element hat Negativ
        for a in R:
            if A[a][self.neg[a]] != 0:
                err += 1
        return err


class Vec4:
    """Vektoren in F_q^4 als ganze Zahl v = x0 + q x1 + q^2 x2 + q^3 x3."""

    def __init__(self, F, s=4):
        self.F, self.q, self.s = F, F.q, s
        q = F.q
        self.n = q ** s
        self.coords = [self.decode(v) for v in range(self.n)]
        self.addv = None

    def decode(self, v):
        q = self.q
        out = []
        for _ in range(self.s):
            out.append(v % q)
            v //= q
        return tuple(out)

    def encode(self, x):
        v = 0
        for c in reversed(x):
            v = v * self.q + c
        return v

    def vadd(self, a, b):
        A = self.F.add
        return tuple(A[x][y] for x, y in zip(a, b))

    def smul(self, c, a):
        M = self.F.mul
        return tuple(M[c][x] for x in a)

    def span2(self, a, b):
        """Menge der kodierten Vektoren in <a, b>."""
        out = set()
        for c in range(self.q):
            ca = self.smul(c, a)
            for d in range(self.q):
                out.add(self.encode(self.vadd(ca, self.smul(d, b))))
        return frozenset(out)

    def rank(self, vecs):
        """Rang einer Liste von Vektoren (Gauss ueber F)."""
        F = self.F
        rows = [list(v) for v in vecs]
        r = 0
        ncol = self.s
        for col in range(ncol):
            piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            inv = F.inv[rows[r][col]]
            rows[r] = [F.mul[inv][x] for x in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col]:
                    f = rows[i][col]
                    rows[i] = [F.sub[x][F.mul[f][y]] for x, y in zip(rows[i], rows[r])]
            r += 1
        return r


if __name__ == "__main__":
    for q in (3, 4, 5, 7, 8, 9):
        F = GF(q)
        print(q, F.poly_name(), "Fehler:", F.check())
