#!/usr/bin/env python3
"""Zeugenfilter UNTERRAUM-LABELS (Auftrag IDEEN-FERN, 08.12.2026): Symbole = Teile einer Vektorraumpartition von F_2^m
mit gemischten Dimensionen. A = {b : es gibt c in C \\ 0 mit c_i in V_{b_i} fuer alle i}, C in (F_2^m)^n zufaellig linear,
dim C = (n-2)(m - d_min) + 1 (dann trifft A jede 2-Flaeche: Dimensionszaehlung).
Faelle: (m=3: eine Ebene + 4 Punkte, q = 5, n = 7), (m=4: 4 Ebenen eines Spreads + 3 Punkte, q = 7, n = 5),
Kontrolle (m=2: 3 Punkte, q = 3, n = 5 -- die Rang-Konstruktion fuer s = 2), (m=4: Spread, q = 5, n = 5).
Ausgabe: kleinstes |A| ueber die Proben, Zahl der allein durch die Dimension erzwungenen Woerter, Vergleichswerte.
Aufruf (Repo-Wurzel): python3 scripts/fernziel/fern/unterraum_labels.py [--out DIR] > docs/fernziel/fern/unterraum_labels.txt
"""
import argparse
import itertools
import os
import random
from math import comb

import numpy as np


def gf16_mul(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & 16:
            a ^= 0b10011
    return r


def partition(kind):
    """Liefert (m, part), part[v] = Index des Teils fuer v != 0, und die Dimensionen der Teile."""
    if kind == "punkte2":
        return 2, {1: 0, 2: 1, 3: 2}, [1, 1, 1]
    if kind == "ebene+punkte3":
        part = {1: 0, 2: 0, 3: 0}
        for i, v in enumerate([4, 5, 6, 7]):
            part[v] = 1 + i
        return 3, part, [2, 1, 1, 1, 1]
    # Spread von F_2^4 = F_16 ueber F_4: Teile v * F_4^*
    g = next(x for x in range(2, 16) if len({pw(x, i) for i in range(15)}) == 15)
    w = pw(g, 5)
    f4 = [1, w, gf16_mul(w, w)]
    planes, seen = [], set()
    for v in range(1, 16):
        if v not in seen:
            P = [gf16_mul(v, l) for l in f4]
            seen.update(P)
            planes.append(P)
    part, dims = {}, []
    if kind == "spread4":
        for i, P in enumerate(planes):
            for v in P:
                part[v] = i
        return 4, part, [2] * 5
    for i, P in enumerate(planes[:4]):
        for v in P:
            part[v] = i
    for i, v in enumerate(planes[4]):
        part[v] = 4 + i
    return 4, part, [2, 2, 2, 2, 1, 1, 1]


def pw(x, n):
    r = 1
    for _ in range(n):
        r = gf16_mul(r, x)
    return r


def build(m, part, q, n, dimC, rng):
    gens = [[rng.randrange(1 << m) for _ in range(n)] for _ in range(dimC)]
    A = np.zeros((q,) * n, dtype=bool)
    cur = [0] * n
    zero = 0
    for g in range(1, 1 << dimC):
        low = (g & -g).bit_length() - 1  # Gray-Code: Erzeuger low umschalten
        cur = [c ^ x for c, x in zip(cur, gens[low])]
        if not any(cur):
            zero += 1
            continue
        A[tuple(slice(None) if c == 0 else part[c] for c in cur)] = True
    return A, zero


def covers(A):
    n = A.ndim
    return all(A.any(axis=(j, k)).all() for j, k in itertools.combinations(range(n), 2))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=None)
    ap.add_argument("--samples", type=int, default=200)
    args = ap.parse_args()
    cases = [("punkte2", 5, "Kontrolle: Rang-Konstruktion s=2 (q=3, t=3); bestes Rang-Array b2: 45"),
             ("spread4", 5, "Kontrolle: Spread = Rang-Konstruktion ueber F_4 (q=5, t=3); bestes Rang-Array b2: 165"),
             ("ebene+punkte3", 7, "gemischt (q=5, t=5); Tabelle 4250, bestes Rang-Array b2 5285"),
             ("ebenen+punkte4", 5, "gemischt (q=7, t=3, q-1=6 keine Primzahlpotenz); OA: 343")]
    print("# UNTERRAUM-LABELS: |A| ueber %d zufaellige C (Seed 20261208 + Fallnummer)" % args.samples)
    for ci, (kind, n, note) in enumerate(cases):
        m, part, dims = partition(kind)
        q, dmin, dmax = len(dims), min(dims), max(dims)
        dimC = (n - 2) * (m - dmin) + 1
        rng = random.Random(20261208 + ci)
        best, bestA, sizes, bad = None, None, [], 0
        for _ in range(args.samples):
            A, zero = build(m, part, q, n, dimC, rng)
            N = int(A.sum())
            if not covers(A):
                bad += 1  # entarteter Code (Erzeuger abhaengig): Probe verworfen
                continue
            sizes.append(N)
            if best is None or N < best:
                best, bestA = N, A
        # allein durch Dimension erzwungen: Woerter mit Summe (d_b - dmin) >= 2(m - dmin)
        forced = sum(1 for b in itertools.product(range(q), repeat=n) if sum(dims[x] - dmin for x in b) >= 2 * (m - dmin)) if dmax > dmin else 0
        t = n - 2
        print("Fall %s: m=%d q=%d n=%d t=%d dim C=%d | deckende Proben %d von %d | |A| min=%d median=%d max=%d | q^t=%d, Exzess min=%.3f u (u=q^(t-1)=%d) | erzwungen durch Dimension: %d (%.3f q^t) | %s" % (
            kind, m, q, n, t, dimC, len(sizes), len(sizes) + bad, min(sizes), sorted(sizes)[len(sizes) // 2], max(sizes), q**t, (best - q**t) / q ** (t - 1), q ** (t - 1), forced, forced / q**t, note), flush=True)
        if args.out and bestA is not None:
            with open(os.path.join(args.out, "labels_%s_n%d.txt" % (kind.replace("+", "_"), n)), "w") as f:
                for w in np.argwhere(bestA):
                    f.write(" ".join(map(str, w)) + "\n")


if __name__ == "__main__":
    main()
