#!/usr/bin/env python3
"""q = 4, ohne Huellenbedingung: Tauschsuche (simulierte Abkuehlung), maximiere L(S) bei festem |S|.

Zustand: geradeneinfaches blockierendes S in [4]^6. Zug: entferne p in S und fuege ein Loch x != p hinzu (g(x) = 0 nach
dem Entfernen), das alle Flaechen trifft, die nur p blockierte. Der Zug erhaelt geradeneinfach und blockierend.
L wird inkrementell gefuehrt: Entfernen  dL = 1 + Summe_{y ~ p} (h(g_y - 1) - h(g_y)),
                              Hinzufuegen dL = -1 + Summe_{y ~ x} (h(g_y + 1) - h(g_y)).
Am Ende wird L mit lv_core.analyse exakt nachgerechnet.
Aufruf: python3 tausch_q4.py start.txt Zuege Seed
"""
import math
import random
import sys
from itertools import combinations

import numpy as np

from lv_core import analyse, fmt, h, params

q = 4
n, B, Q, J = params(q)
N = q ** n
W = [q ** (n - 1 - i) for i in range(n)]  # Gewichte passend zu np.ravel_multi_index (C-Ordnung)


def digits(k):
    return [(k // w) % q for w in W]


def main():
    start, moves, seed = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    rnd = random.Random(seed)
    rows = [tuple(map(int, l.split())) for l in open(start) if l.strip()]
    S = np.zeros(N, dtype=np.int8)
    for r in rows:
        S[np.ravel_multi_index(r, (q,) * n)] = 1
    nb = []        # Nachbarn je Punkt
    faces = []     # Flaechen-IDs je Punkt
    pairs = list(combinations(range(n), 2))
    for k in range(N):
        dg = digits(k)
        nb.append([k + (a - dg[i]) * W[i] for i in range(n) for a in range(q) if a != dg[i]])
        fl = []
        for pi, (i, j) in enumerate(pairs):
            key = 0
            for t in range(n):
                if t not in (i, j):
                    key = key * q + dg[t]
            fl.append(pi * q ** (n - 2) + key)
        faces.append(fl)
    fpts = [[] for _ in range(len(pairs) * q ** (n - 2))]
    for k in range(N):
        for f in faces[k]:
            fpts[f].append(k)
    fset = [set(fl) for fl in faces]
    fc = np.zeros(len(pairs) * q ** (n - 2), dtype=np.int64)
    g = np.zeros(N, dtype=np.int64)
    for k in np.flatnonzero(S):
        for f in faces[k]:
            fc[f] += 1
        for y in nb[k]:
            g[y] += 1
    g[S == 1] = n
    L = sum(h(int(g[x])) for x in range(N) if S[x] == 0)
    best = L
    bestS = S.copy()
    inS = [int(k) for k in np.flatnonzero(S)]
    pos = {k: t for t, k in enumerate(inS)}
    T0 = 20.0
    acc = 0
    for it in range(moves):
        T = T0 * (1 - it / moves) + 1e-3
        p = inS[rnd.randrange(len(inS))]
        priv = [f for f in faces[p] if fc[f] == 1]
        # Entfernen tentativ
        dL = 1
        for y in nb[p]:
            dL += h(int(g[y]) - 1) - h(int(g[y]))
        if priv:
            pool = [y for y in fpts[priv[0]] if y != p and S[y] == 0]
            pool = [y for y in pool if all(f in fset[y] for f in priv[1:])]
        else:
            pool = [y for y in nb[p]] + [rnd.randrange(N) for _ in range(8)]
        # Loch nach dem Entfernen: g_y == 0 oder (y Nachbar von p und g_y == 1)
        nbp = set(nb[p])
        cand = [y for y in pool if S[y] == 0 and y != p and (g[y] == 0 or (y in nbp and g[y] == 1))]
        if not cand:
            continue
        x = cand[rnd.randrange(len(cand))]
        # g nach dem Entfernen
        for y in nb[p]:
            g[y] -= 1
        g[p] = 0
        dL2 = -1
        for y in nb[x]:
            dL2 += h(int(g[y]) + 1) - h(int(g[y]))
        delta = dL + dL2
        if delta >= 0 or rnd.random() < math.exp(delta / T):
            S[p] = 0
            for f in faces[p]:
                fc[f] -= 1
            S[x] = 1
            for f in faces[x]:
                fc[f] += 1
            for y in nb[x]:
                g[y] += 1
            g[x] = n
            t = pos.pop(p)
            inS[t] = x
            pos[x] = t
            L += delta
            acc += 1
            if L > best:
                best = L
                bestS = S.copy()
        else:
            for y in nb[p]:
                g[y] += 1
            g[p] = n
    Sb = bestS.reshape((q,) * n).astype(np.uint8)
    r = analyse(Sb, q)
    assert r["geradeneinfach"] and r["blocking"] and r["L"] == best
    print(f"Start {start.split('/')[-1]} Zuege={moves} Seed={seed} angenommen={acc}: bestes {fmt(r)}")


if __name__ == "__main__":
    main()
