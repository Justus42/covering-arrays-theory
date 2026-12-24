#!/usr/bin/env python3
"""Muldenprofil gegen die Landebilanz, zu docs/fernziel/LEMMA_Z_GROSSCODE_FABLE.md §4 (Zaehlmodell, kein Array).

Teil 1 wertet die vier Zeilen der Tabelle aus LEMMA_Z_KD_OPUS.md §4 aus (dasselbe Profil, dieselbe Wahl von m):
  je schwere Flaeche m konfliktfreie Zeilen, Loecher = Kreuze (q u_p ~ m(2q-m)), jede Ecke c = 2, sonst c <= 2.
  Bedarf nach (L):   (2m-1) q - m   Einheiten Ueberdeckungsueberschuss in der Flaeche.
  Angebot im Profil: m(m-1) Ecken + hoechstens 2m(q-m) Kreuzzellen + (q u_p - m(2q-m)) weitere Loecher.
  (V): verlustfrei verlangt 2m <= q+1.
Teil 2 ist das korrigierte Profil (Tiefmulde): alle Loecher ausserhalb der Kreuze sind Fremdecken,
  |Hol n F| = (2m-1) q + (2m(q-m) - s), s = gesaettigte Kreuzzellen, Wuerfeldefekt u_p = |Hol n F| / q.
  Geprueft werden die Bedingungen aus LEMMA_Z_KD_OPUS.md §4 mit der neuen Muldentiefe und dazu (L), (V), (G).
Alle Groessen in Einheiten von B = q^q (Brueche); Gleitkomma nur in der Anzeige.
"""
from fractions import Fraction as Fr
from math import comb, ceil


def opus_m(q, d):
    J = comb(q + 2, 2)
    m = 2
    while J * d * m < (q - 1) + (q * q + q - 1) * d:
        m += 1
    return m


def teil1(q, C, eps):
    d = Fr(C, q * q)
    m = opus_m(q, d)
    up = ceil(Fr(2 * q * m - m * m, q))
    bedarf = (2 * m - 1) * q - m
    angebot = m * (m - 1) + 2 * m * (q - m) + max(0, q * up - m * (2 * q - m))
    return m, up, 2 * m <= q + 1, bedarf, angebot


def cmin_verlustfrei(q):
    """Kleinstes d/Q, bei dem ein verlustfreies Profil mit m <= floor((q+1)/2) die Bilanz N14 erfuellt."""
    J = comb(q + 2, 2)
    m = (q + 1) // 2
    return Fr((q - 1) * q * q, J * m - (q * q + q - 1)), m


def teil2(q, C, eps, sigma=None):
    n, J, T3 = q + 2, comb(q + 2, 2), comb(q + 2, 3)
    d = Fr(C, q * q)
    U = Fr(eps)
    R = U + d
    m = opus_m(q, d)
    rows = []
    rows.append(("(V): 2m <= q+1", Fr(q + 1 - 2 * m), 2 * m <= q + 1))
    H0 = J * d * m - (q - 1) - (q * q + q - 1) * d
    h = d / (m - 1)
    hol = (q * q + q - 1) * U - (q - 1)
    t = J * h * m / R
    # Saettigung: kleinstes sigma, fuer das die Fremdecken in die Zellen ausserhalb der Kreuze passen
    off = (q - m) ** 2
    smin = Fr(max(0, 2 * m * q - m * m - q - off), 2 * m * (q - m))
    if sigma is None:
        sigma = smin
    s = sigma * 2 * m * (q - m)
    a = 2 * m * q - m * m - q - s                      # Fremdecken je schwerer Flaeche (L)
    holF = m * (2 * q - m) + a                         # Loecher je schwerer Flaeche, alle c = 2 ausser den Zeilen
    up = holF / q
    Dbar = 1 + sigma * Fr(q - m, m - 1)                # mittlere Zahl schwerer Flaechen je aktiver Achse
    rows.append(("m (Zeilen je schwerer Flaeche)", Fr(m), m <= q))
    rows.append(("Lemma 5a: U >= B/(q+1)", U - Fr(1, q + 1), U >= Fr(1, q + 1)))
    gam = n * U - 1
    f2 = (1 + gam) / gam * Fr(1, q * q) * (1 - Fr(4, q))
    rows.append(("F2", d - f2, d >= f2))
    rows.append(("N14 mit H0 >= 0", H0, H0 >= 0))
    rows.append(("Lochbilanz |R| + n(q-1)|R| - Ecken + H0 = |Hol|", R + n * (q - 1) * R - J * d * m + H0 - hol,
                 R + n * (q - 1) * R - J * d * m + H0 == hol))
    rows.append(("(L): Fremdecken a je schwerer Flaeche >= 0", a, a >= 0))
    rows.append(("(L): Fremdecken passen ausserhalb der Kreuze, a <= (q-m)^2", off - a, a <= off))
    rows.append(("(G): Saettigung, D <= (q-1)/(m-1)", Fr(q - 1, m - 1) - Dbar, Dbar <= Fr(q - 1, m - 1)))
    rows.append(("(FE): Kreuzlandungen s <= 2q(m-1)", 2 * q * (m - 1) - s, s <= 2 * q * (m - 1)))
    rows.append(("Naben: D <= t (schwere Flaechen je Zeile)", t - Dbar, Dbar <= t))
    rows.append(("Muldentiefe u_p = |Hol n F|/q <= q", q - up, up <= q))
    need = h * holF + (U - h) * (2 * q - 1)
    rows.append(("Lochbedarf der K-freien Flaechen <= |Hol|", hol - need, need <= hol))
    budget = U - 3 * h * up
    rows.append(("Budget je Tripel: U - 3 h u_p >= 0", budget, budget >= 0))
    rest = Fr(1, q) - 3 * h
    ubar = budget / rest
    rows.append(("Mittel u der uebrigen Wuerfel >= 1", ubar, ubar >= 1))
    su2 = T3 * (3 * h * up * up + budget * ubar)
    rows.append(("(Q): 3 Summe u^2 <= J |Hol|", J * hol - 3 * su2, 3 * su2 <= J * hol))
    h2 = 3 * t * q * up - (2 * q - 1) * J
    rows.append(("t <= J", J - t, t <= J))
    rows.append(("(P): noetige Loecher im Abstand 2 einer Zeile <= J(q-1)^2", J * (q - 1) ** 2 - h2, h2 <= J * (q - 1) ** 2))
    # Fremdecken global: jede Ecke liegt in a/(m(m-1)) weiteren schweren Flaechen ausserhalb der Kreuze
    tau = a / (m * (m - 1))
    rows.append(("Fremdecken global: schwere Flaechen je Ecke ausserhalb der Kreuze <= C(n-2,2)",
                 comb(n - 2, 2) - tau, tau <= comb(n - 2, 2)))
    # K-Flaechen: q-1 Fremdecken je Flaeche; mittlere Zahl K-belegter Flaechen je Ecke <= C(n-2,2)
    oK = (q - 1) * J * (1 - U) / (J * d * m)
    rows.append(("K-Flaechen je Ecke <= C(n-2,2)", comb(n - 2, 2) - oK, oK <= comb(n - 2, 2)))
    rows.append(("(KD) verletzt: u_p >= q/(2C)", up - Fr(q, 2 * C), up >= Fr(q, 2 * C)))
    return m, sigma, a, up, t, rows


def main():
    print("Teil 1: Muldenprofil aus LEMMA_Z_KD_OPUS.md §4 gegen (V) und (L)")
    for q, C, eps in ((64, 4, Fr(1, 10)), (256, 4, Fr(1, 20)), (1024, 4, Fr(1, 100)), (4096, 8, Fr(1, 100))):
        m, up, v, bed, ang = teil1(q, C, eps)
        print(f"q={q} C={C} eps={eps}: m={m} u_p={up} | (V) 2m <= q+1: {'ok' if v else 'NEIN'} | "
              f"(L) Bedarf {bed}, Angebot hoechstens {ang}: {'ok' if ang >= bed else 'NEIN'} (Fehlbetrag {max(0, bed - ang)})"
              f" | (FE) Loecher ausserhalb der Kreuze noetig: |m^2 - q| = {abs(m * m - q)}, im Profil {max(0, q * up - m * (2 * q - m))}")
    print("Teil 1b: kleinstes d/Q fuer ein verlustfreies Profil (alle Flaechen m <= (q+1)/2)")
    for q in (3, 5, 7, 9, 64, 256, 1024, 4096):
        c, m = cmin_verlustfrei(q)
        print(f"    q={q}: m={m}, d/Q >= {c} = {float(c):.6f}")
    print("Teil 1c: straff verlustfrei (alle Mehrfachflaechen m = (q+1)/2) verlangt (q^3+q+6) | 4(q-1)q^q")
    hits = [q for q in range(3, 10001, 2) if (4 * (q - 1) * pow(q, q, q**3 + q + 6)) % (q**3 + q + 6) == 0]
    print(f"    ungerade q <= 10001 mit dieser Teilbarkeit: {hits}")
    print("Teil 2: Tiefmuldenprofil (alle Zeilen 'ok' heisst: auch (L), (V), (G) entscheiden den Fast-Code-Fall nicht)")
    for q, C, eps in ((64, 5, Fr(1, 10)), (256, 5, Fr(1, 20)), (1024, 5, Fr(1, 100)), (4096, 8, Fr(1, 100)),
                      (4096, 5, Fr(1, 1000)), (4096, 16, Fr(1, 100))):
        m, sigma, a, up, t, rows = teil2(q, C, eps)
        allok = all(r[2] for r in rows)
        print(f"q={q} C={C} eps={eps}: m={m} sigma={float(sigma):.4f} Fremdecken a={float(a):.6g} u_p={float(up):.6g} "
              f"t={float(t):.4g}: {'alle erfuellt' if allok else 'NICHT alle erfuellt'}")
        for name, val, good in rows:
            print(f"    {'ok ' if good else 'NEIN'} {name}: {float(val):.6g}")
    print("kleinstes eps (Raster 1/1000) mit erfuelltem Tiefmuldenprofil, C = 5:")
    for q in (64, 256, 1024, 4096):
        best = None
        for k in range(1, 1001):
            if all(r[2] for r in teil2(q, 5, Fr(k, 1000))[5]):
                best = Fr(k, 1000)
                break
        print(f"    q={q}: eps = {best} (q*eps = {float(best * q) if best else None})")


if __name__ == "__main__":
    main()
