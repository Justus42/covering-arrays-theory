"""Kern fuer die Grad-4-Relaxation (Lasserre-Stufe 2) in der vollen Lage A_q.

H = {x in F_q^(q+1) : sum x = 0}, n = q^q Punkte, Geraden a + F_q v, v in D = {e_i - e_j}.
Variablen x_p (p in H), 1_W = x.  Momente y(S) = L(prod_{p in S} x_p) fuer Multimengen |S| <= 4,
gemittelt ueber G = Translationen x (S_(q+1) x F_q^* x Gal): y haengt nur von der G-Bahn von S ab.

Modi:
  'bin'  : x_p in {0,1} (Fassung R): Mengen statt Multimengen.
  'real' : x_p reell (Fassung P+): Multimengen.
"""
import ctypes
import itertools
import os
import subprocess

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))


class GF:
    def __init__(self, q):
        self.q = q
        if q in (2, 3, 5, 7):
            self.p, self.e = q, 1
            add = [[(a + b) % q for b in range(q)] for a in range(q)]
            mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        elif q == 4:  # F_2[w]/(w^2+w+1), Code a0 + 2 a1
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
        frob = []
        for a in range(q):
            r = 1
            for _ in range(self.p):
                r = mul[r][a]
            frob.append(r)
        self.frob = np.array(frob)
        # Spur nach F_p (als ganze Zahl 0..p-1)
        if self.e == 1:
            self.tr = np.arange(q)
        else:
            self.tr = np.array([0, 0, 1, 1])   # Tr(a0 + a1 w) = a1

    def lin_maps(self):
        """c -> a * phi(c), a != 0, phi Galois."""
        q = self.q
        phis = [np.arange(q)]
        cur = np.arange(q)
        for _ in range(self.e - 1):
            cur = self.frob[cur]
            phis.append(cur.copy())
        out = []
        for phi in phis:
            for a in range(1, q):
                out.append(self.mul[a, phi])
        return out


class Lage:
    def __init__(self, q):
        self.q = q
        self.F = F = GF(q)
        self.n = q ** q
        self.A = q ** (q - 1)
        self.k = q * (q + 1) // 2
        idx = np.arange(self.n)
        P = np.stack([(idx // q ** i) % q for i in range(q)], axis=1)
        last = np.zeros(self.n, dtype=np.int64)
        for i in range(q):
            last = F.add[last, P[:, i]]
        self.P = np.concatenate([P, F.neg[last][:, None]], axis=1)   # n x (q+1)
        self.pw = q ** np.arange(q)
        # Additionstabelle der Punkte
        self.padd = np.empty((self.n, self.n), dtype=np.int32)
        for a in range(self.n):
            self.padd[a] = self.index(F.add[self.P[a][None, :q], self.P[:, :q]])
        self.pneg = self.index(F.neg[self.P[:, :q]])
        self._lib = None

    def index(self, X):
        return (X[..., :self.q] * self.pw).sum(axis=-1)

    def dir_vec(self, i, j):
        v = np.zeros(self.q + 1, dtype=np.int64)
        v[i] = 1
        v[j] = self.F.neg[1]
        return v

    def line0(self, i=0, j=None):
        """Punkte der Geraden F_q (e_i - e_j) durch 0."""
        if j is None:
            j = self.q
        v = self.dir_vec(i, j)
        return np.array([self.index(self.F.mul[t, v]) for t in range(self.q)])

    # ---------- Kanonisierung (C) ----------
    def lib(self):
        if self._lib is None:
            so = os.path.join(HERE, "canon.so")
            src = os.path.join(HERE, "canon.c")
            if not os.path.exists(so) or os.path.getmtime(so) < os.path.getmtime(src):
                subprocess.check_call(["gcc", "-O2", "-shared", "-fPIC", "-o", so, src])
            L = ctypes.CDLL(so)
            q = self.q
            maps = np.array(self.F.lin_maps(), dtype=np.int32).ravel()
            self._keep = [np.ascontiguousarray(self.F.add.ravel(), dtype=np.int32),
                          np.ascontiguousarray(self.F.neg, dtype=np.int32),
                          np.ascontiguousarray(maps, dtype=np.int32),
                          np.ascontiguousarray(self.P.ravel(), dtype=np.int32)]
            ptr = lambda a: a.ctypes.data_as(ctypes.c_void_p)
            L.setup(ctypes.c_int(q), ptr(self._keep[0]), ptr(self._keep[1]), ptr(self._keep[2]),
                    ctypes.c_int(len(maps) // q), ptr(self._keep[3]))
            L.canon_many.argtypes = [ctypes.c_void_p, ctypes.c_int64, ctypes.c_int, ctypes.c_void_p]
            self._lib = L
        return self._lib

    def canon(self, tups, binary):
        """tups: int array (..., 4) mit -1 fuer leer.  Rueckgabe uint64-Codes gleicher Form (...)."""
        t = np.ascontiguousarray(tups, dtype=np.int32).reshape(-1, 4)
        out = np.empty(t.shape[0], dtype=np.uint64)
        self.lib().canon_many(t.ctypes.data, t.shape[0], 1 if binary else 0, out.ctypes.data)
        return out.reshape(np.shape(tups)[:-1])
