"""Gemeinsamer Kern fuer die Lage A_q (voller Rang).

H = L = {x in F_q^(q+1) : sum x_i = 0}, dargestellt durch die ersten q Koordinaten
(x_(q+1) = -sum).  D = {e_i - e_j}, k = q(q+1)/2 Richtungen, A = q^(q-1) Geraden je Richtung.
Formen f in F_q^(q+1)/<1>, normiert durch f_(q+1) = 0, also f in F_q^q mit f(x) = sum_(i<=q) f_i x_i.
m(f) = sum_c C(n_c, 2), n_c = #{i <= q+1 : f_i = c}.

Koerperelemente sind Codes 0..q-1.  q prim: Restklassen.  q = 4: F_2[w]/(w^2+w+1),
Code a0 + 2 a1 <-> a0 + a1 w, Addition = XOR.
"""
import itertools
import numpy as np


class GF:
    def __init__(self, q):
        self.q = q
        if q in (2, 3, 5, 7, 11, 13):
            self.p, self.e = q, 1
            add = [[(a + b) % q for b in range(q)] for a in range(q)]
            mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        elif q == 4:
            self.p, self.e = 2, 2
            add = [[a ^ b for b in range(4)] for a in range(4)]
            mul = [[0] * 4 for _ in range(4)]
            for a in range(4):
                for b in range(4):
                    x, y, c = a, b, 0
                    while y:
                        if y & 1:
                            c ^= x
                        y >>= 1
                        x <<= 1
                        if x & 4:
                            x ^= 7
                    mul[a][b] = c
        else:
            raise ValueError(q)
        self.add = np.array(add, dtype=np.int64)
        self.mul = np.array(mul, dtype=np.int64)
        self.neg = np.array([next(b for b in range(q) if add[a][b] == 0) for a in range(q)])
        # absolute Spur -> Realteil des kanonischen additiven Charakters
        if self.e == 1:
            self.chi = np.cos(2 * np.pi * np.arange(q) / q)
        else:  # q = 4: Tr(a0 + a1 w) = a1
            self.chi = np.array([1.0, 1.0, -1.0, -1.0])
        # Frobenius a -> a^p
        frob = []
        for a in range(q):
            r = 1
            for _ in range(self.p):
                r = mul[r][a]
            frob.append(r)
        self.frob = np.array(frob)

    def affine_galois(self):
        """Alle Abbildungen c -> a*phi(c) + b (a != 0, phi Galois) als Arrays."""
        q = self.q
        maps = []
        phis = [np.arange(q)]
        cur = np.arange(q)
        for _ in range(self.e - 1):
            cur = self.frob[cur]
            phis.append(cur.copy())
        for phi in phis:
            for a in range(1, q):
                for b in range(q):
                    maps.append(self.add[self.mul[a, phi], b])
        return maps


class Aq:
    def __init__(self, q):
        self.q = q
        self.F = GF(q)
        self.d = q
        self.n = q ** q            # Punkte von H
        self.A = q ** (q - 1)
        self.k = q * (q + 1) // 2
        F = self.F
        # Punkte: Ziffern (Basis q) = Koordinaten x_1..x_q
        idx = np.arange(self.n)
        self.P = np.stack([(idx // q ** i) % q for i in range(q)], axis=1)   # n x q
        self.pw = q ** np.arange(q)
        # Richtungen v = e_i - e_j, i<j<=q+1, in den ersten q Koordinaten
        dirs, pairs = [], []
        for i in range(q + 1):
            for j in range(i + 1, q + 1):
                v = np.zeros(q, dtype=np.int64)
                if i < q:
                    v[i] = 1
                if j < q:
                    v[j] = F.neg[1]
                dirs.append(v)
                pairs.append((i, j))
        self.dirs, self.pairs = dirs, pairs
        # Geraden: lines[v] = Array (A, q) von Punktindizes
        self.lines = []
        for v in dirs:
            pts = []
            for t in range(q):
                tv = F.mul[t, v]
                pts.append(self.index(F.add[self.P, tv[None, :]]))
            pts = np.stack(pts, axis=1)               # n x q, Zeile = Gerade durch x
            rep = pts.min(axis=1)
            _, first = np.unique(rep, return_index=True)
            L = np.sort(pts[first], axis=1)
            assert L.shape == (self.A, q)
            self.lines.append(L)

    def index(self, X):
        return (X * self.pw).sum(axis=-1)

    def vsub(self, X, Y):
        return self.F.add[X, self.F.neg[Y]]

    def form_values(self, Fm, Z):
        """f(z) fuer Formen Fm (a x q) und Punkte Z (b x q): a x b Codes."""
        F = self.F
        out = np.zeros((Fm.shape[0], Z.shape[0]), dtype=np.int64)
        for i in range(self.q):
            out = F.add[out, F.mul[Fm[:, i][:, None], Z[:, i][None, :]]]
        return out

    def m_of(self, f):
        full = list(f) + [0]
        from collections import Counter
        return sum(c * (c - 1) // 2 for c in Counter(full).values())

    def form_orbits(self):
        """Bahnen der Formen unter S_(q+1) x A Gamma L(1,q) (Werte).  Rueckgabe: label (n,), reps."""
        q = self.q
        maps = self.F.affine_galois()
        labels = np.empty(self.n, dtype=np.int64)
        canon = {}
        reps = []
        for fi in range(self.n):
            full = list(self.P[fi]) + [0]
            cnt = np.bincount(full, minlength=q)
            key = min(tuple(cnt[np.argsort(g)]) for g in maps)   # n_(g^-1(c))
            # Hinweis: cnt[argsort(g)][c'] = cnt[g^-1(c')]
            if key not in canon:
                canon[key] = len(reps)
                reps.append(fi)
            labels[fi] = canon[key]
        self.orb_label = labels
        self.orb_reps = reps
        self.orb_size = np.bincount(labels)
        self.orb_m = np.array([self.m_of(self.P[r]) for r in reps])
        self.orb_key = [None] * len(reps)
        for key, o in canon.items():
            self.orb_key[o] = key
        return labels

    def K_matrix(self):
        """K[O, z] = sum_(f in O) Re chi(f(z))  (ganzzahlig, weil O unter F_q^* abgeschlossen)."""
        if not hasattr(self, "orb_label"):
            self.form_orbits()
        nO = len(self.orb_reps)
        K = np.zeros((nO, self.n))
        B = 625 if self.q == 5 else self.n
        for s in range(0, self.n, B):
            fv = self.form_values(self.P[s:s + B], self.P)        # B x n
            ch = self.F.chi[fv]
            np.add.at(K, self.orb_label[s:s + B], ch)
        Kr = np.rint(K)
        assert np.abs(K - Kr).max() < 1e-6
        self.K = Kr.astype(np.int64)
        return self.K
