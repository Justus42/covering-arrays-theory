#!/usr/bin/env python3
"""Zentrum-Modell: Ueberdeckung S mit e = 1 und B(c) ⊆ S.

Fuer c ausserhalb von L liegen je zwei Punkte von B(c) in einer gemeinsamen
2-Flaeche (Typ {i,j}), der Konfliktgraph enthaelt also K_r auf B(c).  Bei
e = 1 hat jeder Typ genau eine doppelte Flaeche, das ist F_ij durch y_i, y_j.
Also ist der Konfliktgraph genau K_r plus isolierte Punkte: vc = r - 1.
Wegen Translation (L-Vektoren) und Skalierung ist c = (1, 0, ..., 0) o.E.

Aufruf: zentrum.py q r zeit [arbeiter]
"""
import sys, time
from ortools.sat.python import cp_model
from huelle import Huelle, schreibe
from alpha import alpha

q, r, zeit = int(sys.argv[1]), int(sys.argv[2]), float(sys.argv[3])
arb = int(sys.argv[4]) if len(sys.argv) > 4 else 4
H = Huelle(q, r)
c = (1,) + (0,) * (r - 1)
B = H.nachbarn_aussen(c)
M = cp_model.CpModel()
x = [M.NewBoolVar(f"x{n}") for n in range(len(H.L))]
for F in H.flaechen:
    M.AddBoolOr([x[n] for n in F])
M.Add(sum(x) == q ** (r - 2) + 1)
for n in B:
    M.Add(x[n] == 1)
sol = cp_model.CpSolver()
sol.parameters.max_time_in_seconds = zeit
sol.parameters.num_search_workers = arb
sol.parameters.random_seed = 1
t0 = time.time()
st = sol.StatusName(sol.Solve(M))
print(f"# zentrum.py q={q} r={r} zeit={zeit} arbeiter={arb}: {st} nach {time.time()-t0:.1f} s", flush=True)
if st in ("OPTIMAL", "FEASIBLE"):
    S = [n for n in range(len(H.L)) if sol.Value(x[n])]
    assert H.ist_ueberdeckung(S) and H.e(S) == 1
    a, ob, st2, _ = alpha(H, S)
    vc = len(S) - a
    print(f"e=1 vc={vc} alpha={a} ({st2}) vc/e={vc}")
    pfad = f"zeugen/zentrum_q{q}_r{r}.txt"
    schreibe(pfad, H, S, f"vc={vc} methode=zentrum c={c}")
    print("Zeuge:", pfad)
