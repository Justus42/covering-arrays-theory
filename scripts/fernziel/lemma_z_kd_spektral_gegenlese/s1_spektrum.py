#!/usr/bin/env python3
"""Lemma und Satz S1 (LEMMA_Z_KD_NEON.md §2-3).

(1) Eigenwerte: (q^2-q+2) + 2 K_1(w) + 2 K_2(w) = q^2 (q-w)(q+1-w) fuer alle 0 <= w <= q+2, q = 2 ... 60 (exakt);
    K_1(q) = q-2, K_1(q+1) = -2, keine K_1(w) in (-2, q-2).
(2) Spektrum E_w(K) = Summe_{chi vom Gewicht w} |Summe_x 1_K(x) chi(x)|^2 (DFT ueber Z_q^(q+2)) fuer alle Codes K
    aus den Zeugenverzeichnissen (q = 3, 4, 5): Identitaet aus Satz S1
        Summe_{w=1}^{q-1} (q-w)(q+1-w) E_w + 2 E_{q+2} = |K| (q(q+1) U - 2(q-1) B)
    (Rundung auf ganze Zahlen, Abweichung angegeben) und bei q = 3, |K| = 18: E_1 = E_2 = E_5 = 0.
"""
from math import comb
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
FZ = HERE.parents[0]


def kraw(n, q, i, w):
    return sum((-1) ** j * (q - 1) ** (i - j) * comb(w, j) * comb(n - w, i - j) for j in range(0, i + 1))


def load(path):
    return [tuple(int(x) for x in l.split()) for l in Path(path).read_text().split("\n") if l.strip()]


def spektrum(q, K):
    n = q + 2
    f = np.zeros((q,) * n)
    for r in K:
        f[r] = 1
    F = np.fft.fftn(f)
    P = np.abs(F) ** 2
    grids = np.indices((q,) * n)
    wt = (grids != 0).sum(axis=0)
    return [float(P[wt == w].sum()) for w in range(n + 1)]


def main():
    bad = 0
    for q in range(2, 61):
        n = q + 2
        for w in range(n + 1):
            if (q * q - q + 2) + 2 * kraw(n, q, 1, w) + 2 * kraw(n, q, 2, w) != q * q * (q - w) * (q + 1 - w):
                bad += 1
        k1 = [kraw(n, q, 1, w) for w in range(n + 1)]
        if k1[q] != q - 2 or k1[q + 1] != -2 or any(-2 < v < q - 2 for v in k1):
            bad += 1
    print(f"Lemma: Eigenwertformel und Spektralluecke fuer q = 2..60 geprueft, Abweichungen: {bad}")
    files = sorted((FZ / "lemma_z_kd" / "witness").glob("*_K.txt")) + sorted((FZ / "lemma_z_fc0" / "witness").glob("*_K.txt"))
    maxdev = 0.0
    for f in files:
        q = int(f.name[1])
        K = sorted(set(load(f)))
        B = q ** q
        E = spektrum(q, K)
        lhs = sum((q - w) * (q + 1 - w) * E[w] for w in range(1, q)) + 2 * E[q + 2]
        rhs = len(K) * (q * (q + 1) * (B - len(K)) - 2 * (q - 1) * B)
        dev = abs(lhs - rhs)
        maxdev = max(maxdev, dev)
        extra = ""
        if q == 3 and len(K) == 18:
            extra = " | " + " ".join(f"E_{w}={'0 (< 1e-6)' if abs(E[w]) < 1e-6 else E[w]}" for w in (1, 2, 5))
        print(f"    {f.parent.parent.name}/{f.name}: q={q} |K|={len(K)} S1: links={lhs:.1f} rechts={rhs}{extra}")
    print(f"Satz S1: {len(files)} Codes, groesste Abweichung links/rechts {'< 1e-6' if maxdev < 1e-6 else maxdev} (Gleitkomma-DFT)")


if __name__ == "__main__":
    main()
