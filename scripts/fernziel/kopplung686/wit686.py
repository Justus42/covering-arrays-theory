#!/usr/bin/env python3
"""Direct recount of the witnesses printed by enum686 (A encoding: plane x = 48-bit word,
byte y = row y, bit z).  Counts Z, r, T, V1 over all 3q planes, 3q^2 lines and q^3 points of
[q]^3 (no projection formulas), checks hole-freeness, the identity (I_q) and the printed 2L.
Usage: python3 wit686.py FILE [FILE ...]"""
import re, sys
from itertools import product
for fn in sys.argv[1:]:
    for line in open(fn):
        if 'witness' not in line or 'min2L=-1' in line: continue
        q = int(re.search(r'q=(\d+)', line)[1]); k = int(re.search(r' k=(\d+)', line)[1])
        m2 = int(re.search(r'min2L=(-?\d+)', line)[1])
        ws = [int(x, 16) for x in line.split('witness ')[1].split()]
        S = {(x, y, z) for x, w in enumerate(ws) for y, z in product(range(q), repeat=2) if w >> (8 * y + z) & 1}
        assert len(S) == q + k, (fn, k, len(S))
        Z = r = 0
        for i in range(3):
            j, h = [a for a in range(3) if a != i]
            for v in range(q):
                P = [p for p in S if p[i] == v]; assert P, 'hole'
                Z += (q + 1) * len(P) - q - len({p[j] for p in P}) * len({p[h] for p in P})
            for a, b in product(range(q), repeat=2):
                r += max(0, sum(1 for p in S if p[j] == a and p[h] == b) - 1)
        T = V1 = 0
        for w in product(range(q), repeat=3):
            if w in S: continue
            t = sum(any(all(p[h] == w[h] for h in range(3) if h != i) for p in S) for i in range(3))
            T += t == 3; V1 += t == 1
        H = (q + 1) * (q + 2) // 2
        L = H * Z + 3 * q * (q + 1) // 2 * T - q * (q + 2) * r
        assert 2 * Z == 3 * (q + 1) * k - 3 * q * (q - 1) + q * r + V1 - 3 * T
        assert 2 * L == m2, (fn, k, 2 * L, m2)
        print(f"q={q} k={k} Z={Z} r={r} T={T} V1={V1} L={L} target Hqk={H*q*k} slack={L-H*q*k}  OK")
