"""Abnahme RESTMENGE (ChatGPT, 09.12.2026): eigene Nachprüfung (Prüfer: Claude).

A) q = 9, FC: 27er-Zeuge meidet K (jede Differenz außerhalb aller Sekantenebenen);
   13-Hyperebenen-Zertifikat: jede Richtung außerhalb K liegt in höchstens einer der 13,
   also m <= 1 + (q-1)*13/4 = 27.
B) q = 5, FC: max #R exakt per ILP (HiGHS, eigenes Modell, längeres Zeitlimit).
Aufruf: python3 -I abnahme_restmenge_check.py
"""
import importlib.util
import itertools
import os

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp

here = os.path.dirname(os.path.abspath(__file__))
spec = importlib.util.spec_from_file_location("k", os.path.join(here, "abnahme_k4l_bau_check.py"))
k = importlib.util.module_from_spec(spec)
spec.loader.exec_module(k)


def setup(q, lams):
    add, mul = k.field(q)
    vadd = lambda u, v: tuple(add(a, b) for a, b in zip(u, v))
    smul = lambda c, v: tuple(mul(c, a) for a in v)
    neg = {a: next(b for b in range(q) if add(a, b) == 0) for a in range(q)}
    vsub = lambda u, v: vadd(u, tuple(neg[b] for b in v))
    planes = [frozenset(vadd(smul(s, a), smul(t, b)) for s in range(q) for t in range(q))
              for a, b in itertools.combinations(lams, 2)]
    K = set().union(*planes)
    dot = lambda u, v: __import__("functools").reduce(add, (mul(a, b) for a, b in zip(u, v)), 0)
    return add, mul, vadd, vsub, planes, K, dot


def proj_points(q, mul):
    pts = []
    for v in itertools.product(range(q), repeat=4):
        if any(v) and next(x for x in v if x) == 1:
            pts.append(v)
    return pts


def check_q9():
    q = 9
    lams = [(1,0,0,0),(1,1,1,1),(1,2,1,2),(1,3,2,6),(1,4,6,7),(1,5,3,8),(1,6,2,3),(1,7,3,4),(1,8,6,5),(0,0,0,1),(0,1,0,0)]
    R = [(0,0,0,0),(1,6,0,7),(8,0,3,6),(4,0,6,3),(7,0,8,4),(3,6,4,3),(6,0,1,2),(7,6,1,6),(0,3,7,7),(0,6,5,5),(6,3,8,6),(5,3,2,3),(6,6,3,4),(4,6,2,8),(2,0,5,7),(2,3,0,5),(3,3,6,8),(8,6,8,2),(3,0,2,1),(8,3,1,4),(5,6,6,1),(2,6,7,0),(4,3,4,1),(1,0,7,5),(7,3,3,2),(5,0,4,8),(1,3,5,0)]
    add, mul, vadd, vsub, planes, K, dot = setup(q, lams)
    print(f"q=9 FC: L = {len(set(planes))}, #K = {len(K)}")
    bad = sum(1 for x, y in itertools.permutations(R, 2) if vsub(x, y) in K)
    print(f"  27er-Zeuge: #R = {len(set(R))}, Differenzen in K: {bad}")
    normals = [(0,0,0,1),(1,0,1,0),(1,0,1,1),(1,0,1,2),(1,0,2,0),(1,0,2,3),(1,0,2,6),(1,0,3,0),(1,0,3,4),(1,0,3,8),(1,0,6,0),(1,0,6,5),(1,0,6,7)]
    P = [p for p in proj_points(q, mul) if p not in K]
    hmax = max(sum(dot(n, p) == 0 for n in normals) for p in P)
    s = min(13 - q * sum(dot(n, p) == 0 for n in normals) for p in P)
    print(f"  Zertifikat: Richtungen außerhalb K {len(P)}, max. Hyperebenen je Richtung {hmax}, s = {s}, Schranke 1 + floor(8*13/s) = {1 + (8*13)//s}")


def check_q5(tlim=600):
    q = 5
    lams = [(1,0,0,0),(1,1,1,1),(1,2,4,3),(1,3,4,2),(1,4,1,4),(0,0,0,1),(0,1,0,0)]
    add, mul, vadd, vsub, planes, K, dot = setup(q, lams)
    pts = list(itertools.product(range(q), repeat=4))
    idx = {p: i for i, p in enumerate(pts)}
    rows = []
    for U in planes:
        seen = set()
        for v in pts:
            key = min(vadd(v, u) for u in U)
            if key in seen:
                continue
            seen.add(key)
            r = np.zeros(len(pts))
            for u in U:
                r[idx[vadd(key, u)]] = 1
            rows.append(r)
    A = np.array(rows)
    lb = np.zeros(len(pts)); lb[idx[(0, 0, 0, 0)]] = 1
    res = milp(-np.ones(len(pts)), integrality=np.ones(len(pts)), bounds=Bounds(lb, np.ones(len(pts))),
               constraints=LinearConstraint(A, 0, 1), options={"time_limit": tlim, "mip_rel_gap": 0})
    best = -round(res.fun) if res.x is not None else None
    print(f"q=5 FC: ILP Status {res.status} ({'optimal' if res.status == 0 else 'Zeitgrenze'}), max #R = {best}, Dualschranke {getattr(res, 'mip_dual_bound', None)}")


if __name__ == "__main__":
    check_q9()
    check_q5()
