"""MILP for the Dinkelbach step of rho_q (task A3), one model, two solvers (CP-SAT, HiGHS).

Two formulations of the same integer objective (see docs/fernziel/R3_TQ_RHO_EXAKT.md):

form "A" (as proposed in AUFTRAG_R3_TQ_RHO_EXAKT.md), for target rho* = a/b:
    minimise  b * [ n (3 q k - X) + 3 q T ] - a * n q k ,     k = sum x - q,
  x_c in {0,1} per cell; l_g in {0,1} per axis line, l_g >= x_c (c in g), l_g <= sum_{c in g} x_c;
  y_w^{ij} <= l_{g_i(w)}, y_w^{ij} <= l_{g_j(w)}, y_w^{ij} <= 1 - x_w   (X = sum y);
  t_w >= l_1 + l_2 + l_3 - 2 - 3 x_w, t_w >= 0                         (T = sum t);
  every plane: sum x >= 1;  sum x >= q + 1.
  At an optimum y = [both lines occupied, w not in S], t = [all three occupied, w not in S].

form "V" (identity (I) of the report: 2qk rho(S) = 3(q+1)k - 3q(q-1) + q r_S + V_1 + 3(q-2)/n V_3):
    minimise  n (3(q+1) b - 2 q a) k + n q b r + n b V_1 + 3 (q-2) b V_3 - 3 n q (q-1) b
  with r = 3 sum x - sum l, v1_w >= l_i - l_j - l_h - x_w ({i,j,h} = {0,1,2}), t_w >= l_1+l_2+l_3-2-x_w,
  V_1 = sum v1, V_3 = sum t; same x, l, plane and size constraints.
  For every feasible integer S, objective_V(S) = 2 * objective_A(S).
  Optional kbound=True adds k * (3(q+1) b - 2 q a) <= 3 q (q-1) b - 1 (from (I): every S violating it has
  objective >= 0, so the minimum stays >= 0 iff it did before; used only when 3(q+1)b > 2qa).

Optional symmetry breaking (symbreak=True):
  plane sizes m_{i,0} >= m_{i,1} >= ... >= m_{i,q-1} for every axis i, and m_{0,0} >= m_{1,0} >= m_{2,0}.
"""
import time
from itertools import product

PAIRS = ((0, 1), (0, 2), (1, 2))


def line_of(w, i):
    """Axis line through w in direction i (coordinate i varies)."""
    return (i, tuple(w[j] for j in range(3) if j != i))


def structure(q):
    C = list(product(range(q), repeat=3))
    lines = {}
    for w in C:
        for i in range(3):
            lines.setdefault(line_of(w, i), []).append(w)
    return C, lines


def objective_coeffs(q, a, b):
    """form A: per-point, per-y, per-t coefficients and constant."""
    n = q + 2
    cx = (3 * b - a) * n * q
    return cx, -b * n, 3 * q * b, -cx * q


def build(q, a, b, form="V", fixed=None, symbreak=True, min_size=None, kbound=False):
    """Return (names, cost, const, rows, idx); all variables binary; rows = (lo, hi, [(idx, coef)])."""
    C, lines = structure(q)
    n = q + 2
    names, cost = [], []
    idx = {}

    def var(key, c=0):
        idx[key] = len(names)
        names.append(key)
        cost.append(c)
        return idx[key]
    INF = None
    rows = []
    for w in C:
        var(("x", w))
    for g in lines:
        var(("l", g))
    X = [idx["x", w] for w in C]
    for g, ws in lines.items():
        for w in ws:
            rows.append((0, INF, [(idx["l", g], 1), (idx["x", w], -1)]))
        rows.append((0, INF, [(idx["x", w], 1) for w in ws] + [(idx["l", g], -1)]))
    if form == "A":
        cx, cy, ct, const = objective_coeffs(q, a, b)
        for j in X:
            cost[j] = cx
        for w in C:
            Li = [idx["l", line_of(w, i)] for i in range(3)]
            for p in PAIRS:
                yi = var(("y", w, p), cy)
                rows.append((INF, 0, [(yi, 1), (Li[p[0]], -1)]))
                rows.append((INF, 0, [(yi, 1), (Li[p[1]], -1)]))
                rows.append((INF, 1, [(yi, 1), (idx["x", w], 1)]))
            ti = var(("t", w), ct)
            rows.append((-2, INF, [(ti, 1)] + [(li, -1) for li in Li] + [(idx["x", w], 3)]))
    elif form == "V":
        ck = n * (3 * (q + 1) * b - 2 * q * a)
        # k = sum x - q ; r = 3 sum x - sum l
        for j in X:
            cost[j] = ck + 3 * n * q * b
        for g in lines:
            cost[idx["l", g]] = -n * q * b
        const = -ck * q - 3 * n * q * (q - 1) * b
        for w in C:
            Li = [idx["l", line_of(w, i)] for i in range(3)]
            v1 = var(("v1", w), n * b)
            for i in range(3):
                o = [Li[j] for j in range(3) if j != i]
                rows.append((0, INF, [(v1, 1), (Li[i], -1), (o[0], 1), (o[1], 1), (idx["x", w], 1)]))
            ti = var(("t", w), 3 * (q - 2) * b)
            rows.append((-2, INF, [(ti, 1)] + [(li, -1) for li in Li] + [(idx["x", w], 1)]))
        if kbound and 3 * (q + 1) * b > 2 * q * a:
            cK = 3 * (q + 1) * b - 2 * q * a
            # k * cK <= 3q(q-1)b - 1  <=>  cK * sum x <= 3q(q-1)b - 1 + cK q
            rows.append((INF, 3 * q * (q - 1) * b - 1 + cK * q, [(j, cK) for j in X]))
    else:
        raise ValueError(form)
    plane = {}
    for i in range(3):
        for v in range(q):
            plane[i, v] = [idx["x", w] for w in C if w[i] == v]
            rows.append((1, INF, [(j, 1) for j in plane[i, v]]))
    rows.append((q + 1 if min_size is None else min_size, INF, [(j, 1) for j in X]))
    if symbreak:
        for i in range(3):
            for v in range(q - 1):
                rows.append((0, INF, [(j, 1) for j in plane[i, v]] + [(j, -1) for j in plane[i, v + 1]]))
        for i in range(2):
            rows.append((0, INF, [(j, 1) for j in plane[i, 0]] + [(j, -1) for j in plane[i + 1, 0]]))
    if fixed is not None:
        for w in C:
            v = 1 if w in fixed else 0
            rows.append((v, v, [(idx["x", w], 1)]))
    return names, cost, const, rows, idx


def _extract(names, val, form):
    S = sorted(nm[1] for nm, v in zip(names, val) if nm[0] == "x" and v)
    out = dict(S=S)
    out["T"] = sum(v for nm, v in zip(names, val) if nm[0] == "t")
    if form == "A":
        out["X"] = sum(v for nm, v in zip(names, val) if nm[0] == "y")
    else:
        out["r"] = 3 * len(S) - sum(v for nm, v in zip(names, val) if nm[0] == "l")
        out["V1"] = sum(v for nm, v in zip(names, val) if nm[0] == "v1")
    return out


def solve_cpsat(q, a, b, form="V", fixed=None, symbreak=True, time_limit=None, workers=4,
                hint=None, log=False, min_size=None, kbound=False):
    from ortools.sat.python import cp_model
    names, cost, const, rows, idx = build(q, a, b, form, fixed, symbreak, min_size, kbound)
    m = cp_model.CpModel()
    v = [m.NewBoolVar(str(i)) for i in range(len(names))]
    for lo, hi, ent in rows:
        e = sum(c * v[j] for j, c in ent)
        if lo is not None and hi is not None and lo == hi:
            m.Add(e == lo)
        else:
            if lo is not None:
                m.Add(e >= lo)
            if hi is not None:
                m.Add(e <= hi)
    m.Minimize(sum(c * v[j] for j, c in enumerate(cost) if c) + const)
    if hint is not None:
        for nm in names:
            if nm[0] == "x":
                m.AddHint(v[idx[nm]], 1 if nm[1] in hint else 0)
    s = cp_model.CpSolver()
    s.parameters.num_workers = workers
    if time_limit:
        s.parameters.max_time_in_seconds = time_limit
    s.parameters.log_search_progress = log
    t0 = time.time()
    st = s.Solve(m)
    res = dict(solver="cpsat", status=s.StatusName(st), time=time.time() - t0, obj=None, bound=None)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        res["obj"] = round(s.ObjectiveValue())
        res["bound"] = s.BestObjectiveBound()
        res.update(_extract(names, [s.Value(x) for x in v], form))
    elif st == cp_model.INFEASIBLE:
        res["infeasible"] = True
    return res


def solve_highs(q, a, b, form="V", fixed=None, symbreak=True, time_limit=None, threads=4, log=False,
                min_size=None, kbound=False, relax=False):
    import highspy
    import numpy as np
    names, cost, const, rows, idx = build(q, a, b, form, fixed, symbreak, min_size, kbound)
    h = highspy.Highs()
    h.setOptionValue("output_flag", bool(log))
    h.setOptionValue("mip_rel_gap", 0.0)
    h.setOptionValue("mip_abs_gap", 1e-6)
    h.setOptionValue("threads", threads)
    if time_limit:
        h.setOptionValue("time_limit", float(time_limit))
    N = len(names)
    h.addVars(N, np.zeros(N), np.ones(N))
    h.changeColsCost(N, np.arange(N, dtype=np.int32), np.array(cost, dtype=float))
    if not relax:
        h.changeColsIntegrality(N, np.arange(N, dtype=np.int32),
                                np.array([highspy.HighsVarType.kInteger] * N))
    h.changeObjectiveOffset(float(const))
    INF = highspy.kHighsInf
    for lo, hi, ent in rows:
        h.addRow(-INF if lo is None else float(lo), INF if hi is None else float(hi), len(ent),
                 np.array([e[0] for e in ent], dtype=np.int32), np.array([float(e[1]) for e in ent]))
    t0 = time.time()
    st_run = h.run()
    assert st_run != highspy.HighsStatus.kError, "HiGHS run error"
    info = h.getInfo()
    res = dict(solver="highs", status=h.modelStatusToString(h.getModelStatus()), time=time.time() - t0,
               bound=info.mip_dual_bound, obj=None)
    if relax:
        res["obj"] = info.objective_function_value
        return res
    if h.getModelStatus() == highspy.HighsModelStatus.kInfeasible:
        res["infeasible"] = True
    if info.primal_solution_status == 2:
        sol = h.getSolution().col_value
        res["obj"] = round(info.objective_function_value)
        res.update(_extract(names, [int(round(x)) for x in sol], form))
    return res
