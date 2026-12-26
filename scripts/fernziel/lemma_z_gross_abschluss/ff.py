"""GF(q) fuer kleine Primzahlpotenzen (Tabellen), nur Standardbibliothek.

Elemente sind 0..q-1; bei q = p^h die Koeffizienten zur Basis p modulo dem kleinsten normierten
irreduziblen Polynom (Teilerprobe). Dazu Hilfen fuer AG(2,q): Steigung, Geradenindex, Richtungen."""
def is_prime(n):
    if n < 2: return False
    i = 2
    while i * i <= n:
        if n % i == 0: return False
        i += 1
    return True

def factor_pp(q):
    for p in range(2, q + 1):
        if q % p == 0:
            h, t = 0, q
            while t % p == 0:
                t //= p; h += 1
            assert t == 1, "keine Primzahlpotenz"
            return p, h

def _polymulmod(a, b, mod, p):
    h = len(mod) - 1
    res = [0] * (2 * h - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    for d in range(2 * h - 2, h - 1, -1):
        c = res[d]
        if c:
            for i in range(h + 1):
                res[d - h + i] = (res[d - h + i] - c * mod[i]) % p
    return res[:h]

def _find_irred(p, h):
    """Kleinstes normiertes irreduzibles Polynom vom Grad h ueber F_p (Teilerprobe)."""
    import itertools
    for coeffs in itertools.product(range(p), repeat=h):
        mod = list(coeffs) + [1]
        if mod[0] == 0:
            continue
        irr = True
        for d in range(1, h // 2 + 1):
            for cc in itertools.product(range(p), repeat=d):
                div = list(cc) + [1]
                rem = mod[:]
                for k in range(h, d - 1, -1):
                    c = rem[k]
                    if c:
                        for i in range(d + 1):
                            rem[k - d + i] = (rem[k - d + i] - c * div[i]) % p
                if not any(rem[:d]):
                    irr = False
                    break
            if not irr:
                break
        if irr:
            return mod
    raise ValueError


class GF:
    def __init__(self, q):
        self.q = q
        p, h = factor_pp(q)
        self.p, self.h = p, h
        if h == 1:
            self.add = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        else:
            mod = _find_irred(p, h)
            self.mod = mod
            tv = lambda a: [(a // p ** i) % p for i in range(h)]
            ti = lambda v: sum(c * p ** i for i, c in enumerate(v))
            vecs = [tv(a) for a in range(q)]
            self.add = [[ti([(x + y) % p for x, y in zip(vecs[a], vecs[b])]) for b in range(q)] for a in range(q)]
            self.mul = [[ti(_polymulmod(vecs[a], vecs[b], mod, p)) for b in range(q)] for a in range(q)]
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        self.sub = [[self.add[a][self.neg[b]] for b in range(q)] for a in range(q)]
    def pw(self, a, e):
        r = 1
        while e:
            if e & 1: r = self.mul[r][a]
            a = self.mul[a][a]; e >>= 1
        return r
    def trace(self, a, s=None):
        """Spur nach F_s (Standard: Primkoerper), als Koerperelement."""
        s = s or self.p
        t, x = 0, a
        k = 1
        while True:
            t = self.add[t][x]
            x = self.pw(x, s); k *= s
            if k >= self.q: break
        return t

def slope(F, a, b):
    d1, d2 = F.sub[b[0]][a[0]], F.sub[b[1]][a[1]]
    if d1 == 0: return F.q
    return F.mul[d2][F.inv[d1]]

def line_id(F, s, p):
    if s == F.q: return p[0]
    return F.sub[p[1]][F.mul[s][p[0]]]

def directions(F, U):
    return sorted({slope(F, a, b) for i, a in enumerate(U) for b in U[:i]})
