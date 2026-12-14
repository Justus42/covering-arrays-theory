#!/usr/bin/env python3
"""Punktmodell in der linearen Huelle (q prim), ohne Solver.

L_G = {x in F_q^r : sum x = 0}, S0 = {g = 0} mit g(x) = sum_i i*x_i (trifft
jede 2-Flaeche genau einmal), S = S0 ∪ {z} fuer jeden Punkt z ausserhalb S0.
Behauptet (Bericht §4, Lemma P): e = 1 und bedient = r(r-1)(r-2).

Aufruf: punkt_auswertung.py <q> <r> [...weitere Paare]
"""
import sys

from flach import Flach, huelle_gruppe


def lauf(q, r):
    assert r <= q
    fl = Flach(huelle_gruppe("Z", q, r), q, r)
    S0 = {i for i, x in enumerate(fl.L)
          if sum((j + 1) * a for j, a in enumerate(x)) % q == 0}
    werte = set()
    n = 0
    for z in range(len(fl.L)):
        if z in S0:
            continue
        a = fl.auswertung(S0 | {z})
        assert a["e"] == 1 and a["bedient"] == r * (r - 1) * (r - 2)
        werte.add(a["bedient"])
        n += 1
        if n >= 50:
            break
    print(f"q={q} r={r}: {n} Zusatzpunkte geprueft, e=1, bedient={sorted(werte)} "
          f"(Soll r(r-1)(r-2)={r*(r-1)*(r-2)}), trivial={q*r*(r-1)*(r-2)//2}",
          flush=True)


if __name__ == "__main__":
    a = list(map(int, sys.argv[1:]))
    for i in range(0, len(a), 2):
        lauf(*a[i:i + 2])
