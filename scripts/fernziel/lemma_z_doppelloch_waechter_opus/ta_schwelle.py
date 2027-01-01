#!/usr/bin/env python3
"""Schwelle im Duennalphabet-Schluss TA (exakte Binomial-/Hypergeometrie-Rechnung).

Ein Knoten mit kappa Achsen, deren festes Symbol im Alphabet A_k (|A_k| = rho)
liegt, wird von einer zufaelligen Waechtermenge R (|R| = r aus n = q+2 Achsen)
mit Wahrscheinlichkeit Pr[Hyp(n, kappa, r) >= w] erfasst. Unter Gleichverteilung
der Waechterwerte hat das Ereignis "mindestens w Waechterwerte in A" das Mass
Pr[Bin(r, rho/q) >= w]. TA braucht Erfassung nahe 1 und Mass nahe 0.
Ausgabe: beide Zahlen fuer einige (q, rho, kappa, r); w = ceil(r*kappa/(2n)).
Deterministisch, exakt (Fraction), ohne Zeiten.
"""
from fractions import Fraction
from math import comb


def hyp_tail(n, K, r, w):
    tot = comb(n, r)
    s = sum(comb(K, j) * comb(n - K, r - j) for j in range(w, min(K, r) + 1))
    return Fraction(s, tot)


def bin_tail(r, p, w):
    return sum(comb(r, j) * p ** j * (1 - p) ** (r - j) for j in range(w, r + 1))


def row(q, rho, kappa, r):
    n = q + 2
    w = -(-r * kappa // (2 * n))
    cap = hyp_tail(n, kappa, r, w)
    mes = bin_tail(r, Fraction(rho, q), w)
    return f"q={q} rho={rho} kappa={kappa} r={r} w={w}: Erfassung={float(cap):.4f} Mass={float(mes):.3e}"


def main():
    print("(1) kappa = K*rho, rho = sqrt(q): Schwelle in K")
    q = 4096
    for K in (1, 2, 4, 8, 16):
        print("  " + row(q, 64, K * 64, 512))
    print("(2) festes K = 16, wachsendes q, rho = sqrt(q), r = q/4")
    for q in (256, 1024, 4096):
        rho = int(round(q ** 0.5))
        print("  " + row(q, rho, 16 * rho, q // 4))
    print("(3) Schichtmodell-Regime (Astra 425): rho = t = s^7 (Zusatzklasse), kappa ~ s^4, q = s^10")
    # s = 2: q = 1024, t = 128, kappa = 16; s = 3 ist zu gross fuer exakte Rechnung
    for (q, rho, kappa, r) in ((1024, 128, 16, 512), (1024, 128, 16, 1024)):
        print("  " + row(q, rho, kappa, r))
    print("(4) GK-Dimension: n = 4 Achsen, kappa <= 4 (keine wachsende Waechtermenge)")
    for r in (1, 2, 3, 4):
        n, kappa, q, rho = 4, 4, 64, 8
        w = -(-r * kappa // (2 * n))
        cap = hyp_tail(n, kappa, r, w)
        mes = bin_tail(r, Fraction(rho, q), w)
        print(f"  q={q} rho={rho} n={n} kappa={kappa} r={r} w={w}: Erfassung={float(cap):.4f} Mass={float(mes):.3e}")


if __name__ == "__main__":
    main()
