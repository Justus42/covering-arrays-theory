#!/usr/bin/env python3
"""Endliche Koerper F_q fuer Primzahlpotenzen q (Tafeln), nur Standardbibliothek.

Elemente sind die Zahlen 0..q-1.  Fuer q = p^h steht die Zahl
a_0 + a_1 p + ... fuer das Polynom a_0 + a_1 x + ... modulo einem
irreduziblen Polynom, das durch Probieren bestimmt wird.
"""
from itertools import product


def _zerlege(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, t = 0, q
            while t % p == 0:
                t //= p
                h += 1
            if t != 1:
                raise ValueError(f"{q} ist keine Primzahlpotenz")
            return p, h
    raise ValueError(q)


class Koerper:
    def __init__(self, q):
        self.q = q
        p, h = _zerlege(q)
        self.p, self.h = p, h
        if h == 1:
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        else:
            def vek(a):
                return [(a // p ** i) % p for i in range(h)]

            def zahl(v):
                return sum(c * p ** i for i, c in enumerate(v))

            def polmul(a, b, mod):
                res = [0] * (2 * h - 1)
                for i, x in enumerate(a):
                    for j, y in enumerate(b):
                        res[i + j] = (res[i + j] + x * y) % p
                for i in range(2 * h - 2, h - 1, -1):
                    c = res[i]
                    if c:
                        for j in range(h + 1):
                            res[i - h + j] = (res[i - h + j] - c * mod[j]) % p
                return res[:h]
            gefunden = None
            for low in product(range(p), repeat=h):
                mod = list(low) + [1]
                # irreduzibel <=> x erzeugt per Tafel einen Koerper; pruefe
                # Nullteilerfreiheit direkt
                ok = True
                tafel = [[zahl(polmul(vek(a), vek(b), mod)) for b in range(q)]
                         for a in range(q)]
                for a in range(1, q):
                    if 0 in tafel[a][1:] or len(set(tafel[a])) != q:
                        ok = False
                        break
                if ok:
                    gefunden = tafel
                    break
            assert gefunden is not None
            self.mul = gefunden
            self.add = [[zahl([(x + y) % p for x, y in zip(vek(a), vek(b))])
                         for b in range(q)] for a in range(q)]
        self.neg = [self.add[a].index(0) for a in range(q)]
        self.inv = [0] + [self.mul[a].index(1) for a in range(1, q)]
        # primitives Element und diskreter Logarithmus
        for g in range(1, q):
            x, s = 1, []
            for _ in range(q - 1):
                s.append(x)
                x = self.mul[x][g]
            if len(set(s)) == q - 1:
                self.g, self.pot = g, s
                break
        self.log = [None] * q
        for i, x in enumerate(self.pot):
            self.log[x] = i

    def sub(self, a, b):
        return self.add[a][self.neg[b]]

    def summe(self, xs):
        t = 0
        for x in xs:
            t = self.add[t][x]
        return t

    def det(self, u, v):
        """det(u, v) fuer u, v in F_q^2."""
        return self.sub(self.mul[u[0]][v[1]], self.mul[u[1]][v[0]])

    def skal(self, c, u):
        return tuple(self.mul[c][x] for x in u)

    def vadd(self, u, v):
        return tuple(self.add[x][y] for x, y in zip(u, v))

    def vsub(self, u, v):
        return tuple(self.sub(x, y) for x, y in zip(u, v))


if __name__ == "__main__":
    for q in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 25, 27, 31):
        K = Koerper(q)
        assert all(K.mul[a][K.inv[a]] == 1 for a in range(1, q))
        assert all(K.add[a][K.neg[a]] == 0 for a in range(q))
        for a in range(q):
            for b in range(q):
                for c in range(min(q, 5)):
                    assert K.mul[a][K.add[b][c]] == K.add[K.mul[a][b]][K.mul[a][c]]
        print(q, "ok, primitives Element", K.g)
