#!/usr/bin/env python3
"""Schnitte echter T mit r-Flachs: Ueberschuss, Bedienung, Abstand zur
naechsten Transversale.

Volle Huelle L = {sum x = 0} in F_q^(q+1).  T ⊆ L trifft jede 2-Flaeche
(CP-SAT, Minimierung mit Zeitlimit, oder gierig ausgeduennt).  Fuer jedes
r mit 4 <= r <= q, jeden r-Typ R und jedes r-Flach G vom Typ R:

   e_G, sigma_r(G), tau_G = min |S0 \\ T| ueber Transversalen S0 von G.

Geprueft: sum_G e_G = s je Typ;  sigma_r(G) <= (e_G + tau_G) r(r-2)(q+r-2)/2
(Satz 5).  Ausgegeben: Summen je r und die Verteilung von (e_G, tau_G).

Aufruf: t_schnitte.py <q> <opt-zeit> [gierig-seeds] [tau-zeit] [suche-Ausgabe ...]
Mit opt-zeit = 0 entfaellt der CP-SAT-Lauf.  Weitere Argumente sind Ausgaben
von suche.c (r = q+1), deren S als T gelesen wird.
"""
import random
import sys
from collections import Counter
from itertools import combinations

from ortools.sat.python import cp_model

from kugel import Huelle
from tau import lies_suche, tau


def t_opt(H, zeit):
    M = cp_model.CpModel()
    s = [M.NewBoolVar(f"s{i}") for i in range(len(H.L))]
    for v in H.flaechen.values():
        M.AddBoolOr([s[i] for i in v])
    M.Minimize(sum(s))
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = 4
    sol.parameters.random_seed = 1
    st = sol.StatusName(sol.Solve(M))
    T = [i for i in range(len(H.L)) if sol.Value(s[i])]
    return T, st, round(sol.BestObjectiveBound())


def t_gierig(H, seed):
    rng = random.Random(seed)
    T = set(range(len(H.L)))
    cnt = {k: len(v) for k, v in H.flaechen.items()}
    order = list(T)
    rng.shuffle(order)
    for _ in range(2):
        for i in order:
            if i in T and all(cnt[k] > 1 for k in H.fl_von[i]):
                T.remove(i)
                for k in H.fl_von[i]:
                    cnt[k] -= 1
    return sorted(T)


def schnitte(H, T, klein, label, tzeit):
    """klein: dict r -> Huelle(q, r)."""
    q, n = H.q, H.r
    b = q ** (q - 1)
    s = len(T) - b
    assert H.trifft_alle(T)
    print(f"{label}: q={q} |T|={len(T)} s={s}  s*q^2/b={s*q*q/b:.3f}  s*q/b={s*q/b:.3f}")
    add, neg = H.add, H.neg
    for r, Hr in sorted(klein.items()):
        g = r * (r - 2) * (q + r - 2) / 2
        tot_e = tot_s = tot_t = nfl = 0
        nicht_opt = 0
        paare = Counter()
        rmax = 0.0
        for R in combinations(range(n), r):
            flachs = {}
            for i in T:
                x = H.L[i]
                key = tuple(c for t, c in enumerate(x) if t not in R)
                # Summe der festen Koordinaten auf die erste freie schieben
                c = 0
                for v in key:
                    c = add[c][v]
                y = [x[t] for t in R]
                y[0] = add[y[0]][c]
                flachs.setdefault(key, []).append(Hr.idx[tuple(y)])
            assert len(flachs) == q ** (n - r)
            eR = 0
            for key, S in flachs.items():
                a = Hr.auswertung(S)
                eR += a["e"]
                if a["e"] == 0:
                    assert a["sigma"] == 0
                    paare[(0, 0)] += 1
                    nfl += 1
                    continue
                tv, tlb, st, _ = tau(Hr, S, tzeit)
                if st != "OPTIMAL":
                    nicht_opt += 1
                assert a["sigma"] <= (a["e"] + tv) * g
                tot_s += a["sigma"]
                tot_t += tv
                paare[(a["e"], tv)] += 1
                rmax = max(rmax, a["sigma"] / a["e"])
                nfl += 1
            assert eR == s, (eR, s)
            tot_e += eR
        print(f"   r={r}: Flachs={nfl}  Summe e={tot_e}  Summe sigma={tot_s}  "
              f"Summe tau={tot_t}  tau/e={tot_t/tot_e:.3f}  "
              f"sigma/e={tot_s/tot_e:.3f}  sigma/(e+tau)={tot_s/(tot_e+tot_t):.3f}  "
              f"max sigma_G/e_G={rmax:.3f}  Satz-5-Grenze je Punkt {g:g}  "
              f"tau nicht OPTIMAL: {nicht_opt}")
        print(f"      (e_G, tau_G): Anzahl = {dict(sorted(paare.items()))}")
        sys.stdout.flush()


def main():
    q = int(sys.argv[1])
    zeit = float(sys.argv[2])
    seeds = int(sys.argv[3]) if len(sys.argv) > 3 else 2
    tzeit = float(sys.argv[4]) if len(sys.argv) > 4 else 60.0
    H = Huelle(q, q + 1)
    klein = {r: Huelle(q, r) for r in range(4, q + 1)}
    print(f"# t_schnitte.py q={q}, volle Huelle |L|={len(H.L)}, b={q**(q-1)}, "
          f"CP-SAT {zeit}s, tau je Flach {tzeit}s")
    if zeit > 0:
        T, st, lb = t_opt(H, zeit)
        schnitte(H, T, klein, f"CP-SAT {st} (|T| >= {lb})", tzeit)
    for pfad in sys.argv[5:]:
        T, kopf = lies_suche(pfad, H)
        print("#", pfad.split("/")[-1], "|", kopf[-1])
        schnitte(H, T, klein, "Suche " + pfad.split("/")[-1], tzeit)
    for sd in range(seeds):
        schnitte(H, t_gierig(H, sd), klein, f"gierig seed={sd}", tzeit)
    print("alle Zusicherungen bestanden")


if __name__ == "__main__":
    main()
