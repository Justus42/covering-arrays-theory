#!/usr/bin/env python3
"""Nachbearbeitung: streicht gierig Zeilen, deren t-Tupel alle mehrfach gedeckt sind
(bricht die Symmetrie). Aufruf: python3 reduziere.py <ein> <aus> <t> <v> [seed]"""
import sys, itertools, random
import numpy as np
ein, aus, t, v = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
seed = int(sys.argv[5]) if len(sys.argv) > 5 else 0
A = np.loadtxt(ein, dtype=np.int64, ndmin=2)
N, k = A.shape
S = list(itertools.combinations(range(k), t))
codes = np.zeros((N, len(S)), dtype=np.int64)
for si, cols in enumerate(S):
    c = np.zeros(N, dtype=np.int64)
    for j in cols:
        c = c * v + A[:, j]
    codes[:, si] = c + si * v ** t
cnt = np.bincount(codes.ravel(), minlength=len(S) * v ** t)
lebend = np.ones(N, dtype=bool)
order = list(range(N)); random.Random(seed).shuffle(order)
for r in order:
    if (cnt[codes[r]] >= 2).all():
        cnt[codes[r]] -= 1; lebend[r] = False
B = A[lebend]
np.savetxt(aus, B, fmt="%d")
print(f"{N} -> {B.shape[0]} Zeilen")
