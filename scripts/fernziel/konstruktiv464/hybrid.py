"""Familie 3 (Hybrid): ganze Orbits (Kosten |U|) + Einzelzeilen (Kosten 1), Ziel <= 327.
Schritt A (zerlegt): Tabu waehlt B Orbits (quot_tabu), CP-SAT deckt die fehlenden Tupel mit minimal vielen Zeilen.
Schritt B (voll): gewichtetes Set-Cover ueber alle Orbits und alle 4096 Zeilen, Hint aus Schritt A.
Aufruf: python3 hybrid.py <instanz-json> ..., siehe main()."""
import sys, json, subprocess, time, orbit
from ortools.sat.python import cp_model

TABU = "/tmp/claude-0/s/382751443115/scratchpad/quot_tabu2"


def tabu_sel(inst, B, iters, seed):
    out = subprocess.run([TABU, inst, str(B), str(iters), str(seed)], capture_output=True, text=True).stdout.split("\n")
    best = int(out[0].split()[1]); sel = [int(v) for v in out[1].split()[1:]]
    return best, sel


def missing_tuples(M, sel):
    rows = M.expand(sel)
    miss = []
    for qi, I in enumerate(orbit.QUADS):
        seen = {tuple(orbit.sym(r, i) for i in I) for r in rows}
        for t in range(256):
            tau = tuple((t >> (2 * j)) & 3 for j in range(4))
            if tau not in seen:
                miss.append((qi, tau))
    return rows, miss


def row_tuple(r, qi):
    return tuple(orbit.sym(r, i) for i in orbit.QUADS[qi])


def repair(miss, cap, tl, workers=4, seed=0):
    """Minimale Zahl Zeilen aus GF(4)^6, die alle Tupel in miss decken (CP-SAT)."""
    if not miss:
        return "OPTIMAL", [], 0
    need = {}
    for k, (qi, tau) in enumerate(miss):
        need[(qi, tau)] = k
    cand = []
    for r in range(4096):
        cov = [need[(qi, row_tuple(r, qi))] for qi in range(15) if (qi, row_tuple(r, qi)) in need]
        if cov:
            cand.append((r, cov))
    m = cp_model.CpModel()
    z = [m.NewBoolVar("") for _ in cand]
    by = [[] for _ in miss]
    for j, (r, cov) in enumerate(cand):
        for k in cov:
            by[k].append(z[j])
    for lst in by:
        m.AddBoolOr(lst)
    m.Add(sum(z) <= cap)
    m.Minimize(sum(z))
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = workers; s.parameters.random_seed = seed
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return s.StatusName(st), [cand[j][0] for j in range(len(cand)) if s.Value(z[j])], s.BestObjectiveBound()
    return s.StatusName(st), None, s.BestObjectiveBound()


def full_hybrid(M, tl, hint_sel=None, hint_rows=None, target=327, workers=4, seed=0):
    """Volles gewichtetes Set-Cover: y_c (Orbit, Kosten |U|), z_r (Zeile, Kosten 1)."""
    w = len(M.U)
    m = cp_model.CpModel()
    y = [m.NewBoolVar("") for _ in range(M.nv)]
    z = [m.NewBoolVar("") for _ in range(4096)]
    for qi, I in enumerate(orbit.QUADS):
        mk = orbit.mask(I)
        lst = {}
        for r in range(4096):
            lst.setdefault(r & mk, []).append(r)
        for key, rs in lst.items():
            orbs = sorted({M.coset[r] for r in rs})
            m.AddBoolOr([y[c] for c in orbs] + [z[r] for r in rs])
    m.Add(y[M.coset[0]] == 1)
    cost = w * sum(y) + sum(z)
    m.Add(cost <= target)
    m.Minimize(cost)
    if hint_sel is not None:
        hs = set(hint_sel); hr = set(hint_rows or [])
        for c in range(M.nv):
            m.AddHint(y[c], 1 if c in hs else 0)
        for r in range(4096):
            m.AddHint(z[r], 1 if r in hr else 0)
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = workers; s.parameters.random_seed = seed
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        ys = [c for c in range(M.nv) if s.Value(y[c])]; zs = [r for r in range(4096) if s.Value(z[r])]
        return s.StatusName(st), ys, zs, s.ObjectiveValue(), s.BestObjectiveBound(), s.WallTime()
    return s.StatusName(st), None, None, None, s.BestObjectiveBound(), s.WallTime()


TABU3 = "/tmp/claude-0/s/382751443115/scratchpad/quot_tabu3"


def tabu3_sel(inst, B, cap, iters, seed):
    out = subprocess.run([TABU3, inst, str(B), str(cap), str(iters), str(seed)], capture_output=True, text=True).stdout.split("\n")
    return int(out[0].split()[1]), [int(v) for v in out[1].split()[1:]]


def decomposed(M, inst, Bs, seeds, iters=300000, rep_tl=20, target=327, log=None, tag=""):
    """Schritt A: fuer jedes B und jeden Seed Tabu (Kappe floor(target/w)-B), dann exakte Reparatur.
    Gibt den besten Gesamtwert und die Auswahl zurueck."""
    w = len(M.U); best = None
    for B in Bs:
        cap = target // w - B
        for sd in seeds:
            c, sel = tabu3_sel(inst, B, cap, iters, sd)
            rows, miss = missing_tuples(M, sel)
            umax = max(sum(1 for (qi, _) in miss if qi == q) for q in range(15)) // w if miss else 0
            rec = dict(tag=tag, B=B, seed=sd, tabu_cost=c, miss=len(miss), umax=umax, orbit_rows=len(rows))
            if c == 0:
                st, rr, bd = repair(miss, 400, rep_tl)
                rec.update(rep_status=st, rep_rows=None if rr is None else len(rr), rep_bound=bd)
                if rr is not None:
                    allrows = sorted(set(rows) | set(rr))
                    rec["total"] = len(allrows)
                    rec["missing_check"] = orbit.check_rows(allrows)
                    if best is None or len(allrows) < best[0]:
                        best = (len(allrows), sel, rr)
            if log:
                print(json.dumps(rec), file=log, flush=True)
    return best


def aggregated(M, B, tl, target=327, seed=0, workers=2, forbid=()):
    """Aggregiertes Hybridmodell (notwendig fuer 'B ganze U-Orbits + Einzelzeilen <= target'):
    y_c in {0,1} (ganzer Orbit), x_c in 0..w-1 (Einzelzeilen aus Orbit c), sum y = B,
    sum x <= target - w*B, je Klasse K: sum_{c in K} (w*y_c + x_c) >= w.  Nullorbit fixiert (y_0 = 1).
    forbid: Liste frueherer y-Auswahlen, die ausgeschlossen werden (Vielfalt)."""
    w = len(M.U)
    m = cp_model.CpModel()
    y = [m.NewBoolVar("") for _ in range(M.nv)]
    x = [m.NewIntVar(0, w - 1, "") for _ in range(M.nv)]
    for con in M.cons:
        m.Add(sum(w * y[c] + x[c] for c in con) >= w)
    m.Add(sum(y) == B)
    m.Add(sum(x) <= target - w * B)
    m.Add(y[M.coset[0]] == 1)
    for f in forbid:
        m.AddBoolOr([y[c].Not() for c in f])
    s = cp_model.CpSolver(); s.parameters.max_time_in_seconds = tl
    s.parameters.num_search_workers = workers; s.parameters.random_seed = seed
    st = s.Solve(m)
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return s.StatusName(st), [c for c in range(M.nv) if s.Value(y[c])], {c: s.Value(x[c]) for c in range(M.nv) if s.Value(x[c])}
    return s.StatusName(st), None, None
