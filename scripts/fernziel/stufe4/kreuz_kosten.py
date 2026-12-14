#!/usr/bin/env python3
"""Kosten schwerer Flaechen im 4-Flach der linearen Huelle (CP-SAT).

Mindestueberschuss e = |S| - q^2 unter der Bedingung, dass vorgegebene
2-Flaechen durch den Punkt 0 mindestens u Punkte von S tragen:

  kreuz   F_12(0) >= u2, F_13(0) >= u3     (gemeinsame Koordinate 1)
  paar    F_12(0) >= u2, F_34(0) >= u3     (disjunkte Orientierungen)
  stern   F_12(0), F_13(0), F_14(0) >= u
  eine    F_12(0) >= u

Gueltige Zusatzschnitte (jede Ueberdeckung erfuellt sie, sie helfen nur dem
Loeser): jedes 3-Flach traegt mindestens q Punkte von S.

Aufruf: kreuz_kosten.py <q> <modus> <zeit> [u-Liste, z.B. 2,3,4]
        kreuz_kosten.py <q> kreuz_fest <zeit> <e>    Zulaessigkeit: volles Kreuz mit e
Ausgabe je Zeile: Modus, (u2, u3), min e, Status, untere Loeserschranke,
u-Werte der vorgegebenen Flaechen, sigma, tau (falls berechnet).
"""
import sys
from itertools import combinations

from ortools.sat.python import cp_model

from kugel import Huelle


def flaeche(H, o):
    null = tuple([0] * H.r)
    key = (o, tuple(c for t, c in enumerate(null) if t not in o))
    return H.flaechen[key]


def modell(H):
    M = cp_model.CpModel()
    s = [M.NewBoolVar(f"s{i}") for i in range(len(H.L))]
    for v in H.flaechen.values():
        M.AddBoolOr([s[i] for i in v])
    # 3-Flachs: mindestens q Punkte
    drei = {}
    for i, x in enumerate(H.L):
        for R in combinations(range(H.r), 3):
            key = (R, tuple(c for t, c in enumerate(x) if t not in R))
            drei.setdefault(key, []).append(i)
    for v in drei.values():
        M.Add(sum(s[i] for i in v) >= H.q)
    return M, s


def loese(M, zeit, seed=1):
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = 4
    sol.parameters.random_seed = seed
    st = sol.StatusName(sol.Solve(M))
    return sol, st


def lauf(H, modus, u2, u3, zeit):
    q = H.q
    M, s = modell(H)
    if modus == "kreuz":
        vorg = [((0, 1), u2), ((0, 2), u3)]
    elif modus == "paar":
        vorg = [((0, 1), u2), ((2, 3), u3)]
    elif modus == "stern":
        vorg = [((0, 1), u2), ((0, 2), u2), ((0, 3), u2)]
    else:
        vorg = [((0, 1), u2)]
    for o, u in vorg:
        M.Add(sum(s[i] for i in flaeche(H, o)) >= u)
    M.Minimize(sum(s))
    sol, st = loese(M, zeit)
    if st not in ("OPTIMAL", "FEASIBLE"):
        print(modus, (u2, u3), "-", st, flush=True)
        return
    S = [i for i in range(len(H.L)) if sol.Value(s[i])]
    a = H.auswertung(S)
    lb = round(sol.BestObjectiveBound()) - q * q
    us = [sum(1 for i in flaeche(H, o) if i in set(S)) for o, _ in vorg]
    print(modus, (u2, u3), "| min e =", a["e"], "|", st, "| untere Schranke", lb,
          "| u =", us, "| sigma =", a["sigma"],
          "| sigma/e = %.3f" % (a["sigma"] / a["e"] if a["e"] else 0.0), flush=True)


def main():
    q, modus, zeit = int(sys.argv[1]), sys.argv[2], float(sys.argv[3])
    H = Huelle(q, 4)
    if modus == "kreuz_fest":
        e = int(sys.argv[4])
        M, s = modell(H)
        for o in ((0, 1), (0, 2)):
            for i in flaeche(H, o):
                M.Add(s[i] == 1)
        M.Add(sum(s) == q * q + e)
        sol, st = loese(M, zeit)
        print(f"# q={q} volles Kreuz F_12 ∪ F_13 mit e={e}, Zeitlimit {zeit}s: {st}"
              f"  (Zweige {sol.NumBranches()}, {sol.WallTime():.1f}s)")
        if st in ("OPTIMAL", "FEASIBLE"):
            S = [i for i in range(len(H.L)) if sol.Value(s[i])]
            a = H.auswertung(S)
            print("  e =", a["e"], "sigma =", a["sigma"])
            for i in S:
                print(" ", *H.L[i])
        return
    us = ([int(c) for c in sys.argv[4].split(",")] if len(sys.argv) > 4
          else list(range(2, q + 1)))
    print(f"# kreuz_kosten.py q={q} modus={modus} Zeitlimit je Zeile {zeit}s; "
          f"q-1={q-1}, 3(q-1)/2={1.5*(q-1):g}, 2q-3={2*q-3}")
    for u in us:
        lauf(H, modus, u, u, zeit)


if __name__ == "__main__":
    main()
