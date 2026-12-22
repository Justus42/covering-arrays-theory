"""Vermutung 2V <= (q+1)Jd bei q = 3 als ganzzahliges Programm (CP-SAT).

Fuer geradeneinfache S in [3]^5, die jede 2-Flaeche treffen, ist die Vermutung gleichwertig zu
    n0 <= 9 (N - 33),      n0 = Zahl der Punkte im Abstand >= 2 von S.
Fall n0 = 0 ist CAN(3,5,3) = 33 (Literatur, hier nicht nachgerechnet).
Fall n0 >= 1: nach Symbolumbenennung ist der Ursprung unbedeckt. Maximiert wird n0 - 9N unter N >= 33.
Optimum <= -297 beweist die Vermutung fuer q = 3 (unter CAN(3,5,3) >= 33).
Aufruf: python3 q3_exakt.py <Sekunden> [<Worker>] [<N>]
Mit <N>: nur Zeilenzahl N, Frage n0 >= 9 (N - 33) + 1 als Erfuellbarkeitsproblem.
"""
import sys
from itertools import combinations, product

from ortools.sat.python import cp_model

sys.dont_write_bytecode = True
q, n = 3, 5
limit = float(sys.argv[1]) if len(sys.argv) > 1 else 600.0
workers = int(sys.argv[2]) if len(sys.argv) > 2 else 4
fixN = int(sys.argv[3]) if len(sys.argv) > 3 else None
pts = list(product(range(q), repeat=n))
idx = {p: i for i, p in enumerate(pts)}
m = cp_model.CpModel()
x = [m.NewBoolVar(f"x{i}") for i in range(len(pts))]
z = [m.NewBoolVar(f"z{i}") for i in range(len(pts))]


def nbrs(p):
    return [p[:a] + (v,) + p[a + 1:] for a in range(n) for v in range(q) if v != p[a]]


for a in range(n):                                   # geradeneinfach
    for rest in product(range(q), repeat=n - 1):
        m.AddAtMostOne(x[idx[rest[:a] + (v,) + rest[a:]]] for v in range(q))
for a, b in combinations(range(n), 2):               # jede 2-Flaeche getroffen
    others = [c for c in range(n) if c not in (a, b)]
    for rest in product(range(q), repeat=n - 2):
        cell = []
        for va, vb in product(range(q), repeat=2):
            p = [0] * n
            p[a], p[b] = va, vb
            for c, v in zip(others, rest):
                p[c] = v
            cell.append(x[idx[tuple(p)]])
        m.AddBoolOr(cell)
for p in pts:                                        # z = 1 nur ohne Zeile in der Kugel
    i = idx[p]
    m.AddImplication(z[i], x[i].Not())
    for u in nbrs(p):
        m.AddImplication(z[i], x[idx[u]].Not())
m.Add(z[idx[(0,) * n]] == 1)
N = sum(x)
m.Add(N >= 33)
m.Add(N <= 53)                                       # darueber ist n0 <= 243 - N <= 9N - 297
# Symmetriebrechung im Stabilisator des Ursprungs: Zahl der Zeilen mit Symbol 1 >= Symbol 2 je Spalte
for a in range(n):
    m.Add(sum(x[idx[p]] for p in pts if p[a] == 1) >= sum(x[idx[p]] for p in pts if p[a] == 2))
if fixN is None:
    m.Maximize(sum(z) - 9 * N)
else:
    m.Add(N == fixN)
    m.Add(sum(z) >= 9 * (fixN - 33) + 1)
    # redundant: Summe der t ueber bedeckte Aussenpunkte ist 10 N, jedes t <= 5
    m.Add(10 * fixN <= 5 * (len(pts) - fixN - sum(z)))
s = cp_model.CpSolver()
s.parameters.max_time_in_seconds = limit
s.parameters.num_search_workers = workers
s.parameters.random_seed = 186
st = s.Solve(m)
print("Status:", s.StatusName(st), "" if fixN is None else f"fuer N = {fixN}, n0 >= {9 * (fixN - 33) + 1}")
if fixN is not None:
    print(f"Zeit {s.WallTime():.1f} s")
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for p in pts:
            if s.Value(x[idx[p]]):
                print(" ".join(map(str, p)))
    sys.exit(0)
if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
    rows = [p for p in pts if s.Value(x[idx[p]])]
    n0 = sum(s.Value(v) for v in z)
    print(f"bester Wert n0 - 9N = {int(s.ObjectiveValue())} (N={len(rows)}, n0={n0}); "
          f"obere Schranke {int(s.BestObjectiveBound())}; Vermutung verlangt <= -297")
    for r in rows:
        print(" ".join(map(str, r)))
else:
    print(f"obere Schranke {s.BestObjectiveBound()}")
print(f"Zeit {s.WallTime():.1f} s")
