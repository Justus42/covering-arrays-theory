#!/usr/bin/env python3
"""Kleine Modelle: CA(N; q, q+2, q) per simuliertem Abkuehlen (nur std).

Kostenfunktion = Zahl ungetroffener 2-Flaechen in [q]^(q+2).  Fester Seed,
feste Zugzahl; schreibt das Array, wenn die Kosten 0 erreichen.
Nur Modellmaterial fuer naben_check.py, kein Tabellenanspruch.

Aufruf: python3 sa_small.py q N seed moves out.txt
"""
import sys, random, math
from itertools import combinations


def main(q, N, seed, moves, out):
    n = q + 2
    rnd = random.Random(seed)
    O = list(combinations(range(n), 2))
    pw = [q ** e for e in range(n)]

    def keys(x):
        res = []
        for oi, (i, j) in enumerate(O):
            k = 0
            for h in range(n):
                if h != i and h != j:
                    k = k * q + x[h]
            res.append(oi * q ** q + k)
        return res
    cnt = [0] * (len(O) * q ** q)
    S = [[rnd.randrange(q) for _ in range(n)] for _ in range(N)]
    K = [keys(x) for x in S]
    for ks in K:
        for k in ks:
            cnt[k] += 1
    cost = sum(1 for c in cnt if c == 0)
    T0 = 0.6
    for it in range(moves):
        if cost == 0:
            break
        T = T0 * (1 - it / moves) + 1e-3
        r = rnd.randrange(N); h = rnd.randrange(n); v = rnd.randrange(q)
        old = S[r][h]
        if v == old:
            continue
        S[r][h] = v
        nk = keys(S[r])
        delta = 0
        for k in K[r]:
            cnt[k] -= 1
            if cnt[k] == 0:
                delta += 1
        for k in nk:
            if cnt[k] == 0:
                delta -= 1
            cnt[k] += 1
        if delta <= 0 or rnd.random() < math.exp(-delta / T):
            K[r] = nk; cost += delta
        else:
            for k in nk:
                cnt[k] -= 1
            for k in K[r]:
                cnt[k] += 1
            S[r][h] = old
    print(f"q={q} N={N} seed={seed} moves={moves} cost={cost}")
    if cost == 0:
        with open(out, "w") as f:
            for x in S:
                f.write(" ".join(map(str, x)) + "\n")


if __name__ == "__main__":
    q, N, seed, moves = map(int, sys.argv[1:5])
    main(q, N, seed, moves, sys.argv[5])
