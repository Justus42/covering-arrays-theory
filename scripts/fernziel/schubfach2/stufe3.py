#!/usr/bin/env python3
"""Stufe 3: Phi_q(e) = max bedient(S) ueber Ueberdeckungen S eines lateinischen
Quadrats mit Ueberschuss e; rho_3 = max_e Phi(e)/e.  Vergleich mit der
bewiesenen Schranke min((q+e+3)e, 3qe, 3(q^2-q-e)) und dem Vergleichswert (2q+2)e.

Aufruf: stufe3.py <name> <q> [zeit] [emax]   name: Z (zyklisch), E (elementar-abelsch),
        N5 (nichtzyklisches Quadrat der Ordnung 5), N6 (Ordnung 6, nicht Gruppe)
"""
import sys
from fractions import Fraction

from flach import Flach, huelle_gruppe, huelle_quadrat, loese

N5 = [[0, 1, 2, 3, 4], [1, 0, 3, 4, 2], [2, 3, 4, 0, 1], [3, 4, 1, 2, 0],
      [4, 2, 0, 1, 3]]
N6 = [[0, 1, 2, 3, 4, 5], [1, 0, 3, 2, 5, 4], [2, 3, 4, 5, 0, 1],
      [3, 2, 5, 4, 1, 0], [4, 5, 0, 1, 3, 2], [5, 4, 1, 0, 2, 3]]


def main():
    name, q = sys.argv[1], int(sys.argv[2])
    zeit = float(sys.argv[3]) if len(sys.argv) > 3 else 60.0
    if name == "N5":
        L = huelle_quadrat(N5)
    elif name == "N6":
        L = huelle_quadrat(N6)
    else:
        L = huelle_gruppe(name, q, 3)
    fl = Flach(L, q, 3)
    print(f"# Stufe 3, Quadrat {name}, q={q}, Zeitlimit je e: {zeit}s")
    print("# e  Phi(e)  Status  Phi/e  bewiesen  (2q+2)e  je_Spitze  Kollisionen  Paare")
    best = Fraction(0)
    emax = int(sys.argv[4]) if len(sys.argv) > 4 else q * q - q - 1
    for e in range(1, emax + 1):
        M, s, bed = fl.modell()
        M.Add(sum(s) == q + e)
        M.Maximize(sum(bed))
        sol, st = loese(M, zeit)
        if st not in ("OPTIMAL", "FEASIBLE"):
            print(e, "-", st)
            continue
        S = [i for i in range(len(L)) if sol.Value(s[i])]
        a = fl.auswertung(S)
        assert a["e"] == e and a["bedient"] == round(sol.ObjectiveValue())
        bew = min((q + e + 3) * e, 3 * q * e, 3 * (q * q - q - e))
        assert a["bedient"] <= bew
        ratio = Fraction(a["bedient"], e)
        best = max(best, ratio)
        if st == "FEASIBLE" and a["bedient"] == bew:
            st = "OPTIMAL(=Schranke)"
        print(e, a["bedient"], st, f"{float(ratio):.3f}", bew, (2 * q + 2) * e,
              a["je_spitze"], a["kollisionen"], a["paare"], flush=True)
    print(f"# rho_3 = max Phi/e = {best} = {float(best):.4f}; 2q = {2*q}, 3q = {3*q}")


if __name__ == "__main__":
    main()
