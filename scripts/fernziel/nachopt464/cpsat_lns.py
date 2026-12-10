#!/usr/bin/env python3
"""cpsat_lns.py - repair a near-covering array at fixed N by CP-SAT on small row windows.

Large neighbourhood search: free w rows, keep all others fixed, and ask CP-SAT for new
contents of the free rows that cover every t-tuple the fixed rows miss. If CP-SAT proves a
window infeasible or times out, another window is drawn. Window choice: the rows that
cover the fewest tuples alone, plus random rows (seeded).

Usage: cpsat_lns.py in.txt t v N_target out.txt [--w 24] [--win-time 30] [--time 1500]
       [--seed 1] [--workers 1]
in.txt: a covering array with more rows than N_target (rows that cover the fewest tuples
alone are deleted first) or an array with N_target rows and uncovered tuples.
Writes out.txt only when every tuple is covered. Prints one line per window.
"""
import sys, random, time, itertools, argparse
from ortools.sat.python import cp_model

ap = argparse.ArgumentParser()
ap.add_argument("inp"); ap.add_argument("t", type=int); ap.add_argument("v", type=int)
ap.add_argument("n", type=int); ap.add_argument("out")
ap.add_argument("--w", type=int, default=24); ap.add_argument("--win-time", type=float, default=30)
ap.add_argument("--time", type=float, default=1500); ap.add_argument("--seed", type=int, default=1)
ap.add_argument("--workers", type=int, default=1)
a = ap.parse_args()
rng = random.Random(a.seed)
A = [list(map(int, l.split())) for l in open(a.inp) if l.strip()]
k = len(A[0]); t, v = a.t, a.v
S = list(itertools.combinations(range(k), t))

def counts(A):
    C = {}
    for r in A:
        for si, s in enumerate(S):
            key = (si, tuple(r[c] for c in s)); C[key] = C.get(key, 0) + 1
    return C

def unique(A, C):
    return [sum(1 for si, s in enumerate(S) if C[(si, tuple(r[c] for c in s))] == 1) for r in A]

ALL = [(si, tau) for si in range(len(S)) for tau in itertools.product(range(v), repeat=t)]
while len(A) > a.n:
    C = counts(A); u = unique(A, C); m = min(u)
    del A[rng.choice([i for i, x in enumerate(u) if x == m])]

def unc_of(A):
    C = counts(A); return [x for x in ALL if C.get(x, 0) == 0], C

t0 = time.time(); best_unc = None; win = 0
while time.time() - t0 < a.time:
    U, C = unc_of(A)
    if best_unc is None or len(U) < best_unc: best_unc = len(U)
    if not U:
        with open(a.out, "w") as f: f.write("".join(" ".join(map(str, r)) + "\n" for r in A))
        print("OK N=%d windows=%d seconds=%.1f" % (len(A), win, time.time() - t0)); sys.exit(0)
    win += 1
    u = unique(A, C)
    order = sorted(range(len(A)), key=lambda i: (u[i], rng.random()))
    free = set(order[: a.w // 2])
    # rows near an uncovered tuple (one entry away) are good candidates too
    near = [i for i, r in enumerate(A) for (si, tau) in U[:20]
            if sum(r[c] != x for c, x in zip(S[si], tau)) == 1]
    rng.shuffle(near)
    for i in near:
        if len(free) >= a.w * 3 // 4: break
        free.add(i)
    while len(free) < a.w: free.add(rng.randrange(len(A)))
    free = sorted(free)
    fixed = [r for i, r in enumerate(A) if i not in free]
    Cf = counts(fixed)
    need = [x for x in ALL if Cf.get(x, 0) == 0]
    m = cp_model.CpModel()
    X = [[[m.NewBoolVar("") for _ in range(v)] for _ in range(k)] for _ in free]
    for i in range(len(free)):
        for c in range(k): m.AddExactlyOne(X[i][c])
    for (si, tau) in need:
        ys = []
        for i in range(len(free)):
            y = m.NewBoolVar("")
            for c, x in zip(S[si], tau): m.AddImplication(y, X[i][c][x])
            ys.append(y)
        m.AddBoolOr(ys)
    for i, ri in enumerate(free):  # hint: current contents
        for c in range(k):
            for x in range(v): m.AddHint(X[i][c][x], int(A[ri][c] == x))
    sol = cp_model.CpSolver(); sol.parameters.max_time_in_seconds = a.win_time
    sol.parameters.num_workers = a.workers; sol.parameters.random_seed = a.seed + win
    st = sol.Solve(m)
    print("window %d free=%d need=%d unc=%d status=%s %.1fs" % (win, len(free), len(need), len(U), sol.StatusName(st), sol.WallTime()), flush=True)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for i, ri in enumerate(free):
            A[ri] = [next(x for x in range(v) if sol.Value(X[i][c][x])) for c in range(k)]
print("TIMEOUT N=%d best_unc=%d windows=%d" % (len(A), best_unc, win))
