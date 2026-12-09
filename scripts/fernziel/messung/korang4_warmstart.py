"""KORANG4-SUCHE, zweiter Durchgang, Teil B: F0 (q = 5) mit Warmstart (bekanntes W, 34 Punkte).

Modell wie korang4_suche.build_ilp (x_w in {0,1}, je verschiedenem U und Nebenklasse >= 1,
x_0 = 1), geloest mit highspy direkt (setSolution). Dazu: Matrix g in GL(4,5), die FA auf F0
abbildet (Punktmengen, Spalten bis auf Skalierung), und Pruefung, dass g die U-Mengen ineinander
ueberfuehrt.

Aufruf: python3 korang4_warmstart.py <outdir> [zeitgrenze_s]
"""
import json
import math
import os
import sys
import time
import importlib.metadata as md

import numpy as np
import highspy

from korang4_gf import GF, Vec4
from korang4_suche import F0_LAMBDA, F0_W, build_ilp, cand_FA, criterion, distinct_U, k4_ok, normalize

# g = diag(A, I_2) mit A = [[1, 1], [0, 4]] (Spalten A e1 = (1,0), A e2 = (1,4))
G_FA_F0 = [[1, 1, 0, 0], [0, 4, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]


def apply(F, g, x):
    return tuple(_dot(F, row, x) for row in g)


def _dot(F, a, x):
    s = 0
    for ai, xi in zip(a, x):
        s = F.add[s][F.mul[ai][xi]]
    return s


def fa_to_f0(V):
    F = V.F
    fa = cand_FA(F)
    img = {normalize(F, apply(F, G_FA_F0, p)) for p in fa}
    f0 = {normalize(F, p) for p in F0_LAMBDA}
    det_ok = V.rank([tuple(r) for r in G_FA_F0]) == 4
    U_fa = {U for U, _ in distinct_U(V, fa)}
    U_f0 = {U for U, _ in distinct_U(V, F0_LAMBDA)}
    U_img = {frozenset(V.encode(apply(F, G_FA_F0, V.decode(u))) for u in U) for U in U_fa}
    return {"g": G_FA_F0, "g_invertierbar": det_ok, "punktmengen_gleich": img == f0,
            "U_mengen_gleich": U_img == U_f0, "L_FA": len(U_fa), "L_F0": len(U_f0)}


def main():
    out = sys.argv[1]
    tlim = float(sys.argv[2]) if len(sys.argv) > 2 else 3600.0
    os.makedirs(out, exist_ok=True)
    F = GF(5)
    V = Vec4(F)
    rep = {"highspy": md.version("highspy"), "highs": highspy.Highs().version(),
           "zeitgrenze_s": tlim}
    rep["FA_auf_F0"] = fa_to_f0(V)
    print(json.dumps(rep["FA_auf_F0"]), flush=True)

    A, L = build_ilp(V, F0_LAMBDA)
    A = A.tocsc()
    n = V.n
    W0 = [V.encode(tuple(int(c) for c in s)) for s in F0_W]
    x0 = np.zeros(n)
    x0[W0] = 1.0
    assert (A @ x0 >= 1).all() and x0[0] == 1

    h = highspy.Highs()
    h.setOptionValue("output_flag", True)
    h.setOptionValue("log_to_console", False)
    h.setOptionValue("log_file", os.path.join(out, "korang4_B_highs.log"))
    h.setOptionValue("time_limit", tlim)
    h.setOptionValue("mip_rel_gap", 0.0)
    h.setOptionValue("random_seed", 0)
    h.setOptionValue("threads", 1)
    inf = highspy.kHighsInf
    lp = highspy.HighsLp()
    lp.num_col_ = n
    lp.num_row_ = A.shape[0]
    lp.col_cost_ = np.ones(n)
    lb = np.zeros(n)
    lb[0] = 1.0
    lp.col_lower_ = lb
    lp.col_upper_ = np.ones(n)
    lp.row_lower_ = np.ones(A.shape[0])
    lp.row_upper_ = np.full(A.shape[0], inf)
    lp.a_matrix_.format_ = highspy.MatrixFormat.kColwise
    lp.a_matrix_.start_ = A.indptr.astype(np.int32)
    lp.a_matrix_.index_ = A.indices.astype(np.int32)
    lp.a_matrix_.value_ = A.data.astype(float)
    lp.integrality_ = [highspy.HighsVarType.kInteger] * n
    h.passModel(lp)
    sol = highspy.HighsSolution()
    sol.col_value = list(x0)
    sol.value_valid = True
    st = h.setSolution(sol)
    rep["setSolution"] = str(st)
    t0, c0 = time.time(), time.process_time()
    h.run()
    rep["wall_s"] = round(time.time() - t0, 2)
    rep["cpu_s"] = round(time.process_time() - c0, 2)
    info = h.getInfo()
    rep["status"] = h.modelStatusToString(h.getModelStatus())
    rep["best"] = round(info.objective_function_value)
    rep["mip_dual_bound"] = info.mip_dual_bound
    rep["untere_schranke"] = int(math.ceil(info.mip_dual_bound - 1e-6))
    rep["mip_gap"] = info.mip_gap
    rep["mip_node_count"] = int(info.mip_node_count)
    x = np.array(h.getSolution().col_value)
    W = sorted(int(i) for i in np.flatnonzero(x > 0.5))
    rep["W"] = W
    rep["W_koord"] = ["".join(map(str, V.decode(w))) for w in W]
    rep["kriterium_A"] = bool(criterion(V, F0_LAMBDA, W)[0])
    rep["delta4"] = len(W) - 25
    rep["k4_ok"] = k4_ok(5, rep["delta4"])
    rep["N"] = 125 * len(W)
    rep.update({"id": "q5_F0_B", "q": 5, "familie": "F0", "L": L,
                "lambdas": [list(p) for p in F0_LAMBDA]})
    with open(os.path.join(out, "korang4_B.json"), "w") as fh:
        json.dump(rep, fh, indent=1)
    print({k: rep[k] for k in ("status", "best", "untere_schranke", "mip_gap", "wall_s",
                               "mip_node_count", "kriterium_A", "k4_ok")})


if __name__ == "__main__":
    main()
