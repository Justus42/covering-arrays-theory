"""KORANG4-SUCHE: (1) M aus Abnahme #317 bildet die Spalten von FA (q = 5) exakt auf die von F0 ab;
(2) LP-Relaxation der ILPs (q = 4, 5, ohne x_0 = 1 und mit x_0 = 1), HiGHS ueber scipy.linprog."""
import json, sys
import numpy as np
from scipy.optimize import linprog
from korang4_gf import GF, Vec4
from korang4_suche import F0_LAMBDA, cand_FA, build_ilp
from korang4_warmstart import apply
F = GF(5); V = Vec4(F)
M = [[0, 1, 0, 0], [1, 4, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
img = [apply(F, M, p) for p in cand_FA(F)]
print("M invertierbar:", V.rank([tuple(r) for r in M]) == 4)
print("M * FA-Spalten:", img)
print("gleich F0-Spalten (als Liste, exakt):", img == [tuple(p) for p in F0_LAMBDA] or sorted(img) == sorted(map(tuple, F0_LAMBDA)))
cands = {c["id"]: c for c in json.load(open(sys.argv[1]))}
for cid, lam in [("q5_F0", F0_LAMBDA)] + [(i, cands[i]["lambdas"]) for i in sys.argv[2:]]:
    q = int(cid[1])
    Vq = Vec4(GF(q))
    A, L = build_ilp(Vq, [tuple(x) for x in lam])
    for fix in (False, True):
        lb = np.zeros(Vq.n); lb[0] = 1.0 if fix else 0.0
        r = linprog(np.ones(Vq.n), A_ub=-A, b_ub=-np.ones(A.shape[0]),
                    bounds=list(zip(lb, np.ones(Vq.n))), method="highs")
        print(f"{cid}: LP-Relaxation (x_0 = 1: {fix}) = {r.fun:.4f}")
