#!/usr/bin/env python3
"""Zahlenwerte der Lueckensaetze (Bericht LEMMA_Z_ST4_OPUS.md, Satz S, Satz G, Lemma E, Satz V).

rho* (q, delta): kleinstes rho >= 1, das beide notwendigen Bedingungen aus Satz S erfuellt:
  (S1) (rho + delta) * (rho + q - 2) >= rho * C(q,2)
  (S2) g(q - (rho + delta)/rho) <= rho + delta,  g(x) = x(x-1)/2   (nur falls (rho+delta)/rho <= q - 1/2)
Jede W-Schicht mit Ueberschuss delta enthaelt eine gegebene Transversale T ganz oder verfehlt
mindestens rho* Punkte von T.  Geschlossene Form (aus S2): rho >= (q-1-delta)(q-2-delta)/2 - delta.
Satz G (Hyperebenen): verfehlt W einen Punkt der Ebene T, so |W minus T| >= q - 1.
Satz V: partielle Transversale nicht in T => |I cap T| <= (q^2 + 3q - 4)/2.
Lemma E: Korrekturmultiset eindeutig fuer delta <= q - 2."""
import sys


def rho_star(q, d):
    C2 = q * (q - 1) // 2
    for r in range(1, q * q + 1):
        s1 = (r + d) * (r + q - 2) >= r * C2
        ab = (r + d) / r
        s2 = True if ab > q - 0.5 else (q - ab) * (q - ab - 1) / 2 <= r + d
        if s1 and s2: return r
    return None


if __name__ == "__main__":
    qs = [int(z) for z in sys.argv[1:]] or [5, 7, 8, 9, 11, 13, 17, 31, 101]
    print("q   | rho*(q,d) fuer d = 1..6                   | geschl. Form d=1..3   | Satz V  | q^2")
    for q in qs:
        rs = [rho_star(q, d) for d in range(1, 7)]
        cf = [max(0, (q - 1 - d) * (q - 2 - d) // 2 - d) for d in range(1, 4)]
        print(f"{q:3d} | {rs} | {cf} | {(q*q+3*q-4)//2:6d} | {q*q}")
