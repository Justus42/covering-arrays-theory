#!/usr/bin/env python3
"""W-disjunkt-Modell: erzwingt vc(S) >= |W| * e durch Struktur.

W ist eine Menge von Flaechentypen {i, j}.  Bedingung: jeder Punkt von S
liegt in hoechstens einer W-Flaeche F mit u_F = |S ∩ F| >= 2.  Dann ist der
Konfliktgraph eingeschraenkt auf W-Kanten eine disjunkte Vereinigung von
Cliquen (die doppelten W-Flaechen), also vc(S) >= sum_{F in W} (u_F - 1)
= |W| * e  (je Typ ist sum (u_F - 1) = e).

W-Wahl:  'kK'  = alle Typen in den ersten K Koordinaten (|W| = C(K,2)),
         'alle' = alle C(r,2) Typen,
         Liste wie '01,02,13' (Koordinaten ab 0).

Aufruf: disjunkt.py q r e W zeit [arbeiter]
"""
import sys, time
from itertools import combinations
from ortools.sat.python import cp_model
from huelle import Huelle, schreibe
from alpha import alpha

q, r, e, wsp, zeit = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]),
                      sys.argv[4], float(sys.argv[5]))
arb = int(sys.argv[6]) if len(sys.argv) > 6 else 4
H = Huelle(q, r)
if wsp == "alle":
    W = list(H.typen)
elif wsp.startswith("k"):
    W = list(combinations(range(int(wsp[1:])), 2))
else:
    W = [tuple(sorted((int(s[0]), int(s[1])))) for s in wsp.split(",")]
Wi = {H.typen.index(t) for t in W}
M = cp_model.CpModel()
x = [M.NewBoolVar(f"x{n}") for n in range(len(H.L))]
d = {}
for f, F in enumerate(H.flaechen):
    M.AddBoolOr([x[n] for n in F])
    if H.ftyp[f] in Wi:
        d[f] = M.NewBoolVar(f"d{f}")
        M.Add(sum(x[n] for n in F) <= 1 + (q - 1) * d[f])
M.Add(sum(x) == q ** (r - 2) + e)
for n in range(len(H.L)):
    fs = [d[f] for f in H.fl_von[n] if f in d]
    M.Add(sum(fs) <= 1 + len(fs) * (1 - x[n]))
# Symmetriebruch: Punkt 0 in S (Translation durch L-Vektoren ist Automorphismus)
M.Add(x[0] == 1)
sol = cp_model.CpSolver()
sol.parameters.max_time_in_seconds = zeit
sol.parameters.num_search_workers = arb
sol.parameters.random_seed = 1
t0 = time.time()
st = sol.StatusName(sol.Solve(M))
print(f"# disjunkt.py q={q} r={r} e={e} W={wsp} (|W|={len(W)}) zeit={zeit} "
      f"arbeiter={arb}: {st} nach {time.time()-t0:.1f} s", flush=True)
if st in ("OPTIMAL", "FEASIBLE"):
    S = [n for n in range(len(H.L)) if sol.Value(x[n])]
    assert H.ist_ueberdeckung(S) and H.e(S) == e
    a, aob, st2, _ = alpha(H, S)
    vc = len(S) - a
    print(f"e={e} vc={vc} (alpha {st2}, vc >= {len(S)-aob}) vc/e={vc/e:.3f} "
          f"(Struktur garantiert >= {len(W)})", flush=True)
    pfad = f"zeugen/disjunkt_q{q}_r{r}_e{e}_{wsp.replace(',', '-')}.txt"
    schreibe(pfad, H, S, f"vc={vc} methode=disjunkt W={wsp}")
    print("Zeuge:", pfad)
