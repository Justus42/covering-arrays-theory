#!/usr/bin/env python3
"""Exakte Frage 'gibt es eine Ueberdeckung mit e und vc(S) >= V?' per Schnittebenen.

Haupt-Modell: x_n (S), Ueberdeckung, |S| = q^(r-2) + e =: n, x_0 = 1
(Translation um L-Vektoren ist transitiv).  Ziel vc >= V heisst alpha(S) <= n - V
=: A.  Fuer jede Packung P von L gilt |P ∩ S| <= alpha(S); also sind die
Schnitte  sum_{p in P} x_p <= A  fuer jede Packung P von L gueltig.
Schleife: loese Haupt-Modell; findet es S, bestimme alpha(S) exakt; ist
alpha(S) > A, nimm die optimale Packung und zufaellige maximale Fortsetzungen
in L als neue Schnitte.  INFEASIBLE heisst: max vc <= V - 1 bei diesem e
(bewiesen, da alle Schnitte gueltig sind).

Aufruf: cegar.py q r e V gesamtzeit [seed]
"""
import sys, time, random
from ortools.sat.python import cp_model
from huelle import Huelle, schreibe
from alpha import alpha

q, r, e, V, gz = (int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]),
                  int(sys.argv[4]), float(sys.argv[5]))
seed = int(sys.argv[6]) if len(sys.argv) > 6 else 1
rng = random.Random(seed)
H = Huelle(q, r)
n = q ** (r - 2) + e
A = n - V
N = len(H.L)
konf = [set() for _ in range(N)]
for F in H.flaechen:
    for a in F:
        konf[a].update(b for b in F if b != a)


def fortsetzen(P):
    P = set(P)
    gesperrt = set()
    for p in P:
        gesperrt |= konf[p]
    rest = [m for m in range(N) if m not in P and m not in gesperrt]
    rng.shuffle(rest)
    for m in rest:
        if m not in gesperrt and m not in P:
            P.add(m)
            gesperrt |= konf[m]
    return sorted(P)


schnitte = []
seen = set()


def neu(P):
    t = tuple(sorted(P))
    if len(t) > A and t not in seen:
        seen.add(t)
        schnitte.append(t)


t0 = time.time()
it = 0
ergebnis = "ZEIT"
while time.time() - t0 < gz:
    it += 1
    M = cp_model.CpModel()
    x = [M.NewBoolVar(f"x{k}") for k in range(N)]
    for F in H.flaechen:
        M.AddBoolOr([x[k] for k in F])
    M.Add(sum(x) == n)
    M.Add(x[0] == 1)
    for P in schnitte:
        M.Add(sum(x[p] for p in P) <= A)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = max(1.0, gz - (time.time() - t0))
    sol.parameters.num_search_workers = 4
    sol.parameters.random_seed = seed
    st = sol.StatusName(sol.Solve(M))
    if st == "INFEASIBLE":
        ergebnis = "INFEASIBLE"
        break
    if st not in ("OPTIMAL", "FEASIBLE"):
        ergebnis = "ZEIT"
        break
    S = [k for k in range(N) if sol.Value(x[k])]
    a, ob, st2, P = alpha(H, S)
    assert st2 == "OPTIMAL"
    if a <= A:
        ergebnis = "GEFUNDEN"
        assert H.ist_ueberdeckung(S) and H.e(S) == e
        pfad = f"zeugen/cegar_q{q}_r{r}_e{e}_vc{n-a}.txt"
        schreibe(pfad, H, S, f"vc={n-a} methode=cegar")
        break
    neu(P)
    for _ in range(20):
        neu(fortsetzen(P))
dt = time.time() - t0
print(f"cegar.py q={q} r={r} e={e} V={V}: {ergebnis} nach {it} Runden, "
      f"{len(schnitte)} Schnitte, {dt:.1f} s"
      + (f"; vc={n-a} Zeuge {pfad}" if ergebnis == "GEFUNDEN" else "")
      + ("; also max vc <= %d" % (V - 1) if ergebnis == "INFEASIBLE" else ""),
      flush=True)
