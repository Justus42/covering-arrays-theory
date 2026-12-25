"""Endliche Koerper GF(p) und GF(9) = F_3[i]/(i^2+1), Elemente als 0..q-1.

GF(9): Element a + b*i wird als 3*b + a kodiert (a, b in F_3)."""


class GF:
    def __init__(self, q):
        self.q = q
        if q == 9:
            p = 3
            enc = lambda a, b: 3 * (b % p) + (a % p)
            dec = lambda e: (e % 3, e // 3)
            self.add = [[enc(dec(x)[0] + dec(y)[0], dec(x)[1] + dec(y)[1]) for y in range(9)] for x in range(9)]
            # (a+bi)(c+di) = ac - bd + (ad + bc) i, da i^2 = -1
            self.mul = [[enc(dec(x)[0] * dec(y)[0] - dec(x)[1] * dec(y)[1],
                             dec(x)[0] * dec(y)[1] + dec(x)[1] * dec(y)[0]) for y in range(9)] for x in range(9)]
        else:
            assert all(q % d for d in range(2, int(q ** 0.5) + 1)) and q > 2, "nur Primzahl oder 9"
            self.add = [[(x + y) % q for y in range(q)] for x in range(q)]
            self.mul = [[(x * y) % q for y in range(q)] for x in range(q)]
        self.neg = [next(y for y in range(q) if self.add[x][y] == 0) for x in range(q)]
        self.inv = [None] + [next(y for y in range(q) if self.mul[x][y] == 1) for x in range(1, q)]
        self.one = 1
        self.squares = {self.mul[x][x] for x in range(1, q)}
        self.nonsquares = set(range(1, q)) - self.squares
        self.selftest()

    def sub(self, x, y):
        return self.add[x][self.neg[y]]

    def selftest(self):
        q, A, M = self.q, self.add, self.mul
        R = range(q)
        for x in R:
            for y in R:
                assert A[x][y] == A[y][x] and M[x][y] == M[y][x]
                for z in R:
                    assert A[A[x][y]][z] == A[x][A[y][z]]
                    assert M[M[x][y]][z] == M[x][M[y][z]]
                    assert M[x][A[y][z]] == A[M[x][y]][M[x][z]]
        assert all(A[0][x] == x and M[1][x] == x for x in R)
        assert all(M[x][self.inv[x]] == 1 for x in range(1, q))
        assert len(self.squares) == (q - 1) // 2 == len(self.nonsquares)
