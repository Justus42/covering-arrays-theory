#!/usr/bin/env python3
"""Zeugenfilter LOCH / GERADEN-DICHOTOMIE / CLIQUEN-PARKETT (Auftrag IDEEN-FERN, 08.12.2026). Exakt; numpy.

Fuer A in [q]^n (n = t + 2), B = q^t, d = |A| - B, J = C(n,2), V = q^n - |A|:
  D(w)  = Zahl der Richtungen i, in denen die Gerade durch w einen Punkt von A traegt (w nicht in A)
  H_0   = #{w nicht in A : D(w) = 0}      (Loecher: Hamming-Abstand >= 2 zu A)
  T     = Summe D(w) >= n((q-1)B - d);  C = Summe C(D(w),2) = Summe_F (a_F b_F - m_F) <= q J d   (D9)
  LOCH: Summe (D-1)_+ = T - V + H_0 <= C, also  d (qJ + n - 1) >= B (n(q-1) + 1 - q^2) + H_0.
  GERADEN: L_j = volle Geraden in Richtung j; fuer F = {j,k}: d >= (q-1)(|pi_F(L_j)| + |pi_F(L_k)|).
  Flaechen: Verteilung von m_F; Anteil der Flaechen mit m_F = 0 (Nicht-Arrays wie C_lin), je Orientierung.
Aufruf: python3 scripts/fernziel/fern/array_statistik.py NAME:q:DATEI ... | clin:q
"""
import gzip
import itertools
import sys
from math import comb

import numpy as np


def load(path, q, n=None):
    op = gzip.open if path.endswith(".gz") else open
    rows = [tuple(int(x) for x in ln.split()) for ln in op(path, "rt") if ln.strip()]
    n = len(rows[0])
    A = np.zeros((q,) * n, dtype=bool)
    for r in rows:
        A[r] = True
    return A, len(rows)


def clin(q):
    """Linearer [q+2, q]-Code ueber F_q (q prim oder q = 4): Pruefspalten (1,a) fuer a in F_q, (0,1), und (0,1) doppelt."""
    n = q + 2
    cols = [(1, a) for a in range(q)] + [(0, 1), (0, 1)]
    A = np.zeros((q,) * n, dtype=bool)
    idx = np.indices((q,) * n)
    if q == 4:  # F_4 = F_2[z]/(z^2+z+1), Code b0 + 2 b1; Addition = XOR
        mul = np.array([[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]])
        s0 = np.zeros((q,) * n, dtype=np.int64)
        s1 = np.zeros((q,) * n, dtype=np.int64)
        for i in range(n):
            s0 ^= mul[cols[i][0]][idx[i]]
            s1 ^= mul[cols[i][1]][idx[i]]
    else:
        s0 = sum(idx[i] * cols[i][0] for i in range(n)) % q
        s1 = sum(idx[i] * cols[i][1] for i in range(n)) % q
    A[(s0 == 0) & (s1 == 0)] = True
    return A, int(A.sum())


def stats(name, A, q):
    n = A.ndim
    N = int(A.sum())
    B, J = q ** (n - 2), comb(n, 2)
    d, V = N - B, q**n - N
    Dm = np.zeros(A.shape, dtype=np.int32)
    cnt = []
    for i in range(n):
        c = A.sum(axis=i)
        cnt.append(c)
        Dm += np.expand_dims(c > 0, i)
    Dout = Dm[~A]
    hist = np.bincount(Dout, minlength=n + 1)
    H0, T = int(hist[0]), int(Dout.sum())
    C = int((Dout.astype(np.int64) * (Dout - 1) // 2).sum())
    plus = int(np.maximum(Dout - 1, 0).sum())
    # Flaechen
    C2, empty, mh, empt_or = 0, 0, {}, {}
    for j, k in itertools.combinations(range(n), 2):
        m = A.sum(axis=(j, k))
        a = A.any(axis=k).sum(axis=j)  # belegte Werte von x_j? -> Zahl belegter Geraden in Richtung k je Flaeche
        b = A.any(axis=j).sum(axis=k - 1)
        C2 += int((a * b - m).sum())
        e = int((m == 0).sum())
        empty += e
        if e:
            empt_or[(j, k)] = e
        for v, c in zip(*np.unique(m, return_counts=True)):
            mh[int(v)] = mh.get(int(v), 0) + int(c)
    # volle Geraden
    full = [c == q for c in cnt]
    nfull = [int(f.sum()) for f in full]
    worst = 0
    for j, k in itertools.combinations(range(n), 2):
        pj = int(full[j].any(axis=k - 1).sum())  # full[j] hat Achse j entfernt; Achse k liegt bei k-1
        pk = int(full[k].any(axis=j).sum())
        worst = max(worst, (q - 1) * (pj + pk))
    rhs_loch = B * (n * (q - 1) + 1 - q * q) + H0
    lhs_loch = d * (q * J + n - 1)
    u = q ** (n - 3)
    print("== %s: q=%d n=%d t=%d N=%d d=%d (%.3f u; u=q^(t-1)=%d) leere Flaechen=%d %s" % (
        name, q, n, n - 2, N, d, d / u, u, empty, ("Orientierungen: %s" % empt_or) if empty else "(Array deckt alle 2-Flaechen)"))
    print("   D-Histogramm (w nicht in A) D=0..n: %s | H_0=%d (%.4f von q^n) | T=%d >= n((q-1)B-d)=%d: %s" % (
        hist.tolist(), H0, H0 / q**n, T, n * ((q - 1) * B - d), T >= n * ((q - 1) * B - d)))
    print("   C=%d (Flaechenprobe %d, gleich=%s) | qJd=%d | eta=C/(Jd)=%s | D9 C<=qJd: %s" % (
        C, C2, C == C2, q * J * d, ("%.3f" % (C / (J * d))) if d > 0 else "-", C <= q * J * d))
    print("   LOCH: Summe(D-1)_+=%d = T-V+H_0=%d: %s | d(qJ+n-1)=%d >= B(n(q-1)+1-q^2)+H_0=%d: %s | Anteil H_0 an rechter Seite %.3f | d_min aus LOCH=%.1f (ohne H_0: %.1f)" % (
        plus, T - V + H0, plus == T - V + H0, lhs_loch, rhs_loch, lhs_loch >= rhs_loch,
        H0 / rhs_loch if rhs_loch > 0 else 0.0, rhs_loch / (q * J + n - 1), (rhs_loch - H0) / (q * J + n - 1)))
    print("   ROBUST (leere Flaechen E erlaubt): d(qJ+n-1) + qE = %d >= B(n(q-1)+1-q^2) + H_0 = %d: %s%s" % (
        lhs_loch + q * empty, rhs_loch, lhs_loch + q * empty >= rhs_loch, " (Gleichheit)" if lhs_loch + q * empty == rhs_loch else ""))
    print("   GERADEN: volle Geraden je Richtung %s | max_F (q-1)(|pi_F L_j|+|pi_F L_k|)=%d <= d=%d: %s (Anteil %.3f)" % (
        nfull, worst, d, worst <= d, worst / d if d > 0 else 0.0))
    print("   Flaechengroessen m_F: %s" % dict(sorted(mh.items())))
    sys.stdout.flush()


def main():
    for arg in sys.argv[1:]:
        p = arg.split(":")
        if p[0] == "clin":
            q = int(p[1])
            A, N = clin(q)
            stats("C_lin(q=%d) [kein Array; Hinderniszeuge]" % q, A, q)
        else:
            A, N = load(p[2], int(p[1]))
            stats(p[0], A, int(p[1]))


if __name__ == "__main__":
    main()
