"""LP-Relaxation der exakten Überdeckung je Spezies: A x = 1, x >= 0 (x <= 1 folgt, da jede Spalte 20 Einsen hat).
Löser: HiGHS (highspy). Bei Unzulässigkeit wird der Farkas-Strahl (getDualRay) in work/ray_{i}.npy abgelegt.
Aufruf: python3 lp.py solver(simplex|ipm|pdlp) Index [Index ...]."""
import sys, time, json
import numpy as np, highspy

def solve(i, solver, tl=float("inf"), extra=None):
    d = np.load(f"work/A_{i}.npz")
    rows, cols, m, n = d["rows"], d["cols"], int(d["npat"]), len(d["C"])
    order = np.lexsort((rows, cols))
    rows, cols = rows[order], cols[order]
    start = np.searchsorted(cols, np.arange(n + 1))
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.setOptionValue("solver", solver); h.setOptionValue("time_limit", tl)
    for kk, v in (extra or {}).items(): h.setOptionValue(kk, v)
    h.addRows(m, np.ones(m), np.ones(m), 0, np.array([], np.int32), np.array([], np.int32), np.array([]))
    h.addCols(n, np.zeros(n), np.zeros(n), np.full(n, highspy.kHighsInf), len(rows), start[:-1].astype(np.int32), rows.astype(np.int32), np.ones(len(rows)))
    t0 = time.time(); h.run(); dt = time.time() - t0
    st = h.modelStatusToString(h.getModelStatus())
    res = {"i": i, "name": str(d["name"]), "m": m, "n": n, "solver": solver, "status": st, "sec": round(dt, 1),
           "iters": h.getInfo().simplex_iteration_count, "ipm_iters": h.getInfo().ipm_iteration_count}
    if st == "Infeasible":
        ok, ray = h.getDualRay()
        res["has_ray"] = bool(ok)
        if ok: np.save(f"work/ray_{i}.npy", np.array(ray))
    elif st == "Optimal":
        x = np.array(h.getSolution().col_value); np.save(f"work/x_{i}.npy", x)
        res["support"] = int((x > 1e-9).sum())
    return res

if __name__ == "__main__":
    solver = sys.argv[1]
    for i in map(int, sys.argv[2:]):
        print(json.dumps(solve(i, solver)), flush=True)
