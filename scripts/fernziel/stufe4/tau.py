#!/usr/bin/env python3
"""Abstand tau(S) zur naechsten Transversale und Auswertung von Suchlaeufen.

Transversale: S0 ⊆ L, das jede 2-Flaeche genau einmal trifft (e = 0).
tau(S) = min |S0 \\ S| ueber alle Transversalen S0 des r-Flachs (auch
nichtlineare).  Gerechnet mit CP-SAT: exakte Ueberdeckung, maximiere |S0 ∩ S|.

Aufruf:
  tau.py datei <q> <r> <suche-Ausgabe> [zeit]   liest S nach der Zeile "S:"
Ausgabe je Datei: e, sigma (mit kugel.py nachgezaehlt, Vergleich mit der
Angabe der Suche), N_k, u-Histogramm, tau, Status, Satz-5-Grenze.
"""
import sys

from ortools.sat.python import cp_model

from kugel import Huelle


def tau(H, S, zeit=120.0, threads=4, seed=1):
    S = set(S)
    M = cp_model.CpModel()
    t = [M.NewBoolVar(f"t{i}") for i in range(len(H.L))]
    for v in H.flaechen.values():
        M.AddExactlyOne([t[i] for i in v])
    M.Maximize(sum(t[i] for i in S))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = threads
    sol.parameters.random_seed = seed
    st = sol.StatusName(sol.Solve(M))
    if st not in ("OPTIMAL", "FEASIBLE"):
        return None, None, st, None
    S0 = [i for i in range(len(H.L)) if sol.Value(t[i])]
    base = H.q ** (H.r - 2)
    assert len(S0) == base
    schnitt = len(S & set(S0))
    ob = round(sol.BestObjectiveBound())
    # tau = base - max Schnitt; untere Schranke fuer tau aus der oberen
    # Schranke des Loesers
    return base - schnitt, base - ob, st, S0


def lies_suche(pfad, H):
    S, an, kopf = [], False, []
    for z in open(pfad):
        z = z.strip()
        if z == "S:":
            an = True
            continue
        if an and z:
            S.append(H.idx[tuple(int(c) for c in z.split())])
        elif z:
            kopf.append(z)
    return S, kopf


def bericht(H, S, zeit, name=""):
    q, r = H.q, H.r
    a = H.auswertung(S)
    uu = H.u(S)
    hist = {}
    for v in uu.values():
        hist[v] = hist.get(v, 0) + 1
    tv, tlb, st, _ = tau(H, S, zeit)
    g = r * (r - 2) * (q + r - 2) / 2
    print(f"{name} q={q} r={r} e={a['e']} sigma={a['sigma']} "
          f"sigma/e={a['sigma']/a['e']:.4f}")
    print(f"   N_k={a['N']}  u-Histogramm={dict(sorted(hist.items()))}")
    if tv is None:
        print(f"   tau: {st}")
    else:
        print(f"   tau={tv} (untere Loeserschranke {tlb}, {st})  "
              f"Satz 5: sigma <= (e+tau)*{g:g} = {(a['e']+tv)*g:g}  "
              f"sigma/(e+tau)={a['sigma']/(a['e']+tv):.4f}")
        assert a["sigma"] <= (a["e"] + tv) * g
    sys.stdout.flush()
    return a, tv


def main():
    if sys.argv[1] == "datei":
        q, r = int(sys.argv[2]), int(sys.argv[3])
        zeit = float(sys.argv[5]) if len(sys.argv) > 5 else 120.0
        H = Huelle(q, r)
        S, kopf = lies_suche(sys.argv[4], H)
        for z in kopf:
            print("#", z)
        a, _ = bericht(H, S, zeit, sys.argv[4].split("/")[-1])
        ang = [z for z in kopf if z.startswith("bester")]
        if ang:
            assert f"e={a['e']} sigma={a['sigma']} " in ang[0], "Zaehler weichen ab"
            print("   Zaehler der Suche bestaetigt")


if __name__ == "__main__":
    main()
