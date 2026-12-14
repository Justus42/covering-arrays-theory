#!/usr/bin/env python3
"""Ebenenpruefung des Ursprungsmodells C = {0} u Delta*P fuer grosse Primzahlen q
(numpy, ohne Tafeln der Groesse q^2).

Geprueft wird in F_q^2, unabhaengig von Bedingung (M):
  * |C| = 1 + r (q-1)/(r-1)  (die Delta-Vielfachen der u_i sind disjunkt),
  * jede Gerade jeder Richtung u_i - u_j traegt 1 oder 2 Punkte von C
    (Histogramm der Belegungen; ">= 1" ist die Ueberdeckung nach Lemma Q),
  * die Zahl der Geraden mit 2 Punkten ist C(r,2) (q-1)/(r-1): das sind genau
    die Kanten der (q-1)/(r-1) Cliquen delta*P, die paarweise disjunkt sind.
    Dann ist der Konfliktgraph von C die disjunkte Vereinigung dieser Cliquen.
Mit Lemma Q folgen fuer S(C) in der Huelle die Werte e, vc = (r-1) e, N_{>=2}.

Aufruf: ebene_gross.py q a1 b1 ... ar br
"""
import sys
from math import comb
import numpy as np


def primitiv(q):
    fak, m, p = [], q - 1, 2
    while p * p <= m:
        if m % p == 0:
            fak.append(p)
            while m % p == 0:
                m //= p
        p += 1
    if m > 1:
        fak.append(m)
    for g in range(2, q):
        if all(pow(g, (q - 1) // f, q) != 1 for f in fak):
            return g


def main():
    q = int(sys.argv[1])
    z = [int(a) for a in sys.argv[2:]]
    P = list(zip(z[0::2], z[1::2]))
    r = len(P)
    n = r - 1
    assert (q - 1) % n == 0 and q < 2 ** 31
    g = primitiv(q)
    h = pow(g, n, q)
    m = (q - 1) // n
    delta = np.empty(m, dtype=np.int64)
    x = 1
    for t in range(m):
        delta[t] = x
        x = x * h % q
    assert x == 1 and len(np.unique(delta)) == m
    xs = np.concatenate([[0]] + [delta * a % q for a, b in P])
    ys = np.concatenate([[0]] + [delta * b % q for a, b in P])
    schluessel = np.unique(xs * q + ys)
    print(f"q={q} r={r} Index n={n} |Delta|={m} primitives Element {g}")
    print(f"P = {P}")
    print(f"|C| = {len(schluessel)}  (Soll 1 + r(q-1)/(r-1) = {1 + r * m})")
    assert len(schluessel) == 1 + r * m
    ges2 = 0
    alle = True
    hist_ges = {}
    for i in range(r):
        for j in range(i + 1, r):
            wa, wb = (P[i][0] - P[j][0]) % q, (P[i][1] - P[j][1]) % q
            assert (wa, wb) != (0, 0)
            wert = (xs * wb - ys * wa) % q      # konstant auf Geraden mit Richtung w
            bel = np.bincount(wert, minlength=q)
            werte, anz = np.unique(bel, return_counts=True)
            hist = dict(zip(werte.tolist(), anz.tolist()))
            for k, v in hist.items():
                hist_ges[k] = hist_ges.get(k, 0) + v
            alle = alle and 0 not in hist
            ges2 += sum(v * comb(k, 2) for k, v in hist.items())
    print(f"Geradenbelegungen ueber alle {comb(r, 2)} Richtungen: {hist_ges}")
    print(f"jede Gerade getroffen: {alle}")
    soll = comb(r, 2) * m
    print(f"Konfliktkanten in C: {ges2}  (Soll C(r,2)(q-1)/(r-1) = {soll})")
    perfekt = alle and ges2 == soll and set(hist_ges) <= {1, 2}
    print(f"Konfliktgraph von C = {m} disjunkte K_{r} + isolierter Punkt 0: {perfekt}")
    if perfekt:
        eps = len(schluessel) - q
        print(f"Ebene: |C| - q = {eps}, vc(Gamma_C) = {(r - 1) * m} = (r-1)(|C|-q)")
        print(f"Huelle (Lemma Q): e = q^{r - 3} * {eps} = {q ** (r - 3) * eps}, "
              f"vc = {(r - 1)} e, N_>=2 = {1 + comb(r, 2)} e")


if __name__ == "__main__":
    main()
