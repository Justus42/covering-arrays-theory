"""Vorprüfung vor dem Fable-Auftrag K4-L (Orchestrator R3/R4, 09.12.2026).

Frage: Ist die vermutete Schranke q^2(q-1) <= (q+1)d + L d(d+1) mit L = L(Lambda)
(Zahl der verschiedenen Ebenen <l_i,l_j>) an exakten kleinen Minima verletzt?
Exaktes min |W| per ILP (HiGHS) für die Kandidaten aus korang4_kandidaten.json,
q = 3 und q = 4. Aufruf: python3 -I vorpruefung_k4l.py <korang4_kandidaten.json>
"""
import itertools
import json
import sys

import numpy as np
from scipy.optimize import Bounds, LinearConstraint, milp


def field(q):
    if q in (2, 3, 5, 7):
        return (lambda a, b: (a + b) % q), (lambda a, b: (a * b) % q)
    if q == 4:  # F_2[x]/(x^2+x+1), Element c0 + 2 c1
        def mul(a, b):
            r = 0
            for i in range(2):
                if (b >> i) & 1:
                    r ^= a << i
            if r & 4:
                r ^= 0b111
            return r
        return (lambda a, b: a ^ b), mul
    raise ValueError(q)


def run(cands, q, tlim):
    add, mul = field(q)
    pts = list(itertools.product(range(q), repeat=4))
    idx = {p: i for i, p in enumerate(pts)}
    vadd = lambda u, v: tuple(add(a, b) for a, b in zip(u, v))
    smul = lambda c, v: tuple(mul(c, a) for a in v)
    out = []
    for c in cands:
        if c["q"] != q or (q == 4 and c["familie"].startswith("FD")):
            continue
        lams = [tuple(l) for l in c["lambdas"]]
        planes = {frozenset(vadd(smul(s, a), smul(t, b)) for s in range(q) for t in range(q))
                  for a, b in itertools.combinations(lams, 2)}
        L = len(planes)
        if any(len(U) < q * q for U in planes):
            out.append((c["id"], L, "abhaengiges Paar", None, None))
            continue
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
        lb = np.zeros(len(pts)); lb[idx[(0,) * 4]] = 1
        res = milp(np.ones(len(pts)), integrality=np.ones(len(pts)),
                   bounds=Bounds(lb, np.ones(len(pts))),
                   constraints=LinearConstraint(A, 1, np.inf),
                   options={"time_limit": tlim, "mip_rel_gap": 0})
        best = round(res.fun) if res.x is not None else None
        dual = getattr(res, "mip_dual_bound", None)
        J = len(lams) * (len(lams) - 1) // 2
        dJ = next(d for d in range(1, 10**4) if q*q*(q-1) <= (q+1)*d + J*d*(d+1))
        dL = next(d for d in range(1, 10**4) if q*q*(q-1) <= (q+1)*d + L*d*(d+1))
        out.append((c["id"], L, res.status, best, dual, dJ, dL))
    return out


def main():
    cands = json.load(open(sys.argv[1]))
    print("id | L | status (0 = optimal) | min|W| | duale Schranke | delta | K4 mit J: delta>= | Vermutung mit L: delta>= | verletzt?")
    for q, tl in ((3, 60), (4, 90)):  # q = 4 ohne FD (Rechenzeit)
        for r in run(cands, q, tl):
            if len(r) == 5:
                print(" | ".join(map(str, r)))
                continue
            cid, L, st, best, dual, dJ, dL = r
            delta = best - q*q if best is not None else None
            viol = (st == 0 and delta is not None and delta < dL)
            print(f"{cid} | {L} | {st} | {best} | {dual} | {delta} | {dJ} | {dL} | {'JA' if viol else 'nein'}")


if __name__ == "__main__":
    main()
