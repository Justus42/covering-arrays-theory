#!/usr/bin/env python3
"""Kern der Sternfrage ohne die lateinische Fortsetzung.

Gesucht: lateinisches Quadrat Lam der Ordnung n = q-1 auf F* = {1..q-1}
und Faerbung mu: F* x F* -> F = {0..q-1}, so dass
  Zeile x      bijektiv auf F \\ {x},
  Spalte y     bijektiv auf F \\ {y},
  Symbolklasse d von Lam bijektiv auf F \\ {d}.
(Das ist genau die Menge W \\ Kugel eines Sterns zu Kosten q-1, Bericht §5.)

Aufruf: stern_kern.py <q> [zeit]
"""
import sys

from ortools.sat.python import cp_model

q = int(sys.argv[1])
zeit = float(sys.argv[2]) if len(sys.argv) > 2 else 120.0
F1 = range(1, q)
M = cp_model.CpModel()
lam = {(x, y, d): M.NewBoolVar("") for x in F1 for y in F1 for d in F1}
mu = {(x, y, a): M.NewBoolVar("") for x in F1 for y in F1 for a in range(q)}
both = {(x, y, d, a): M.NewBoolVar("") for x in F1 for y in F1 for d in F1
        for a in range(q) if a != d}
for x in F1:
    for y in F1:
        M.AddExactlyOne(lam[x, y, d] for d in F1)
        M.AddExactlyOne(mu[x, y, a] for a in range(q))
        M.Add(mu[x, y, x] == 0)
        M.Add(mu[x, y, y] == 0)
        for d in F1:
            M.AddImplication(lam[x, y, d], mu[x, y, d].Not())
            for a in range(q):
                if a != d:
                    v = both[x, y, d, a]
                    M.AddImplication(v, lam[x, y, d])
                    M.AddImplication(v, mu[x, y, a])
                    M.AddBoolOr([v, lam[x, y, d].Not(), mu[x, y, a].Not()])
for d in F1:
    for x in F1:
        M.AddExactlyOne(lam[x, y, d] for y in F1)
        M.AddExactlyOne(lam[y, x, d] for y in F1)
    for a in range(q):
        if a != d:
            M.AddExactlyOne(both[x, y, d, a] for x in F1 for y in F1)
for x in F1:
    for a in range(q):
        if a != x:
            M.AddExactlyOne(mu[x, y, a] for y in F1)
            M.AddExactlyOne(mu[y, x, a] for y in F1)
sol = cp_model.CpSolver()
sol.parameters.max_time_in_seconds = zeit
sol.parameters.num_search_workers = 4
st = sol.StatusName(sol.Solve(M))
print(f"q={q} n={q-1} Zeitlimit={zeit}s Status={st}")
if st in ("OPTIMAL", "FEASIBLE"):
    L = {(x, y): next(d for d in F1 if sol.Value(lam[x, y, d])) for x in F1 for y in F1}
    C = {(x, y): next(a for a in range(q) if sol.Value(mu[x, y, a])) for x in F1 for y in F1}
    for x in F1:
        assert sorted(L[x, y] for y in F1) == list(F1) == sorted(L[y, x] for y in F1)
        assert sorted(C[x, y] for y in F1) == [a for a in range(q) if a != x]
        assert sorted(C[y, x] for y in F1) == [a for a in range(q) if a != x]
    for d in F1:
        assert sorted(C[k] for k in L if L[k] == d) == [a for a in range(q) if a != d]
    print("geprueft.  Zellen als Lam/mu:")
    for x in F1:
        print("  ".join(f"{L[x, y]}/{C[x, y]}" for y in F1))
