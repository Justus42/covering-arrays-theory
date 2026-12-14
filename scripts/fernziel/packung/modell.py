#!/usr/bin/env python3
"""Ursprungsmodell in der vollen Huelle mit exaktem alpha (CP-SAT).

Aufruf: modell.py q r [zeit]  a1 b1 ... ar br
Baut C = {0} u Delta*P, hebt nach S(C) in L und ruft huelle.bericht
(Ueberdeckung, e, N_k, sigma direkt und ueber das Kugelbild, Cliquenschranke,
alpha exakt; Zusicherungen Lemma 5 und Satz 5 der Stufe 4).  q Primzahlpotenz.
"""
import sys
import time

from koerper import Koerper
import ebene
import huelle

q, r, zeit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
z = [int(a) for a in sys.argv[4:]]
P = list(zip(z[0::2], z[1::2]))
assert len(P) == r
K = Koerper(q)
t = time.time()
print(f"q={q} r={r} P={P}")
print("Bedingung (M):", ebene.perfekt_mult(K, P))
C, delta = ebene.mult_modell(K, P)
print(f"|C| = {len(C)}, blockiert alle Richtungen: {ebene.blockiert(K, P, C)[0]}, "
      f"Homothetien z - delta*P in C: {len(ebene.homothetien(K, P, C))}")
S = ebene.hebe(K, P, C)
for k, v in huelle.bericht(K, r, S, zeit=zeit).items():
    print(f"  {k} = {v}")
print(f"Laufzeit {time.time() - t:.1f} s")
