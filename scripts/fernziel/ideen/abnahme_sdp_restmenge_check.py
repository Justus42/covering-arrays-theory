"""Abnahme SDP-RESTMENGE (Claude Code, PR #338): eigene Nachprüfung (Prüfer: Claude).

A) Plausibilitätsprobe der Relaxation an einer neuen Lage, die im Lauf nicht vorkam: q = 4, FC
   (Kubik (1,t,t^2,t^3) und (0,0,0,1), (0,1,0,0)). Exaktes M(Λ) unabhängig per ILP (HiGHS,
   eigenes Modell: max Σx, x_u + x_v ≤ 1 für u − v ∈ K∖0). Die SDP-Schranke aus dem Code des
   Laufs muss ≥ M sein (sonst wäre eine Bedingung ungültig).
B) Reproduktion q = 5 FC (Stufe LP und SDP, Clarabel) mit dem Code des Laufs.
Aufruf: python3 -I abnahme_sdp_restmenge_check.py   (braucht clarabel, scs, numpy, scipy)
"""
import importlib.util
import itertools
import os
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp
from scipy.sparse import lil_matrix

here = os.path.dirname(os.path.abspath(__file__))
sdpdir = os.path.join(here, "..", "sdp_restmenge")
sys.path.insert(0, sdpdir)
spec = importlib.util.spec_from_file_location("k", os.path.join(here, "abnahme_k4l_bau_check.py"))
k = importlib.util.module_from_spec(spec); spec.loader.exec_module(k)
import geom  # noqa: E402  (Code des Laufs)


def fc_lage(q):
    add, mul = k.field(q)
    return [(1, t, mul(t, t), mul(t, mul(t, t))) for t in range(q)] + [(0, 0, 0, 1), (0, 1, 0, 0)]


def exaktes_M(q, lams):
    add, mul = k.field(q)
    neg = {a: next(b for b in range(q) if add(a, b) == 0) for a in range(q)}
    planes = set()
    for a, b in itertools.combinations(lams, 2):
        for s in range(q):
            for t in range(q):
                planes.add(tuple(add(mul(s, x), mul(t, y)) for x, y in zip(a, b)))
    V = list(itertools.product(range(q), repeat=4))
    idx = {v: i for i, v in enumerate(V)}
    rows = []
    for u, v in itertools.combinations(V, 2):
        dlt = tuple(add(x, neg[y]) for x, y in zip(u, v))
        if dlt in planes:
            rows.append((idx[u], idx[v]))
    A = lil_matrix((len(rows) + 1, len(V)))
    for r, (i, j) in enumerate(rows):
        A[r, i] = 1; A[r, j] = 1
    A[len(rows), idx[(0, 0, 0, 0)]] = 1  # Translation: 0 ∈ R o.B.d.A.
    lb = np.r_[np.zeros(len(rows)), 1]; ub = np.r_[np.ones(len(rows)), 1]
    res = milp(-np.ones(len(V)), constraints=LinearConstraint(A.tocsr(), lb, ub),
               integrality=np.ones(len(V)), bounds=Bounds(0, 1), options={"time_limit": 600})
    return int(round(-res.fun)), res.status, len(planes)


def sdp_lauf(q, lage, stufe):
    import sdp_restmenge
    sys.argv = ["sdp_restmenge.py", "--q", str(q), "--lage", lage, "--stufe", stufe, "--solver", "clarabel"]
    sdp_restmenge.main()


if __name__ == "__main__":
    lams4 = fc_lage(4)
    geom.LAGEN[(4, "FC")] = lams4
    M4, st, nK = exaktes_M(4, lams4)
    print(f"q=4 FC (neu): Spalten {lams4}; #K = {nK}; exaktes M per ILP = {M4} (Status {st})", flush=True)
    for q, lage, stufe in [(4, "FC", "lp"), (4, "FC", "sdp"), (5, "FC", "lp"), (5, "FC", "sdp")]:
        print(f"--- Lauf q={q} {lage} {stufe}", flush=True)
        sdp_lauf(q, lage, stufe)
