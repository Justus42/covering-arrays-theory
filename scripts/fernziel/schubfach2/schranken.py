#!/usr/bin/env python3
"""Schranken der Stufe 3:  s >= 6(q-1)b / (rho q(q-1) + 6),  b = q^(q-1).

rho-Varianten:
  trivial   rho = 3q                         (ergibt exakt Nr. 121)
  bewiesen  rho = min( (q + sqrt(13q^2+36))/2 , 2q + 2 + sqrt(54q) )
  Kreuz     rho = 2q - 1                     (untere Schranke fuer rho_3: mehr
                                              kann Stufe 3 nicht beweisen)
  exakt     gerechnete Werte rho_3(q) fuer kleine q (roh/stufe3_*.txt)
Die bewiesene Schranke wird nach unten gerundet gerechnet (rho rational
aufgerundet), die Spalten sind also sichere Untergrenzen bzw. Obergrenzen.
"""
from fractions import Fraction
from math import ceil, isqrt

EXAKT = {3: Fraction(6), 4: Fraction(15, 2), 5: Fraction(9)}


def rho_bewiesen(q):
    # (q + sqrt(13 q^2 + 36)) / 2, auf 1/1000 aufgerundet
    w = isqrt((13 * q * q + 36) * 10 ** 6) + 1
    a = Fraction(q * 1000 + w, 2000)
    # 2q + 2 + sqrt(54 q), Wurzel auf 1/1000 aufgerundet
    bq = 2 * q + 2 + Fraction(isqrt(54 * q * 10 ** 6) + 1, 1000)
    return min(a, bq)


def schranke(q, rho):
    b = q ** (q - 1)
    return Fraction(6 * (q - 1) * b, 1) / (rho * q * (q - 1) + 6)


print("q | b | Nr.121 (rho=3q) | Stufe 3 bewiesen | Stufe 3 mit exaktem rho_3 | "
      "Grenze der Stufe 3 (Kreuz) | jeweils s >= ceil; in Klammern s q^2/b")
for q in list(range(3, 14)) + [16, 32, 64, 128, 1024, 10 ** 4, 10 ** 5, 10 ** 6]:
    b = q ** (q - 1)
    f = lambda x: f"{ceil(x)} ({float(x * q * q / b):.3f})" if q <= 9 else f"({float(x * q * q / b):.3f})"
    alt = schranke(q, 3 * q)
    assert alt == Fraction(2 * (q - 1) * b, q ** 3 - q ** 2 + 2)
    neu = schranke(q, rho_bewiesen(q))
    ex = f(schranke(q, EXAKT[q])) if q in EXAKT else "-"
    kr = schranke(q, 2 * q - 1)
    print(q, "|", b if q <= 9 else "…", "|", f(alt), "|", f(neu), "|", ex, "|", f(kr))
