#!/usr/bin/env python3
"""STAERKE5-DREIECK: Hilfsfunktionen fuer Laguerre-Fastebenen OA(q^3; 3, q, q).

Nur Standardbibliothek.  Eine Fastebene ist eine Liste von q^3 Woertern
(Tupel der Laenge q ueber range(q)).  Punkt = (Spalte, Symbol).
"""
from itertools import combinations, product


def agr(u, v):
    return sum(a == b for a, b in zip(u, v))


class Fastebene:
    def __init__(self, words, q):
        self.q = q
        self.W = [tuple(w) for w in words]
        n = len(self.W)
        assert n == q ** 3 and all(len(w) == q for w in self.W)
        self.n = n
        self.A = [bytes(agr(u, v) for v in self.W) for u in self.W]
        self.thru = {(j, s): [i for i, w in enumerate(self.W) if w[j] == s]
                     for j in range(q) for s in range(q)}
        self.points = sorted(self.thru)
        self._klassen = {}

    def ist_oa(self):
        q = self.q
        return all(len({(w[a], w[b], w[c]) for w in self.W}) == q ** 3
                   for a, b, c in combinations(range(q), 3))

    # ---- Zusatzklassen an einem Punkt --------------------------------
    def linien(self, P):
        """Alle Mengen von q paarweise unverbundenen Kreisen durch P."""
        Z = self.thru[P]
        A = self.A
        nb = {c: {d for d in Z if d != c and A[c][d] == 1} for c in Z}
        res = set()

        def ext(cl, cand):
            if len(cl) == self.q:
                res.add(frozenset(cl))
                return
            for d in sorted(cand):
                if d > cl[-1]:
                    ext(cl + [d], cand & nb[d])
        for c in Z:
            ext([c], nb[c])
        return sorted(res, key=sorted)

    def klassen(self, P):
        """Alle Zerlegungen von Z_P in q Linien (Zusatzklassen)."""
        if P in self._klassen:
            return self._klassen[P]
        Z = self.thru[P]
        L = self.linien(P)
        res = []

        def cover(rest, chosen):
            if not rest:
                res.append(tuple(chosen))
                return
            c = min(rest)
            for l in L:
                if c in l and l <= rest:
                    cover(rest - l, chosen + [l])
        cover(frozenset(Z), [])
        self._klassen[P] = res
        return res

    # ---- Flachheit ----------------------------------------------------
    def linie_von(self, kl, c):
        for l in kl:
            if c in l:
                return l
        raise KeyError

    def flach(self, P, kl, P2, kl2):
        """(FL) fuer die Klassen kl an P und kl2 an P2 (nicht parallel)."""
        A = self.A
        for c in set(self.thru[P]) & set(self.thru[P2]):
            l1 = self.linie_von(kl, c)
            l2 = self.linie_von(kl2, c)
            for a in l1:
                if a == c:
                    continue
                Aa = A[a]
                for b in l2:
                    if b != c and Aa[b] > 1:
                        return False
        return True

    def profil(self, c, P, l1, P2, l2):
        """Fuer jedes c1 in l1 ohne c: (Zahl der c1' in l2 ohne c mit 2, 1, 0
        gemeinsamen Punkten).  Rueckgabe: Menge der auftretenden Tripel."""
        A = self.A
        out = set()
        for a in l1:
            if a == c:
                continue
            cnt = [0, 0, 0]
            for b in l2:
                if b != c:
                    cnt[A[a][b]] += 1
            out.add((cnt[2], cnt[1], cnt[0]))
        return out

    # ---- Synchronisation (SY) ----------------------------------------
    def sy_ok(self, sigma):
        """sigma: dict Punkt -> Klasse.  Prueft (SY) vollstaendig."""
        A, W, q = self.A, self.W, self.q
        lin = {}
        for P, kl in sigma.items():
            for l in kl:
                for c in l:
                    lin[(c, P)] = l
        for c in range(self.n):
            pts = [(j, W[c][j]) for j in range(q)]
            for P, P2 in combinations(pts, 2):
                for a in lin[(c, P)]:
                    if a == c:
                        continue
                    for b in lin[(c, P2)]:
                        if b == c:
                            continue
                        g = A[a][b]
                        if g > 1:
                            return False
                        if g == 1:
                            j = next(i for i in range(q) if W[a][i] == W[b][i])
                            if b not in lin[(a, (j, W[a][j]))]:
                                return False
        return True

    def alle_sy(self, nur_fl=False):
        """Alle Klassenwahlen mit (FL) (und (SY), falls nicht nur_fl)."""
        pts = self.points
        kls = {P: self.klassen(P) for P in pts}
        if any(not kls[P] for P in pts):
            return []
        cache = {}

        def comp(P, i, P2, j):
            key = (P, i, P2, j)
            if key not in cache:
                cache[key] = self.flach(P, kls[P][i], P2, kls[P2][j])
            return cache[key]
        res = []

        def dfs(k, ch):
            if k == len(pts):
                sigma = {P: kls[P][i] for P, i in zip(pts, ch)}
                if nur_fl or self.sy_ok(sigma):
                    res.append(tuple(ch))
                return
            P = pts[k]
            for i in range(len(kls[P])):
                if all(pts[m][0] == P[0] or comp(pts[m], ch[m], P, i)
                       for m in range(k)):
                    dfs(k + 1, ch + [i])
        dfs(0, [])
        return res

    # ---- Ergaenzungen direkt (Faerbung von Gamma_2) -------------------
    def ergaenzungen(self, limit=None):
        """Zahl der Zerlegungen in q Klassen mit paarweise <= 1 gemeinsamen
        Punkt (bis auf Umbenennung der Klassen), per Tiefensuche."""
        q, n, A = self.q, self.n, self.A
        nb = [[d for d in range(n) if d != c and A[c][d] >= 2] for c in range(n)]
        col = [-1] * n
        size = [0] * q
        count = 0

        def pick():
            best, bm = None, None
            for c in range(n):
                if col[c] < 0:
                    used = {col[d] for d in nb[c] if col[d] >= 0}
                    if bm is None or len(used) > bm:
                        best, bm = c, len(used)
                        if bm >= q:
                            break
            return best

        def dfs(left, maxc):
            nonlocal count
            if limit is not None and count >= limit:
                return
            if left == 0:
                count += 1
                return
            c = pick()
            used = {col[d] for d in nb[c] if col[d] >= 0}
            for f in range(min(maxc + 1, q - 1) + 1):
                if f not in used and size[f] < q * q:
                    col[c] = f
                    size[f] += 1
                    dfs(left - 1, max(maxc, f))
                    size[f] -= 1
                    col[c] = -1
        dfs(n, -1)
        return count


# ---- Modelle ---------------------------------------------------------
def miquel(q):
    """Fastebene der quadratischen Polynome auf F_q (q prim); omega = Leitkoeffizient."""
    words, om = [], []
    for a, b, c in product(range(q), repeat=3):
        words.append(tuple((a * x * x + b * x + c) % q for x in range(q)))
        om.append(a)
    return Fastebene(words, q), om


def reduzierte_wuerfel(q):
    """Alle reduzierten lateinischen Wuerfel der Ordnung q als Funktionstabellen."""
    cells = list(product(range(q), repeat=3))
    f = {}
    res = []

    def ok(x, y, z, v):
        for t in range(q):
            if f.get((t, y, z)) == v or f.get((x, t, z)) == v or f.get((x, y, t)) == v:
                return False
        return True

    def dfs(k):
        if k == len(cells):
            res.append(dict(f))
            return
        x, y, z = cells[k]
        forced = None
        if y == 0 and z == 0:
            forced = x
        elif x == 0 and z == 0:
            forced = y
        elif x == 0 and y == 0:
            forced = z
        for v in ([forced] if forced is not None else range(q)):
            if ok(x, y, z, v):
                f[(x, y, z)] = v
                dfs(k + 1)
                del f[(x, y, z)]
    dfs(0)
    return res


def wuerfel_fastebene(f, q):
    return Fastebene([(x, y, z, f[(x, y, z)]) for x, y, z in product(range(q), repeat=3)], q)
