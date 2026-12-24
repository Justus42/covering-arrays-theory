#!/usr/bin/env python3
"""Zweiter Rechenweg fuer (E1), (E2) und F2 (Rohform) aus docs/fernziel/LEMMA_Z_FC0.md.

Unabhaengig von check.py geschrieben: alle Groessen direkt aus den Definitionen
(Hamming-Abstaende, Gruppierung per numpy), keine gemeinsamen Hilfsfunktionen
ausser dem Einlesen. K wird hier anders gewaehlt als in check.py (gierig in
lexikographischer Reihenfolge) bzw. aus witness/ gelesen.
"""
import sys
from fractions import Fraction as Fr
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FZ = ROOT / "scripts" / "fernziel"
BAD = [0, 0]


def ok(name, cond):
    BAD[0] += 1
    if not cond:
        BAD[1] += 1
        print("  FEHLER:", name)


def read(path):
    return np.array(sorted({tuple(map(int, ln.split())) for ln in Path(path).read_text().splitlines() if ln.strip()}))


def key(A, cols, q):
    out = np.zeros(len(A), dtype=np.int64)
    for c in cols:
        out = out * q + A[:, c]
    return out


def run(name, S, isK=None):
    q = S.shape[1] - 2
    n = q + 2
    J = comb(n, 2)
    B = q**q
    d = len(S) - B
    dist = (S[:, None, :] != S[None, :, :]).sum(axis=2)
    np.fill_diagonal(dist, 99)
    if dist.min() < 2:
        return
    for dr in combinations(range(n), 2):
        if len(np.unique(key(S, [c for c in range(n) if c not in dr], q))) != B:
            return
    if isK is None:  # gierig, lexikographisch
        isK = np.zeros(len(S), dtype=bool)
        blocked = np.zeros(len(S), dtype=bool)
        for t in range(len(S)):
            if not blocked[t]:
                isK[t] = True
                blocked |= dist[t] <= 2
    ok(f"{name}: K Code", not ((dist <= 2) & isK[:, None] & isK[None, :]).any())
    isR = ~isK
    PKR = int(((dist == 2) & isK[:, None] & isR[None, :]).sum())
    U = B - int(isK.sum())
    # Kugelbilanz: Summe (cov - 1)_+ ueber alle Woerter
    W = np.array(np.meshgrid(*[np.arange(q)] * n, indexing="ij")).reshape(n, -1).T
    cov = np.zeros(len(W), dtype=np.int64)
    for s in S:
        cov += (W != s).sum(axis=1) <= 1
    lhs = int(np.maximum(cov - 1, 0).sum())
    ok(f"{name}: N14", lhs == (q - 1) * B + (q * q + q - 1) * d + int((cov == 0).sum()))
    # Wuerfel
    sum_uk = 0
    cube_u = {}
    for T in combinations(range(n), 3):
        rest = [c for c in range(n) if c not in T]
        ids = key(S, rest, q)
        tot = np.bincount(ids, minlength=q**(q - 1))
        inK = np.bincount(ids[isK], minlength=q**(q - 1))
        ok(f"{name}: Wuerfel getroffen", tot.min() >= q and inK.max() <= q)
        sum_uk += int(((q - inK) * (tot - q)).sum())
        cube_u[T] = (rest, q - inK)
    # Flaechen
    sum_mY = 0
    P2 = 0
    for (i, j) in combinations(range(n), 2):
        rest = [c for c in range(n) if c not in (i, j)]
        ids = key(S, rest, q)
        m = np.bincount(ids, minlength=B)
        mR = np.bincount(ids[isR], minlength=B)
        P2 += int((mR * (mR - 1) // 2).sum())
        first = np.zeros(B, dtype=np.int64)
        first[ids[::-1]] = np.arange(len(S))[::-1]
        Y = np.zeros(B, dtype=np.int64)
        for l in rest:
            T = tuple(sorted((i, j, l)))
            crest, u = cube_u[T]
            Y += np.minimum(mR, u[key(S[first], crest, q)])
        sum_mY += int(((m - 1) * Y)[m >= 2].sum())
    ok(f"{name}: (E1)", Fr(lhs) <= Fr(5 * q - 4, q) * PKR + Fr(2 * sum_mY, q))
    ok(f"{name}: (E2)", (q - 1) * B <= 5 * PKR + Fr(6 * sum_uk, q))
    ok(f"{name}: Summe (m-1)Y <= 3 Summe u k", sum_mY <= 3 * sum_uk)
    # F2 Rohform
    nearK = np.zeros(len(W), dtype=bool)
    for s in S[isK]:
        nearK |= (W != s).sum(axis=1) <= 1
    cR = np.zeros(len(W), dtype=np.int64)
    inR = np.zeros(len(W), dtype=bool)
    for s in S[isR]:
        dd = (W != s).sum(axis=1)
        cR += dd == 1
        inR |= dd == 0
    hol = ~nearK & ~inR
    N = int(hol.sum())
    X = int(cR[hol].sum())
    ok(f"{name}: N, X", N == (q - 1) * (n * U - B) - d and X == n * (q - 1) * int(isR.sum()) - 2 * PKR)
    ok(f"{name}: Jensen und F2 roh", 4 * P2 * N >= X * (X - N) and 2 * q * J * d * N >= X * (X - N))
    print(f"{name}: N={len(S)} |K|={int(isK.sum())} P_KR={PKR} Summe(cov-1)+={lhs} Summe(m-1)Y={sum_mY} Summe uk={sum_uk} "
          f"(E1) rechts={float(Fr(5 * q - 4, q) * PKR + Fr(2 * sum_mY, q)):.1f}")


def main():
    MOD = FZ / "kriterium_b_naben/modelle"
    for name, path in [
        ("CA(33;3,5,3)", MOD / "CA_33_3_5_3_s1.txt"),
        ("CA(35;3,5,3)", FZ / "streifen_reparatur_dot/CA35.txt"),
        ("CA(45;3,5,3)+", FZ / "streifen_reparatur_dot/CA45-plus.txt"),
        ("CA(45;3,5,3)-", FZ / "streifen_reparatur_dot/CA45-minus.txt"),
    ]:
        run(name, read(path))
    wdir = HERE / "witness"
    for kf in sorted(wdir.glob("*_K.txt")):
        K = read(kf)
        for rf in sorted(wdir.glob(kf.name[:-6] + "_R_*.txt")):
            R = read(rf)
            S = np.concatenate([K, R])
            order = np.lexsort(S.T[::-1])
            isK = np.concatenate([np.ones(len(K), bool), np.zeros(len(R), bool)])[order]
            run(rf.name[:-4], S[order], isK)
    print(f"Kontrollen: {BAD[0]}, fehlgeschlagen: {BAD[1]}")


if __name__ == "__main__":
    main()
