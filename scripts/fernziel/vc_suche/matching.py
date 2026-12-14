#!/usr/bin/env python3
"""Matching-Modell: maximiere die Paarungszahl nu des Konfliktgraphen.

Variablen: x_n (n in S), m_ab fuer Paare {a, b} in einer gemeinsamen
2-Flaeche (m_ab <= x_a, x_b), jeder Punkt in hoechstens einem gewaehlten Paar.
S ist Ueberdeckung mit |S| = q^(r-2) + e.  Ziel: max sum m = nu.
Es gilt nu <= vc(S) <= 2 nu; vc wird danach exakt (alpha.py) bestimmt.
Die Loeserschranke fuer nu ist eine obere Schranke fuer max nu, nicht fuer vc.

Aufruf: matching.py q r e zeit [arbeiter] [hinweis-datei]
"""
import sys, time
from itertools import combinations
from ortools.sat.python import cp_model
from huelle import Huelle, schreibe, lies
from alpha import alpha

q, r, e, zeit = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]),
                 float(sys.argv[4]))
arb = int(sys.argv[5]) if len(sys.argv) > 5 else 4
H = Huelle(q, r)
M = cp_model.CpModel()
x = [M.NewBoolVar(f"x{n}") for n in range(len(H.L))]
for F in H.flaechen:
    M.AddBoolOr([x[n] for n in F])
M.Add(sum(x) == q ** (r - 2) + e)
inz = [[] for _ in H.L]
ms = []
for F in H.flaechen:
    for a, b in combinations(F, 2):
        m = M.NewBoolVar("")
        M.AddImplication(m, x[a])
        M.AddImplication(m, x[b])
        inz[a].append(m)
        inz[b].append(m)
        ms.append(m)
for n in range(len(H.L)):
    M.AddAtMostOne(inz[n])
# Schranke: je Typ hoechstens e Paare (Flaeche mit u Punkten: floor(u/2) <= u-1)
M.Maximize(sum(ms))
if len(sys.argv) > 6:
    _, _, pts = lies(sys.argv[6])
    for p in pts:
        M.AddHint(x[H.idx[p]], 1)
sol = cp_model.CpSolver()
sol.parameters.max_time_in_seconds = zeit
sol.parameters.num_search_workers = arb
sol.parameters.random_seed = 1
t0 = time.time()
st = sol.StatusName(sol.Solve(M))
nu, ob = round(sol.ObjectiveValue()), round(sol.BestObjectiveBound())
print(f"# matching.py q={q} r={r} e={e} zeit={zeit} arbeiter={arb}: {st} "
      f"nu={nu} (Schranke {ob}) nach {time.time()-t0:.1f} s", flush=True)
if st in ("OPTIMAL", "FEASIBLE"):
    S = [n for n in range(len(H.L)) if sol.Value(x[n])]
    assert H.ist_ueberdeckung(S) and H.e(S) == e
    a, aob, st2, _ = alpha(H, S)
    vc = len(S) - a
    print(f"e={e} nu={nu} vc={vc} (alpha {st2}, vc >= {len(S)-aob}) vc/e={vc/e:.3f}")
    pfad = f"zeugen/matching_q{q}_r{r}_e{e}.txt"
    schreibe(pfad, H, S, f"vc={vc} nu={nu} methode=matching")
    print("Zeuge:", pfad)
