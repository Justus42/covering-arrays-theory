#!/usr/bin/env python3
"""Stufe r: Clusterkosten und max bedient/e im r-Flach (Gruppenhuelle).

Aufruf:
  stufe_r.py kosten <name> <q> <r> [zeit]   Mindestueberschuss vorgegebener Cluster
  stufe_r.py phi <name> <q> <r> <e_von> <e_bis> [zeit]   Phi_r(e) = max bedient
"""
import sys
from fractions import Fraction

from flach import Flach, huelle_gruppe, loese


def volle_flaeche(fl, x, o):
    key = (o, tuple(a for t, a in enumerate(x) if t not in o))
    return set(fl.flaechen[key])


def cluster(fl):
    """Benannte Cluster durch den Punkt x = L[0]."""
    r = fl.r
    x = fl.L[0]
    F = lambda i, j: volle_flaeche(fl, x, (i, j))
    c = {"Einzelflaeche 12": F(0, 1), "Kreuz 12+13": F(0, 1) | F(0, 2)}
    if r >= 4:
        c["Stern 12+13+14"] = F(0, 1) | F(0, 2) | F(0, 3)
        c["disjunkt 12+34"] = F(0, 1) | F(2, 3)
        c["Dreieck 12+13+23"] = F(0, 1) | F(0, 2) | F(1, 2)
        st = set()
        for j in range(1, r):
            st |= F(0, j)
        c[f"Stern voll (r-1={r-1} Flaechen)"] = st
        # Ebene <v12, v34>: alle Punkte, die sich von x nur in {1,2} und {3,4} unterscheiden
        eb = set()
        for i in F(0, 1):
            eb |= volle_flaeche(fl, fl.L[i], (2, 3))
        c["Ebene 12x34"] = eb
    return c


def main():
    modus, name, q, r = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4])
    fl = Flach(huelle_gruppe(name, q, r), q, r)
    base = q ** (r - 2)
    if modus == "kosten":
        zeit = float(sys.argv[5]) if len(sys.argv) > 5 else 120.0
        print(f"# Clusterkosten, Huelle {name}, q={q}, r={r}, q-1={q-1}, Zeitlimit {zeit}s")
        print("# Cluster | Punkte | min e | Status | untere Schranke | bedient | je_Spitze | (r-1)(r-2)(q-1)^2")
        for nm, pts in cluster(fl).items():
            M, s, _ = fl.modell(mit_bedient=False)
            for i in pts:
                M.Add(s[i] == 1)
            M.Minimize(sum(s))
            sol, st = loese(M, zeit)
            if st not in ("OPTIMAL", "FEASIBLE"):
                print(nm, "|", len(pts), "| - |", st)
                continue
            S = [i for i in range(len(fl.L)) if sol.Value(s[i])]
            a = fl.auswertung(S)
            lb = round(sol.BestObjectiveBound()) - base
            print(nm, "|", len(pts), "|", a["e"], "|", st, "|", lb, "|",
                  a["bedient"], "|", a["je_spitze"], "|",
                  (r - 1) * (r - 2) * (q - 1) ** 2, flush=True)
    else:
        e0, e1 = int(sys.argv[5]), int(sys.argv[6])
        zeit = float(sys.argv[7]) if len(sys.argv) > 7 else 120.0
        triv = Fraction(q * r * (r - 1) * (r - 2), 2)
        print(f"# Phi_r(e), Huelle {name}, q={q}, r={r}, Zeitlimit je e {zeit}s")
        print(f"# trivial rho <= q r(r-1)(r-2)/2 = {triv}; Stern (r-1)(r-2)(q-1) = {(r-1)*(r-2)*(q-1)}")
        print("# e  bedient  Status  obere_Schranke  bedient/e  je_Spitze  Kollisionen  umax")
        best = Fraction(0)
        for e in range(e0, e1 + 1):
            M, s, bed = fl.modell()
            M.Add(sum(s) == base + e)
            M.Maximize(sum(bed))
            sol, st = loese(M, zeit)
            if st not in ("OPTIMAL", "FEASIBLE"):
                print(e, "-", st)
                continue
            S = [i for i in range(len(fl.L)) if sol.Value(s[i])]
            a = fl.auswertung(S)
            assert a["e"] == e and a["bedient"] == round(sol.ObjectiveValue())
            ratio = Fraction(a["bedient"], e)
            best = max(best, ratio)
            print(e, a["bedient"], st, round(sol.BestObjectiveBound()),
                  f"{float(ratio):.3f}", a["je_spitze"], a["kollisionen"],
                  a["umax"], flush=True)
        print(f"# max bedient/e im Bereich = {best} = {float(best):.4f}")


if __name__ == "__main__":
    main()
