#!/usr/bin/env python3
r"""Nullstellen-Schwelle bei grossem p (exakt, ganze Zahlen) (Opus, 29.12.2026).

C = [p, p-2, 3]-Code mit Spalten (1,t), t in F_p, y+C die Nebenklasse mit Syndrom (0,1).
z(x) = Zahl der Nullkoordinaten. B = {x in C : z <= t}, A = B + Y = {a in y+C : z <= t+2}
(t >= 1, Beweis im Dokument §5.1, fuer p = 5, 7, 11 in klein.py nachgerechnet).

Anzahl der Punkte einer Nebenklasse mit genau k Nullen (Inklusion-Exklusion, MDS):
  N_s(k) = binom(p,k) sum_{l=0}^{m} (-1)^l binom(m,l) g_s(m-l),  m = p-k,
  g_s(j) = p^{j-2} (j >= 2),  g_0(1) = g_0(0) = 1,  g_1(1) = g_1(0) = 0.
Ausgegeben werden c/Q, die Lage im Fenster (c p/Q), die Kosten der Randueberdeckung
K = N_1(t+1)+N_1(t+2)+N_0(t+1)+N_0(t+2) (gueltige Ueberdeckung, also tau <= K, und tau >= c),
die Kosten der Blattloeschung (Methode Satz 1) und die Mehrfachheit kappa der Randpunkte.
"""
import math
import sys
from fractions import Fraction


def counts(p, kmax):
    N0, N1 = [], []
    for k in range(kmax + 1):
        m = p - k
        # sum_{l <= m-2} (-1)^l binom(m,l) p^{m-l-2} = ((p-1)^m - (-1)^(m-1) m p - (-1)^m) / p^2
        num = (p - 1) ** m - ((-1) ** (m - 1) * m * p if m >= 1 else 0) - (-1) ** m
        assert num % (p * p) == 0
        main = num // (p * p)
        low0 = ((-1) ** (m - 1) * m if m >= 1 else 0) + (-1) ** m     # j = 1 und j = 0 fuer C
        N0.append(math.comb(p, k) * (main + low0))
        N1.append(math.comb(p, k) * main)
    return N0, N1


def main():
    ok = True
    print("Nullstellen-Schwelle, n = p, alle Spalten endlich")
    print(f"{'p':>6} {'t':>2} {'c/Q':>12} {'c*p/Q':>8} {'tau/c <=':>9} {'blatt/c':>9} "
          f"{'kappa':>8} {'1/kappa':>8} {'Harnack>=':>9}")
    for p in (101, 1009, 10007):
        Q = p ** (p - 2)
        N0, N1 = counts(p, 12)
        if p <= 101:
            # Kontrolle der geschlossenen Form gegen die Summe und der Gesamtzahl
            for k in (0, 1, 2, p - 3, p - 2, p - 1, p):
                m = p - k
                direct = sum((-1) ** l * math.comb(m, l) * p ** (m - l - 2) for l in range(0, m - 1))
                ok &= (direct * math.comb(p, k) == counts(p, k)[1][k])
            a0, a1 = counts(p, p)
            ok &= (sum(a0) == Q) and (sum(a1) == Q)
        for t in range(1, 8):
            c = sum(N1[: t + 3]) - sum(N0[: t + 1])
            if c <= 0:
                ok = False
                continue
            K = N1[t + 1] + N1[t + 2] + N0[t + 1] + N0[t + 2]
            nA = sum(N1[: t + 3])
            nCB = Q - sum(N0[: t + 1])
            blatt = min(nA, nCB)
            d = math.comb(p, 2)
            kappa = Fraction(d - math.comb(p - t - 1, 2), d)     # Anteil der Paare durch eine Null
            # Harnack-Quotient eines Randpunkts z = t+1: max >= 1 - 2/(p-1), Mittel <= 4(t+1)/p
            harn = (1 - Fraction(2, p - 1)) / Fraction(4 * (t + 1), p)
            cq = Fraction(c, Q)
            inwin = Fraction(1, p ** 3) <= cq <= Fraction(1, p)
            ok &= (c <= K)
            print(f"{p:>6} {t:>2} {float(cq):12.4e} {float(cq * p):8.4f} {float(Fraction(K, c)):9.4f} "
                  f"{float(Fraction(blatt, c)):9.2f} {float(kappa):8.5f} {float(1 / kappa):8.1f} "
                  f"{float(harn):9.1f}" + ("  im Fenster [Q/p^3, Q/p]" if inwin else ""))
    print("gross:", "ok" if ok else "FEHLER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
