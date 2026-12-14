#!/usr/bin/env python3
"""Matching-Flach-Cluster in der linearen Huelle (q prim), ohne Solver.

L_G = {x in F_q^r : sum x = 0}.  S = {g = 0} ∪ P mit g(x) = sum_i i*x_i
(injektiv auf den Koordinaten, also MDS: trifft jede D-Gerade genau einmal)
und P = <v_12, v_34, ..., v_(2t-1,2t)> durch 0.  Behauptet (Bericht §4):
  e = q^t - q^(t-1),   bedient >= t (r-2) q^(t-1) (q-1)^2.
Ausgegeben wird auch die daraus folgende Obergrenze dessen, was Stufe r
beweisen kann:  s >= (q-1) b / (1 + rho q (q-1) / (r (r-1) (r-2))).

Aufruf: cluster_auswertung.py <q> <r> <t> [...weitere Tripel]
"""
import sys
from fractions import Fraction
from itertools import product

from flach import Flach, huelle_gruppe


def lauf(q, r, t):
    assert r <= q and 2 * t <= r
    fl = Flach(huelle_gruppe("Z", q, r), q, r)
    S0 = {i for i, x in enumerate(fl.L)
          if sum((j + 1) * a for j, a in enumerate(x)) % q == 0}
    P = set()
    for co in product(range(q), repeat=t):
        x = [0] * r
        for i, a in enumerate(co):
            x[2 * i] = a
            x[2 * i + 1] = (-a) % q
        P.add(fl.idx[tuple(x)])
    a = fl.auswertung(S0 | P)
    e_soll = q ** t - q ** (t - 1)
    b_soll = t * (r - 2) * q ** (t - 1) * (q - 1) ** 2
    assert a["e"] == e_soll and a["bedient"] >= b_soll
    rho = Fraction(a["bedient"], a["e"])
    c = Fraction(q * q * (q - 1), 1) / (1 + rho * q * (q - 1) / (r * (r - 1) * (r - 2)))
    print(f"q={q} r={r} t={t}: e={a['e']} (Soll {e_soll}) bedient={a['bedient']} "
          f"(Soll >= {b_soll}) Loecher={a['loecher']} bedient/e={float(rho):.3f} "
          f"t(r-2)(q-1)={t*(r-2)*(q-1)} trivial={q*r*(r-1)*(r-2)//2} "
          f"=> Stufe r beweist hoechstens s >= {float(c):.3f} b/q^2 "
          f"(2(r-1)={2*(r-1)})", flush=True)


if __name__ == "__main__":
    a = list(map(int, sys.argv[1:]))
    for i in range(0, len(a), 3):
        lauf(*a[i:i + 3])
