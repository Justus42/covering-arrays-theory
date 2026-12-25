#!/usr/bin/env python3
"""Kleinste blockierende Mengen S0 im lateinischen Hyperwuerfel P = {x : Summe x_i = 0 in F_q}.

Jede Teilmenge von P ist geradeneinfach (P ist ein Code mit Mindestabstand 2).
(a) Lift: S0 = {x in P : Summe x_i u_i in W}, u_i in F_q^dim paarweise verschieden (dim = 3 oder 4); S0 blockiert,
    wenn W jede Gerade von AG(dim,q) mit Richtung u_i - u_j trifft (hinreichend; blockierend wird nachgeprueft).
    |S0| = |W| q^(q+1-dim), also c0 = (|W| - q^(dim-1)) / q^(dim-3).
    CP-SAT minimiert |W| fuer mehrere Lagen der u_i (Kubik, Zufall, wenige Richtungen per Bergsteigen).
(b) Voll (q = 4, 5): CP-SAT minimiert |S0| direkt auf P (Klauseln: jede Flaeche F trifft S0 in P cap F),
    Startloesung aus (a).
Ausgabe: out/hull_q{q}_dim{dim}.json (Erzeuger), Protokoll auf stdout.
Aufruf: python3 hull_min.py q [dim] [Sekunden je Lage] [Lagen je Art] [Sekunden_voll]
"""
import json
from fractions import Fraction
import sys
import time
from itertools import combinations, product
from pathlib import Path

import numpy as np
from ortools.sat.python import cp_model

from lv_core import analyse, fmt, gfield, linear_form, params

OUT = Path(__file__).resolve().parent / "out"


def vec_add(a, b, add):
    return tuple(int(add[x, y]) for x, y in zip(a, b))


def vec_neg(a, q, add):
    return tuple(int(np.where(add[x] == 0)[0][0]) for x in a)


def vec_scale(c, a, mul):
    return tuple(int(mul[c, x]) for x in a)


DET = True  # deterministisch (verschraenkt, deterministische Zeit); --wand: 4 freie Worker, Wanduhr


def lift_min(q, U, add, mul, seconds, hint=None):
    pts = list(product(range(q), repeat=len(U[0])))
    idx = {p: k for k, p in enumerate(pts)}
    dirs = set()
    for i, j in combinations(range(len(U)), 2):
        v = vec_add(U[i], vec_neg(U[j], q, add), add)
        # Normalform der Richtung: erstes von 0 verschiedenes Element = 1
        f = next(x for x in v if x != 0)
        finv = next(c for c in range(1, q) if mul[f, c] == 1)
        dirs.add(vec_scale(finv, v, mul))
    m = cp_model.CpModel()
    w = [m.NewBoolVar(f"w{k}") for k in range(len(pts))]
    seen = set()
    for v in dirs:
        for p in pts:
            line = frozenset(idx[vec_add(p, vec_scale(t, v, mul), add)] for t in range(q))
            if line not in seen:
                seen.add(line)
                m.AddBoolOr([w[k] for k in line])
    m.Minimize(sum(w))
    if hint is not None:
        for k in range(len(pts)):
            m.AddHint(w[k], k in hint)
    s = cp_model.CpSolver()
    s.parameters.num_workers = 4
    if DET:
        # deterministisch: verschraenkte Suche mit 4 Workern, deterministische Zeit statt Wanduhr
        s.parameters.max_deterministic_time = seconds
        s.parameters.interleave_search = True
    else:
        s.parameters.max_time_in_seconds = seconds
    s.parameters.random_seed = 1
    st = s.Solve(m)
    W = [pts[k] for k in range(len(pts)) if s.Value(w[k])]
    return W, int(s.BestObjectiveBound()), s.StatusName(st), len(dirs)


def build_S0_lift(q, U, W, add, mul):
    n = q + 2
    r = len(U[0])
    P = linear_form(q, n, [1] * n, add, mul) == 0
    code = np.zeros(P.shape, dtype=np.int64)
    for k in range(r):
        code = code * q + linear_form(q, n, [U[i][k] for i in range(n)], add, mul)
    Wcode = np.zeros(q ** r, dtype=bool)
    for w in W:
        c = 0
        for a in w:
            c = c * q + a
        Wcode[c] = True
    return (P & Wcode[code]).astype(np.uint8)


def full_min(q, S_hint, seconds, add, mul):
    n, B, Q, J = params(q)
    P = linear_form(q, n, [1] * n, add, mul) == 0
    rows = np.argwhere(P)
    m = cp_model.CpModel()
    x = [m.NewBoolVar(f"x{k}") for k in range(len(rows))]
    for i, j in combinations(range(n), 2):
        keep = [k for k in range(n) if k not in (i, j)]
        key = np.zeros(len(rows), dtype=np.int64)
        for k in keep:
            key = key * q + rows[:, k]
        order = np.argsort(key, kind="stable")
        ks = key[order]
        starts = np.flatnonzero(np.r_[True, ks[1:] != ks[:-1]])
        ends = np.r_[starts[1:], len(ks)]
        for a, b in zip(starts, ends):
            m.AddBoolOr([x[int(t)] for t in order[a:b]])
    m.Minimize(sum(x))
    if S_hint is not None:
        for k, r in enumerate(rows):
            m.AddHint(x[k], bool(S_hint[tuple(r)]))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = seconds
    s.parameters.num_workers = 4
    s.parameters.random_seed = 1
    st = s.Solve(m)
    S = np.zeros((q,) * n, dtype=np.uint8)
    for k, r in enumerate(rows):
        if s.Value(x[k]):
            S[tuple(r)] = 1
    return S, int(s.BestObjectiveBound()), s.StatusName(st)


def affine_rank(U, q, add, mul):
    """Rang der Differenzen u_i - u_0 ueber F_q (Gauss)."""
    neg = [int(np.where(add[x] == 0)[0][0]) for x in range(q)]
    inv = {a: next(c for c in range(1, q) if mul[a, c] == 1) for a in range(1, q)}
    M = [[int(add[a, neg[b]]) for a, b in zip(u, U[0])] for u in U[1:]]
    r = 0
    for c in range(len(U[0])):
        piv = next((i for i in range(r, len(M)) if M[i][c]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        f = inv[M[r][c]]
        M[r] = [int(mul[f, x]) for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c]:
                g = M[i][c]
                M[i] = [int(add[x, neg[int(mul[g, y])]]) for x, y in zip(M[i], M[r])]
        r += 1
    return r


def ndirs(U, q, add, mul):
    neg = [int(np.where(add[x] == 0)[0][0]) for x in range(q)]
    D = set()
    for i, j in combinations(range(len(U)), 2):
        v = tuple(int(add[a, neg[b]]) for a, b in zip(U[i], U[j]))
        f = next(x for x in v if x != 0)
        finv = next(c for c in range(1, q) if mul[f, c] == 1)
        D.add(vec_scale(finv, v, mul))
    return len(D)


def main():
    global DET
    if "--wand" in sys.argv:
        DET = False
        sys.argv.remove("--wand")
    q = int(sys.argv[1])
    dim = int(sys.argv[2]) if len(sys.argv) > 2 else 3
    t_lift = float(sys.argv[3]) if len(sys.argv) > 3 else 20
    nconf = int(sys.argv[4]) if len(sys.argv) > 4 else 6
    t_full = float(sys.argv[5]) if len(sys.argv) > 5 else 0
    n, B, Q, J = params(q)
    add, mul = gfield(q)
    rng = np.random.default_rng(20261225 + 10 * q + dim)
    allpts = list(product(range(q), repeat=dim))
    A = q ** (dim - 1)

    def c0_of(size_w):
        return Fraction(size_w - A, q ** (dim - 3))

    def rand_conf():
        while True:
            U = [allpts[k] for k in rng.choice(len(allpts), size=n, replace=False)]
            if affine_rank(U, q, add, mul) == dim:
                return U

    configs = []
    if dim == 3:
        cub = []
        for t in range(q):
            t2 = int(mul[t, t])
            cub.append((t, t2, int(mul[t2, t])))
        extra = [p for p in allpts if p not in cub]
        configs.append(("kubik+2", cub + [extra[0], extra[-1]]))
    for r in range(nconf):
        configs.append((f"zufall{r}", rand_conf()))
    # wenige Richtungen bei vollem affinem Rang (Bergsteigen)
    for r in range(nconf):
        U = rand_conf()
        nd = ndirs(U, q, add, mul)
        for _ in range(3000):
            V = list(U)
            V[int(rng.integers(n))] = allpts[int(rng.integers(len(allpts)))]
            if len(set(V)) < n or affine_rank(V, q, add, mul) < dim:
                continue
            m = ndirs(V, q, add, mul)
            if m <= nd:
                nd, U = m, V
        configs.append((f"wenig{r}", U))
    best = None
    t0 = time.time()
    for name, U in configs:
        W, bound, status, nd = lift_min(q, U, add, mul, t_lift)
        print(f"q={q} dim={dim} Lage={name:8s} Richtungen={nd:3d} |W|={len(W)} (Schranke {bound}, {status}) "
              f"c0={float(c0_of(len(W))):.3f}", flush=True)
        if best is None or len(W) < len(best[2]):
            best = (name, U, W)
    name, U, W = best
    S0 = build_S0_lift(q, U, W, add, mul)
    r = analyse(S0, q)
    assert r["geradeneinfach"] and r["blocking"]
    assert Fraction(r["d"], Q) == c0_of(len(W))
    print(f"q={q} dim={dim} bester Lift ({name}): {fmt(r)}")
    res = {"q": q, "dim": dim, "mode": "lift", "U": U, "W": W, "c0": float(c0_of(len(W))), "L": r["L"],
           "H0": r["H0"]}
    if t_full > 0:
        S1, bound, status = full_min(q, S0, t_full, add, mul)
        r1 = analyse(S1, q)
        assert r1["geradeneinfach"] and r1["blocking"]
        print(f"q={q} voll auf P: {fmt(r1)}  (CP-SAT {status}, Schranke |S0| >= {bound})")
        res["full"] = {"rows": [list(map(int, x)) for x in np.argwhere(S1)], "bound": bound, "status": status,
                       "c0": (int(S1.sum()) - B) / Q}
    OUT.mkdir(exist_ok=True)
    (OUT / f"hull_q{q}_dim{dim}.json").write_text(json.dumps(res))
    print(f"q={q} dim={dim} Laufzeit {time.time() - t0:.1f} s")


if __name__ == "__main__":
    main()
