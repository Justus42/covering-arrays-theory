#!/usr/bin/env python3
"""satz_b_bound.py -- kleinste Exzess d, die Satz B (Zweischicht ohne exakte Schichten) zulaesst.

Satz B: Ist die Faser W_ab (Spalten 1, 2 = (a, b)) exakt (q^2 Zeilen) und ihre
abgeleitete affine Ebene desarguessch, so gilt
    d >= (q-1) q^2 - (C(q,3) - 1) (e_a + e'_b),
e_a = |Schicht a in Spalte 1| - q^3, e'_b analog in Spalte 2.
Gegenspieler: waehlt e (Spalte 1) und e' (Spalte 2) mit Summe d und eine
Faserueberschussmatrix E >= 0 mit Randsummen e, e'. Exakt heisst E_ab = 0.
Er gewinnt bei d, wenn jedes Paar mit e_a + e'_b < s_min(d) ein E_ab >= 1 hat,
s_min(d) = ceil(((q-1) q^2 - d) / (C(q,3) - 1)). Ohne Obergrenzen an E ist das genau
dann moeglich, wenn e_a >= #{b : e_a + e'_b < s_min} fuer alle a und
e'_b >= #{a : e_a + e'_b < s_min} fuer alle b (Transportproblem mit Untergrenzen 1).
Ausgabe: kleinstes d, bei dem der Gegenspieler gewinnt (= Schranke aus Satz B).
"""
from math import comb
import sys

def partitions(n, k, maxv=None):
    """Nichtsteigende Folgen von k Zahlen >= 0 mit Summe n."""
    if maxv is None: maxv = n
    if k == 0:
        if n == 0: yield ()
        return
    for v in range(min(n, maxv), -1, -1):
        if v * k < n: break
        for rest in partitions(n - v, k - 1, v):
            yield (v,) + rest

def adversary_wins(q, d):
    C1 = comb(q, 3) - 1
    smin = -(-((q - 1) * q * q - d) // C1)
    if smin <= 0: return True
    P = list(partitions(d, q))
    for e in P:
        for f in P:
            ok = True
            for a in range(q):
                if e[a] < sum(1 for b in range(q) if e[a] + f[b] < smin): ok = False; break
            if not ok: continue
            for b in range(q):
                if f[b] < sum(1 for a in range(q) if e[a] + f[b] < smin): ok = False; break
            if ok: return True
    return False

if __name__ == '__main__':
    for q in map(int, sys.argv[1:] or ['5', '7', '9']):
        d = 0
        while not adversary_wins(q, d): d += 1
        print(f"q={q}: Satz B erzwingt d >= {d}  (N >= {q**4 + d});  C(q,3)-1 = {comb(q,3)-1}")
