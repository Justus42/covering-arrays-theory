#!/usr/bin/env python3
"""Muldenprofil zu docs/fernziel/LEMMA_Z_KD_OPUS.md, Abschnitt 4 (Zaehlmodell, kein Array).

Ein Profil beschreibt einen hypothetischen Fast-Code-Fall im Fenster nur durch Anzahlen:
  d = C Q, U = eps B, |R| = U + d, alle Zeilen von R tief (delta = 0, also P_KR = 0, O = J d),
  je Richtung h = d/(m-1) schwere K-freie Flaechen mit genau m Zeilen, sonst jede K-freie Flaeche
  genau eine Zeile; jede Ecke einer schweren Flaeche hat c = 2, jeder andere R-Nachbar c = 1;
  jeder Wuerfel um eine schwere Flaeche hat Defekt u_p = ceil(2m - m^2/q), alle anderen
  Wuerfel teilen sich den Rest des Budgets U je Tripel.
Geprueft wird, ob das Profil alle bekannten Zaehlbedingungen und die neuen Identitaeten
(H), (P), (Q) sowie (E'), (E3) erfuellt. Alle Groessen in Einheiten von B = q^q (Brueche).
Ein erfuelltes Profil zeigt: diese Bedingungen zusammen entscheiden (KD) nicht.
"""
from fractions import Fraction as Fr
from math import comb, ceil


def profil(q, C, eps):
    n, J, T3 = q + 2, comb(q + 2, 2), comb(q + 2, 3)
    Q = Fr(1, q * q)          # Q / B
    d = C * Q
    U = Fr(eps)
    R = U + d
    rows = []
    # Schwere Flaechen: Guthaben (N14) mit P_KR = 0 kommt nur aus Ecken (c = 2): J d m = (q-1)B + (q^2+q-1)d + H0
    m = 2
    while J * d * m < (q - 1) + (q * q + q - 1) * d:
        m += 1
    H0 = J * d * m - (q - 1) - (q * q + q - 1) * d
    h = d / (m - 1)
    hol = (q * q + q - 1) * U - (q - 1)
    up = ceil(Fr(2 * q * m - m * m, q))
    t = J * h * m / R
    rows.append(("m (Zeilen je schwerer Flaeche)", m, m <= q))
    rows.append(("Lemma 5a: U >= B/(q+1)", U - Fr(1, q + 1), U >= Fr(1, q + 1)))
    gam = n * U - 1
    f2 = (1 + gam) / gam * Q * (1 - Fr(4, q))
    rows.append(("F2: d >= (1-4/q)(1+gamma)/gamma Q", d - f2, d >= f2))
    rows.append(("N14 mit H0 >= 0", H0, H0 >= 0))
    rows.append(("Lochzahl |Hol| >= 0", hol, hol >= 0))
    # Locher: |Hol| = |R| + verschiedene R-Nachbarn + H0 (Identitaet, hier nachgerechnet)
    rows.append(("Lochbilanz |R| + n(q-1)|R| - Ecken + H0 = |Hol|", R + n * (q - 1) * R - J * d * m + H0 - hol,
                 R + n * (q - 1) * R - J * d * m + H0 == hol))
    # N18 (d): Summe f(p) >= J U; hier f = J fuer alle Zeilen von R
    rows.append(("N18 (d): J|R| >= J U", J * R - J * U, R >= U))
    # (E') je Richtung: Loecher in schweren Flaechen >= 2qm - m^2, in leichten K-freien >= 2q - 1
    need = h * (2 * q * m - m * m) + (U - h) * (2 * q - 1)
    rows.append(("(E') + (H): Lochbedarf der K-freien Flaechen <= |Hol|", hol - need, need <= hol))
    # Wuerfelbudget je Tripel: 3h Wuerfel um schwere Flaechen mit u_p, Rest mit Mittel >= 1
    budget = U - 3 * h * up
    rows.append(("Budget je Tripel: U - 3 h u_p (Rest fuer andere Wuerfel)", budget, budget >= 0))
    # Uebrige Wuerfel: Zahl B/q - 3h, sie tragen den Restdefekt; Mittel u dort
    rest_cubes = Fr(1, q) - 3 * h
    ubar = budget / rest_cubes
    rows.append(("Mittel u der uebrigen Wuerfel (>= 1 fuer leichte K-freie Flaechen)", ubar, ubar >= 1))
    # (Q): 3 Summe u^2 <= J |Hol| (f <= J); untere Abschaetzung von Summe u^2 durch das Profil
    su2 = T3 * (3 * h * up * up + budget * ubar)
    rows.append(("(Q): 3 Summe u^2 <= J |Hol|", J * hol - 3 * su2, 3 * su2 <= J * hol))
    # (P) fuer eine Zeile in t schweren Flaechen: h2(r) = 3 Summe_{c∋r} u - (2q-1)J <= J (q-1)^2
    # (in absoluten Zahlen, nicht in Einheiten von B)
    h2 = 3 * t * q * up - (2 * q - 1) * J
    rows.append(("t = schwere Flaechen je Zeile von R (<= J)", t, t <= J))
    rows.append(("(P): noetige Loecher im Abstand 2 einer Zeile <= J(q-1)^2", J * (q - 1)**2 - h2, h2 <= J * (q - 1)**2))
    # F4c: gewichtetes Mittel >= (3/2)(q-4)/C - 27/4, F4b: >= (q-4)/C - 5/2; Profil: u_p
    rows.append(("F4c: u_p >= (3/2)(q-4)/C - 27/4", up - (Fr(3, 2) * Fr(q - 4, C) - Fr(27, 4)),
                 up >= Fr(3, 2) * Fr(q - 4, C) - Fr(27, 4)))
    # (KD): gewichtetes Mittel < q/(2C) -- im Profil verletzt (wie in jedem Fensterarray)
    rows.append(("(KD) verletzt: u_p >= q/(2C)", up - Fr(q, 2 * C), up >= Fr(q, 2 * C)))
    return m, rows


def main():
    print("Muldenprofil: alle Zeilen 'erfuellt' heisst, die Zaehlbedingungen entscheiden (KD) nicht")
    for q, C, eps in ((64, 4, Fr(1, 10)), (256, 4, Fr(1, 20)), (1024, 4, Fr(1, 100)), (4096, 8, Fr(1, 100))):
        m, rows = profil(q, C, eps)
        allok = all(r[2] for r in rows)
        print(f"q={q} C={C} eps={eps}: {'alle erfuellt' if allok else 'NICHT alle erfuellt'}")
        for name, val, good in rows:
            v = float(val) if not isinstance(val, int) else val
            print(f"    {'ok ' if good else 'NEIN'} {name}: {v:.6g}")
    # Schranke fuer eps: kleinstes eps (Raster 1/1000), fuer das das Profil bei q, C = 4 besteht
    print("kleinstes eps (Raster 1/1000) mit erfuelltem Profil, C = 4:")
    for q in (64, 256, 1024, 4096):
        best = None
        for k in range(1, 1001):
            if all(r[2] for r in profil(q, 4, Fr(k, 1000))[1]):
                best = Fr(k, 1000)
                break
        print(f"    q={q}: eps = {best} (q*eps = {float(best * q) if best else None})")


if __name__ == "__main__":
    main()
