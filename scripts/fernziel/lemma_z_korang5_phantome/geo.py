"""Korang-5-Geometrie ueber F_p (p prim), nur Standardbibliothek.

Punkte von V = F_p^5 als ganze Zahlen 0 .. p^5-1 (Basis-p-Ziffern).
Spalten: Normkurve v_t = (1, t, t^2, t^3, t^4), t in F_p (bei p = 5 eine Basis).
B_ij = <v_i, v_j>; Klassenschluessel ueber eine Basis des Annullators.
"""
from itertools import combinations, product

R = 5


def enc(x, p):
    n = 0
    for c in reversed(x):
        n = n * p + c
    return n


def dec(n, p, r=R):
    x = []
    for _ in range(r):
        x.append(n % p)
        n //= p
    return tuple(x)


def spalten(p, r=R):
    return [tuple(pow(t, k, p) for k in range(r)) for t in range(p)]


def kern(rows, p, n):
    """Basis des Loesungsraums {y : <row, y> = 0 fuer alle rows} in F_p^n."""
    m = [list(rw) for rw in rows]
    piv = []
    rk = 0
    for c in range(n):
        s = next((i for i in range(rk, len(m)) if m[i][c] % p), None)
        if s is None:
            continue
        m[rk], m[s] = m[s], m[rk]
        inv = pow(m[rk][c], p - 2, p)
        m[rk] = [a * inv % p for a in m[rk]]
        for i in range(len(m)):
            if i != rk and m[i][c] % p:
                f = m[i][c]
                m[i] = [(a - f * b) % p for a, b in zip(m[i], m[rk])]
        piv.append(c)
        rk += 1
    frei = [c for c in range(n) if c not in piv]
    basis = []
    for f in frei:
        y = [0] * n
        y[f] = 1
        for i, c in enumerate(piv):
            y[c] = (-m[i][f]) % p
        basis.append(y)
    return basis


def rang(vecs, p):
    n = len(vecs[0])
    return n - len(kern(vecs, p, n)) if vecs else 0


class Geo:
    def __init__(self, p, cols=None, r=R):
        self.p = p
        self.r = r
        self.cols = cols if cols is not None else spalten(p, r)
        self.N = p ** r
        self.pts = [dec(n, p, r) for n in range(self.N)]
        self.paare = list(combinations(range(len(self.cols)), 2))
        # Klassenindex je Paar: key[ij][n] in 0 .. p^3-1
        self.key = {}
        for (i, j) in self.paare:
            ann = kern([self.cols[i], self.cols[j]], p, r)
            assert len(ann) == r - 2
            k = [0] * self.N
            for n, x in enumerate(self.pts):
                k[n] = sum((sum(u * v for u, v in zip(f, x)) % p) * p ** s for s, f in enumerate(ann))
            self.key[(i, j)] = k
        # Spaltengeraden: Index der Geraden x + <v_i>
        self.linie = []
        for i, v in enumerate(self.cols):
            ann = kern([v], p, r)
            k = [0] * self.N
            for n, x in enumerate(self.pts):
                k[n] = sum((sum(u * w for u, w in zip(f, x)) % p) * p ** s for s, f in enumerate(ann))
            self.linie.append(k)

    def add(self, a, b):
        p = self.p
        return enc(tuple((u + v) % p for u, v in zip(self.pts[a], self.pts[b])), p)

    def vielfach(self, i, l):
        return enc(tuple(l * c % self.p for c in self.cols[i]), self.p)

    def sub(self, a, b):
        p = self.p
        return enc(tuple((u - v) % p for u, v in zip(self.pts[a], self.pts[b])), p)

    def pruefe(self, W):
        """(Blockierung, Geradeneinfachheit, delta, Summe e je Paar)."""
        p = self.p
        W = list(W)
        q3 = p ** (self.r - 2)
        block = True
        sigma = set()
        for ij in self.paare:
            k = self.key[ij]
            cnt = [0] * q3
            for w in W:
                cnt[k[w]] += 1
            if min(cnt) == 0:
                block = False
            sigma.add(sum(c - 1 for c in cnt))
        einfach = True
        for i in range(len(self.cols)):
            k = self.linie[i]
            seen = set()
            for w in W:
                if k[w] in seen:
                    einfach = False
                seen.add(k[w])
        return block, einfach, len(W) - q3, sigma

    def konflikte(self, W):
        """Kantenliste des Konfliktgraphen (Paare in derselben B_ij-Klasse)."""
        W = list(W)
        idx = {w: a for a, w in enumerate(W)}
        E = set()
        for ij in self.paare:
            k = self.key[ij]
            kl = {}
            for w in W:
                kl.setdefault(k[w], []).append(w)
            for ws in kl.values():
                for a, b in combinations(ws, 2):
                    E.add((min(idx[a], idx[b]), max(idx[a], idx[b])))
        return sorted(E)
