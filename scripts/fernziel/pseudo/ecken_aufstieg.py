"""Obere Schranken fuer delta_pseudo, zweiter Weg: bei festem delta ||F||^2 ueber dem Polytop
P_delta = {0 <= E <= q-1, sum F = delta} maximieren (konvexe Maximierung, Ecken-Aufstieg:
F <- argmax <F_k, F> ueber P_delta) aus Zufallsrichtungen; danach Bisektion in delta.

Aufruf: python3 ecken_aufstieg.py q restarts seed delta_lo delta_hi [bisektionsschritte]
"""
import sys
import numpy as np
import scipy.sparse as sp
from scipy.optimize import linprog
import aq

q = int(sys.argv[1]); R = int(sys.argv[2]); seed = int(sys.argv[3])
lo, hi = float(sys.argv[4]), float(sys.argv[5]); steps = int(sys.argv[6]) if len(sys.argv) > 6 else 8
rng = np.random.default_rng(seed)
a = aq.Aq(q)
n, A = a.n, a.A
Lall = np.concatenate(a.lines)
nl = Lall.shape[0]
M = sp.csr_matrix((np.ones(nl * q), (np.repeat(np.arange(nl), q), Lall.ravel())), shape=(nl, n))
A_ub = sp.vstack([M, -M]).tocsr()
b_ub = np.concatenate([np.full(nl, q - 1.0), np.zeros(nl)])
target = (1 - 1 / q) * A


def ascend(dl, g):
    F = None
    last = -1
    for _ in range(60):
        res = linprog(-g, A_ub=A_ub, b_ub=b_ub, A_eq=np.ones((1, n)), b_eq=[dl],
                      bounds=(None, None), method="highs")
        F = res.x
        val = F @ F
        if val <= last + 1e-9:
            break
        last = val
        g = F
    return F


def best_norm(dl):
    best, bF = -1, None
    for r in range(R):
        g = rng.standard_normal(n)
        F = ascend(dl, g)
        if F @ F > best:
            best, bF = F @ F, F
    return best, bF


bestF = None
for it in range(steps):
    mid = (lo + hi) / 2
    nv, F = best_norm(mid)
    ok = nv >= target
    print(f"delta={mid:.5f}: max ||F||^2 gefunden {nv:.4f} (Ziel {target:.4f}) -> {'zulaessig' if ok else 'nicht gefunden'}",
          flush=True)
    if ok:
        hi, bestF = mid, F
    else:
        lo = mid
print(f"\nkleinstes delta mit gefundener Pseudoloesung: {hi:.5f}")
if bestF is not None:
    np.save(f"roh/ecken_best_q{q}_s{seed}.npy", bestF)
    E = M @ bestF
    vals, cnts = np.unique(np.round(E, 5), return_counts=True)
    print("E-Werte:", dict(zip(vals.tolist(), cnts.tolist())))
