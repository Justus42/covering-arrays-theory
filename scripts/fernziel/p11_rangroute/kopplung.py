#!/usr/bin/env python3
"""Kopplungslemma: Relationen zweier Zweierschnitte durch eine gemeinsame Gerade.

Sei D ein OA(p^3; 3, m, p). N = N(i,a) (Schicht c_i = a) und N' = N(i',a') sind (m-1)-Netze mit den m-2
gemeinsamen Klassen C. Die Einschraenkung auf C ist auf V_0 injektiv, und beide Bilder U, U' liegen im Raum
Lambda der Tupel (f_j)_{j in C} mit Summe 0 je Klasse (modulo Konstanten) und Summe_j f_j(c_j) konstant auf der
gemeinsamen Geraden; dim Lambda = (m-3)(p-2). Also dim(U n U') >= v + v' - (m-3)(p-2).

Kalibrierung am Reed-Solomon-Code (miquelsche Laguerre-Ebene fuer m = p+1): gemessen wird dim(U n U') und
die Dimension der Relationen von ganz D ohne die Spalten i, i'.
"""
import itertools, sys
import numpy as np
import netz as N


def rs_code(p, m):
    """Woerter: (f(0), ..., f(m-1)) bzw. bei m = p+1 zuletzt der Leitkoeffizient, f vom Grad <= 2."""
    words = []
    for a0 in range(p):
        for a1 in range(p):
            for a2 in range(p):
                w = [(a0 + a1 * x + a2 * x * x) % p for x in range(min(m, p))]
                if m == p + 1:
                    w.append(a2)
                words.append(tuple(w))
    return words


def slice_net(words, i, a):
    ws = [w for w in words if w[i] == a]
    cols = [j for j in range(len(words[0])) if j != i]
    return cols, [[w[j] for w in ws] for j in cols]


def restricted(cls, cols, C, p):
    """Bild von V (Relationen samt Konstanten) auf den Klassen C, plus alle Konstanten je Klasse von C."""
    K = N.kernel(N.inc(cls, p), p)
    idx = [cols.index(j) * p + s for j in C for s in range(p)]
    R = K[:, idx]
    const = np.zeros((len(C), len(C) * p), dtype=np.int64)
    for t in range(len(C)):
        const[t, t * p:(t + 1) * p] = 1
    return np.vstack([R, const])


def global_relations(words, C, p):
    """Relationen von ganz D auf den Spalten C, modulo Konstanten."""
    M = np.zeros((len(words), len(C) * p), dtype=np.int64)
    for r, w in enumerate(words):
        for t, j in enumerate(C):
            M[r, t * p + w[j]] = 1
    return len(C) * (p - 1) + 1 - N.rank(M, p)


def main():
    print("p | m | k = m-1 | v | dim Lambda = (m-3)(p-2) | erzwungen | gemessen dim(U n U') | globale Relationen auf C")
    for p, ms in ((7, (6, 7, 8)), (11, (8, 9, 10, 11, 12))):
        for m in ms:
            words = rs_code(p, m)
            i, a, i2, a2 = 0, 0, 1, 0
            cols1, n1 = slice_net(words, i, a)
            cols2, n2 = slice_net(words, i2, a2)
            assert N.is_net(n1, p) and N.is_net(n2, p)
            C = [j for j in range(m) if j not in (i, i2)]
            v1, v2 = N.v0(n1, p), N.v0(n2, p)
            A = restricted(n1, cols1, C, p)
            B = restricted(n2, cols2, C, p)
            ra, rb = N.rank(A, p), N.rank(B, p)
            assert ra == v1 + len(C) and rb == v2 + len(C)      # Injektivitaet der Einschraenkung
            rab = N.rank(np.vstack([A, B]), p)
            inter = ra + rb - rab - len(C)
            lam = (m - 3) * (p - 2)
            assert rab - len(C) <= lam
            print(f"{p} | {m} | {m-1} | {v1} | {lam} | {max(0, v1 + v2 - lam)} | {inter} | {global_relations(words, C, p)}")


if __name__ == "__main__":
    main()
