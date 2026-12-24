"""koerper.py -- endliche Koerper GF(p^n) als Tabellen (eigene Arithmetik, nur Standardbibliothek).

Elemente sind die Zahlen 0..q-1 (Ziffern zur Basis p = Koeffizienten, niedrigster Grad zuerst).
Das Modulpolynom ist das lexikographisch erste normierte irreduzible Polynom vom Grad n.
"""
import itertools


def _polmul(a, b, p):
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            r[i + j] = (r[i + j] + x * y) % p
    return r


def _polmod(a, m, p):
    a = a[:]
    n = len(m) - 1
    for i in range(len(a) - 1, n - 1, -1):
        c = a[i]
        if c:
            for j in range(n + 1):
                a[i - n + j] = (a[i - n + j] - c * m[j]) % p
    return a[:n] + [0] * max(0, n - len(a))


class Koerper:
    def __init__(self, q):
        p = next(d for d in range(2, q + 1) if q % d == 0)
        n, t = 0, 1
        while t < q:
            t *= p
            n += 1
        assert t == q, 'q muss eine Primzahlpotenz sein'
        self.q, self.p, self.n = q, p, n
        if n == 1:
            mod = [0, 1]
        else:
            mod = None
            for low in itertools.product(range(p), repeat=n):
                m = list(low) + [1]
                # irreduzibel: kein normierter Teiler vom Grad 1..n//2
                ok = True
                for d in range(1, n // 2 + 1):
                    for dl in itertools.product(range(p), repeat=d):
                        t = list(dl) + [1]
                        # Polynomdivision m / t
                        r = m[:]
                        for i in range(n, d - 1, -1):
                            c = r[i]
                            if c:
                                for j in range(d + 1):
                                    r[i - d + j] = (r[i - d + j] - c * t[j]) % p
                        if not any(r[:d]):
                            ok = False
                            break
                    if not ok:
                        break
                if ok:
                    mod = m
                    break
        self.mod = mod

        def dig(x):
            return [(x // p ** i) % p for i in range(n)]

        def num(v):
            return sum(c * p ** i for i, c in enumerate(v))

        self.add = [[num([(a + b) % p for a, b in zip(dig(x), dig(y))]) for y in range(q)] for x in range(q)]
        self.neg = [num([(-a) % p for a in dig(x)]) for x in range(q)]
        if n == 1:
            self.mul = [[x * y % p for y in range(q)] for x in range(q)]
        else:
            self.mul = [[num(_polmod(_polmul(dig(x), dig(y), p), mod, p)) for y in range(q)] for x in range(q)]
        self.inv = [0] * q
        for x in range(1, q):
            self.inv[x] = self.mul[x].index(1)
        # Pruefung der Koerperaxiome, soweit billig: Kommutativitaet, Eins, Inverse, Nullteilerfreiheit
        assert all(self.mul[x][1] == x for x in range(q))
        assert all(self.mul[x][y] == self.mul[y][x] for x in range(q) for y in range(x))
        assert all(sorted(self.mul[x]) == list(range(q)) for x in range(1, q))

    def sub(self, x, y):
        return self.add[x][self.neg[y]]

    def pw(self, x, e):
        r = 1
        for _ in range(e):
            r = self.mul[r][x]
        return r
