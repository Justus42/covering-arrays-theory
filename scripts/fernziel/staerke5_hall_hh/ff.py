"""Kleiner Koerper F_q, q = p^2, fuer die Proben zu STAERKE5_HALL_HH_OPUS.md (nur Standardbibliothek).
Elemente sind ganze Zahlen a0 + a1*p  <->  a0 + a1*x  mit  x^2 = -c1*x - c0  (x primitiv).
F_p ist genau {0,...,p-1} (a1 = 0)."""


class GF:
    def __init__(self, p):
        self.p = p; q = self.q = p * p
        for c0 in range(1, p):
            for c1 in range(p):
                if self._try(c0, c1):
                    self.c0, self.c1 = c0, c1
                    break
            else:
                continue
            break
        e = self._e; self.log = [None] * q
        for i in range(q - 1): self.log[self.exp[i]] = i
        self.add = [[self._add(a, b) for b in range(q)] for a in range(q)]
        self.mul = [[0 if a == 0 or b == 0 else self.exp[(self.log[a] + self.log[b]) % (q - 1)]
                     for b in range(q)] for a in range(q)]
        self.neg = [self._add(0, 0) for _ in range(q)]
        for a in range(q): self.neg[a] = self._neg(a)
        self.inv = [None] + [self.exp[(-self.log[a]) % (q - 1)] for a in range(1, q)]

    def _try(self, c0, c1):
        p = self.p; q = p * p
        def mulpoly(a, b):  # (a0 + a1 x)(b0 + b1 x), x^2 = -c1 x - c0
            a0, a1, b0, b1 = a % p, a // p, b % p, b // p
            r0 = a0 * b0 - a1 * b1 * c0
            r1 = a0 * b1 + a1 * b0 - a1 * b1 * c1
            return r0 % p + (r1 % p) * p
        self._e = mulpoly
        x, cur, seen = p, 1, []
        for _ in range(q - 1):
            seen.append(cur); cur = mulpoly(cur, x)
        if cur != 1 or len(set(seen)) != q - 1: return False
        self.exp = seen; return True

    def _add(self, a, b):
        p = self.p; return (a % p + b % p) % p + ((a // p + b // p) % p) * p

    def _neg(self, a):
        p = self.p; return (-(a % p)) % p + ((-(a // p)) % p) * p

    def sub(self, a, b): return self.add[a][self.neg[b]]

    def div(self, a, b): return self.mul[a][self.inv[b]]

    def pw(self, a, e):
        r = 1
        for _ in range(e): r = self.mul[r][a]
        return r

    def frob(self, a): return self.pw(a, self.p)

    def inFp(self, a): return a < self.p
