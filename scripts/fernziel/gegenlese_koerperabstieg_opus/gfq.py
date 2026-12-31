"""Kleine Arithmetik fuer F_p und K = F_{p^2} = F_p[w]/(w^2 - r).

Elemente von K als Paare (a, b) = a + b w.  Nur Standardbibliothek.
"""


class Fq2:
    def __init__(self, p):
        self.p = p
        self.r = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)
        self.elems = [(a, b) for a in range(p) for b in range(p)]
        self.zero = (0, 0)
        self.one = (1, 0)

    def add(self, x, y):
        p = self.p
        return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)

    def sub(self, x, y):
        p = self.p
        return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)

    def mul(self, x, y):
        p = self.p
        return ((x[0] * y[0] + self.r * x[1] * y[1]) % p,
                (x[0] * y[1] + x[1] * y[0]) % p)

    def frob(self, x):
        return (x[0], (-x[1]) % self.p)

    def norm(self, x):
        return (x[0] * x[0] - self.r * x[1] * x[1]) % self.p

    def inv(self, x):
        n = self.norm(x)
        ni = pow(n, self.p - 2, self.p)
        c = self.frob(x)
        return (c[0] * ni % self.p, c[1] * ni % self.p)

    def pw(self, x, e):
        y = self.one
        while e:
            if e & 1:
                y = self.mul(y, x)
            x = self.mul(x, x)
            e >>= 1
        return y

    def is_real(self, x):
        return x[1] == 0

    # projektive Normierung eines Vektors ueber K
    def normalize(self, v):
        for c in v:
            if c != self.zero:
                ci = self.inv(c)
                return tuple(self.mul(ci, x) for x in v)
        raise ValueError("Nullvektor")

    def cross(self, u, v):
        m, s = self.mul, self.sub
        return (s(m(u[1], v[2]), m(u[2], v[1])),
                s(m(u[2], v[0]), m(u[0], v[2])),
                s(m(u[0], v[1]), m(u[1], v[0])))

    def dot(self, u, v):
        acc = self.zero
        for a, b in zip(u, v):
            acc = self.add(acc, self.mul(a, b))
        return acc

    def lin(self, a, u, b, v):
        return tuple(self.add(self.mul(a, x), self.mul(b, y)) for x, y in zip(u, v))


def rank_mod(rows, p):
    """Rang einer Matrix (Liste von Zeilenlisten) ueber F_p."""
    M = [list(r) for r in rows]
    rk = 0
    ncol = len(M[0]) if M else 0
    for c in range(ncol):
        piv = None
        for i in range(rk, len(M)):
            if M[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        iv = pow(M[rk][c], p - 2, p)
        M[rk] = [x * iv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def inv_mod(rows, p):
    n = len(rows)
    M = [list(r) + [1 if i == j else 0 for j in range(n)] for i, r in enumerate(rows)]
    for c in range(n):
        piv = next((i for i in range(c, n) if M[i][c] % p), None)
        if piv is None:
            return None
        M[c], M[piv] = M[piv], M[c]
        iv = pow(M[c][c], p - 2, p)
        M[c] = [x * iv % p for x in M[c]]
        for i in range(n):
            if i != c and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[c])]
    return [r[n:] for r in M]


def matmul(A, B, p):
    return [[sum(a * b for a, b in zip(row, col)) % p for col in zip(*B)] for row in A]
