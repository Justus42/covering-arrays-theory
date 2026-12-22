"""Heuristische Suche nach einem Gegenbeispiel zur Vermutung bei q = 3.

Geradeneinfache S in [3]^5, die jede 2-Flaeche treffen. Vermutung: 9N - n0 >= 297.
Simulierte Abkuehlung auf  K * (ungetroffene Flaechen) + 9N - gewicht * n0;  jede getroffene blockierende
Menge wird exakt ausgewertet. Kein Beweis: ein Fund waere ein Gegenbeispiel, kein Fund ist nur ein Indiz.
Aufruf: python3 q3_suche.py <Seed> <Schritte je Lauf> <Laeufe>
"""
import math
import random
import sys
from itertools import combinations, product

sys.dont_write_bytecode = True
q, n = 3, 5
seed, steps, runs = (int(a) for a in sys.argv[1:4])
pts = list(product(range(q), repeat=n))
idx = {p: i for i, p in enumerate(pts)}
P = len(pts)
ball = [[idx[p]] + [idx[p[:a] + (v,) + p[a + 1:]] for a in range(n) for v in range(q) if v != p[a]] for p in pts]
flat_id = {}
flats = [[] for _ in pts]
for a, b in combinations(range(n), 2):
    for p in pts:
        key = (a, b) + tuple(p[c] for c in range(n) if c not in (a, b))
        flats[idx[p]].append(flat_id.setdefault(key, len(flat_id)))
NF = len(flat_id)
rng = random.Random(seed)
best = {}                      # N -> (kleinstes 9N - n0, groesstes n0)
seen = set()
found = 0
for run in range(runs):
    wgt = rng.choice([0, 1, 2, 4, 8])
    T0 = rng.choice([1.5, 3.0, 6.0])
    pen = rng.choice([10, 20, 40])
    inS = [0] * P
    cov = [0] * P              # Zeilen in der abgeschlossenen Kugel
    fl = [0] * NF
    unc, N, n0 = NF, 0, P

    def toggle(i, s):
        global unc, N, n0
        inS[i] += s
        N += s
        for j in ball[i]:
            if s == 1 and cov[j] == 0:
                n0 -= 1
            cov[j] += s
            if s == -1 and cov[j] == 0:
                n0 += 1
        for g in flats[i]:
            if s == 1 and fl[g] == 0:
                unc -= 1
            fl[g] += s
            if s == -1 and fl[g] == 0:
                unc += 1

    def cost():
        return pen * unc + 9 * N - wgt * n0

    cur = cost()
    for step in range(steps):
        T = T0 * (1 - step / steps) + 0.15
        i = rng.randrange(P)
        if inS[i]:
            toggle(i, -1)
            undo = [(i, 1)]
        else:
            # Nachbarn in S entfernen, damit die Menge geradeneinfach bleibt
            rem = [j for j in ball[i][1:] if inS[j]]
            if len(rem) > 1:
                continue
            for j in rem:
                toggle(j, -1)
            toggle(i, 1)
            undo = [(i, -1)] + [(j, 1) for j in rem]
        new = cost()
        if new <= cur or rng.random() < math.exp((cur - new) / T):
            cur = new
            if unc == 0:
                key = (N, n0)
                val = 9 * N - n0
                b = best.get(N)
                if b is None or val < b[0]:
                    best[N] = (val, n0)
                if val < 297:
                    found += 1
                    print("GEGENBEISPIEL", N, n0, [pts[j] for j in range(P) if inS[j]])
                seen.add(key)
        else:
            for j, s in undo:
                toggle(j, s)
print(f"Seed {seed}, {runs} Laeufe je {steps} Schritte: {len(seen)} Paare (N, n0) blockierender Mengen, "
      f"Gegenbeispiele {found}")
for N in sorted(best):
    v, z = best[N]
    print(f"  N={N}: kleinstes 9N - n0 = {v} (n0 = {z}), Schlupf {v - 297}, groesstes erlaubtes n0 = {9 * (N - 33)}")
