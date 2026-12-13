"""Explizite Pseudoloesungen in A_q, exakt (rational) geprueft.  Obere Schranken fuer delta_pseudo.

(a) Duenne Familie: Code U = {x in L : g(x) = h(x) = 0} mit paarweise verschiedenen Paaren (g_i, h_i),
    also Mindestabstand >= 3 in den q+1 Koordinaten: keine D-Gerade enthaelt zwei Punkte von U.
    F = (q-1) auf N Punkten, w auf einem weiteren Punkt, sonst 0.  Dann E in {0, w, q-1},
    sum F = (q-1)N + w, ||F||^2 = (q-1)^2 N + w^2.
    Fassung P : N = (q^(q-2) - 1)/(q-1), w >= sqrt(q-1)  =>  delta = A/q - 1 + sqrt(q-1).
    Fassung P+: kleinstes (N, w) mit (q-1)^2 N + w^2 >= (1-1/q)A + (1-2/q)((q-1)N + w).
(b) q = 3: F = s(4*1_A + 1_B - 2*1_C) (aus dem Ecken-Aufstieg abgelesen), Geradensummen in {0, 9s},
    sum = 18s, ||F||^2 = 198 s^2  =>  s = 1/sqrt(33), delta = 18/sqrt(33) = 3.1334.
Aufruf: python3 konstruktion.py
"""
import itertools
from fractions import Fraction as Fr
import math
import numpy as np
import aq


def ratceil_sqrt(x, den=10 ** 6):
    """kleinste rationale Zahl r = a/den mit r^2 >= x (x rational)."""
    a = math.isqrt(int(x * den * den))
    while Fr(a, den) ** 2 < x:
        a += 1
    return Fr(a, den)


def full_coords(a, X):
    last = np.zeros(X.shape[0], dtype=np.int64)
    for i in range(a.q):
        last = a.F.add[last, X[:, i]]
    return np.concatenate([X, a.F.neg[last][:, None]], axis=1)


def code_U(a):
    q, F = a.q, a.F
    pairs = list(itertools.product(range(q), repeat=2))[:q + 1]
    g = np.array([p[0] for p in pairs]); h = np.array([p[1] for p in pairs])
    # auf L: Form-Wert = sum_i g_i x_i ueber alle q+1 Koordinaten
    Xf = full_coords(a, a.P)
    gv = np.zeros(a.n, dtype=np.int64); hv = np.zeros(a.n, dtype=np.int64)
    for i in range(q + 1):
        gv = F.add[gv, F.mul[g[i], Xf[:, i]]]
        hv = F.add[hv, F.mul[h[i], Xf[:, i]]]
    U = np.flatnonzero((gv == 0) & (hv == 0))
    return U, Xf


def check_sparse(q, fass, full_line_check):
    a = aq.Aq(q)
    A = a.A
    U, Xf = code_U(a)
    assert len(U) == q ** (q - 2), len(U)
    tgt0 = Fr(q - 1, q) * A
    if fass == "P":
        N = (q ** (q - 2) - 1) // (q - 1)
        w = ratceil_sqrt(tgt0 - N * (q - 1) ** 2)
    else:
        best = None
        for N in range(0, q ** (q - 2)):
            # kleinstes w in [0, q-1] mit (q-1)^2 N + w^2 - (1-2/q) w >= tgt0 + (1-2/q)(q-1)N
            rhs = tgt0 + Fr(q - 2, q) * (q - 1) * N - (q - 1) ** 2 * N
            # w^2 - b w - rhs >= 0, b = (q-2)/q
            b = Fr(q - 2, q)
            disc = b * b + 4 * rhs
            if disc < 0:
                w = Fr(0)
            else:
                w = (b + ratceil_sqrt(disc, 10 ** 7)) / 2
                if w < 0: w = Fr(0)
            if w <= q - 1:
                dl = (q - 1) * N + w
                if best is None or dl < best[0]:
                    best = (dl, N, w)
                if w == 0: break
        _, N, w = best
    supp = U[:N + 1]
    wts = [Fr(q - 1)] * N + [w]
    # Mindestabstand >= 3 auf dem Traeger
    S = Xf[supp]
    mind = q + 1
    for i in range(len(S)):
        dd = (S[i + 1:] != S[i]).sum(axis=1)
        if len(dd): mind = min(mind, dd.min())
    dl = sum(wts); nrm = sum(x * x for x in wts)
    tgt = tgt0 + (Fr(q - 2, q) * dl if fass == "P+" else 0)
    ok_lines = None
    if full_line_check:
        Fv = {int(p): wt for p, wt in zip(supp, wts)}
        ok_lines = True
        for L in a.lines:
            for row in L:
                e = sum(Fv.get(int(x), Fr(0)) for x in row)
                if e < 0 or e > q - 1:
                    ok_lines = False
    print(f"q={q} {fass:2s}: N={N} w={float(w):.6f}  delta={float(dl):.6f}  ||F||^2-Ziel={float(nrm-tgt):.3e} (>=0: {nrm >= tgt})"
          f"  Mindestabstand Traeger={mind}  alle Geraden geprueft: {ok_lines}"
          f"  delta/(A/q)={float(dl)/(A/q):.4f}  delta/(A/q^2)={float(dl)/(A/q**2):.3f}")


for q in (3, 4, 5):
    for fass in ("P", "P+"):
        check_sparse(q, fass, True)
check_sparse(7, "P", False)
check_sparse(7, "P+", False)

# (b) q = 3
a = aq.Aq(3)
Xf = full_coords(a, a.P)
four = {(1, 0, 0, 2), (2, 0, 0, 1), (2, 2, 0, 2), (0, 1, 1, 1), (1, 1, 1, 0), (0, 2, 1, 0), (2, 0, 2, 2), (0, 1, 2, 0), (1, 2, 2, 1)}
one = {(0, 0, 0, 0), (0, 1, 0, 2), (2, 1, 0, 0), (0, 0, 1, 2), (2, 0, 1, 0), (2, 1, 1, 2)}
G = np.zeros(a.n, dtype=np.int64)
for i in range(a.n):
    t = tuple(int(v) for v in Xf[i])
    G[i] = 4 if t in four else (1 if t in one else -2)
E = np.concatenate([G[L].sum(axis=1) for L in a.lines])
# s rational mit s^2 * 198 >= 6, also s >= 1/sqrt(33): s = 1/r mit r <= sqrt(33)
r = Fr(math.isqrt(33 * 10 ** 18), 10 ** 9)
assert r * r <= 33
s = 1 / r
dl = s * int(G.sum()); nrm = s * s * int((G * G).sum())
print(f"\nq=3 Muster G: Werte {sorted(set(G.tolist()))}, Geradensummen {sorted(set(E.tolist()))}, sum G={G.sum()}, ||G||^2={(G*G).sum()}")
print(f"  s = {float(s):.9f}: max E = {float(s*E.max()):.6f} <= 2: {s*E.max() <= 2}, min E >= 0: {E.min() >= 0}, "
      f"||F||^2 = {float(nrm):.9f} >= 6: {nrm >= 6}, delta = {float(dl):.9f} (18/sqrt(33) = {18/math.sqrt(33):.9f})")
