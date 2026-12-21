"""Bahnen-LP je Spezies (orbit.py): sum_O a_PO z_O = 1 je Musterbahn P, z >= 0, mit HiGHS.
Unzulässig: Farkas-Strahl u (je Musterbahn) -> auf Muster gehoben Y_p = u_P/|P| (dann gilt (A^T Y)_c
= (1/|O|) sum_P u_P a_PO für c in O). Zulässig: Lösung z -> x_c = z_O(c), dann A x = 1 (in check.py exakt/numerisch).
Ausgabe: work/oray_{i}.npy (Y, Gleitkomma) bzw. work/ox_{i}.npy; stdout eine JSON-Zeile je Spezies.
Aufruf: python3 olp.py solver Index [Index ...]."""
import sys, time, json
import numpy as np, highspy

def orbit_matrix(i):
    d = np.load(f"work/A_{i}.npz"); o = np.load(f"work/orb_{i}.npz")
    rows, cols = d["rows"], d["cols"]; corb, porb = o["corb"], o["porb"]
    nP, nO = int(porb.max() + 1), int(corb.max() + 1)
    rep = np.full(nP, -1); 
    for p in range(len(porb)):
        if rep[porb[p]] < 0: rep[porb[p]] = p
    isrep = np.zeros(len(porb), bool); isrep[rep] = True
    mask = isrep[rows]

    key = porb[rows[mask]].astype(np.int64) * nO + corb[cols[mask]]
    k, cnt = np.unique(key, return_counts=True)
    return nP, nO, (k // nO).astype(np.int32), (k % nO).astype(np.int32), cnt.astype(float), porb, corb, str(o["grp"])

def solve(i, solver, tl=float("inf")):
    nP, nO, pr, oc, val, porb, corb, grp = orbit_matrix(i)
    order = np.lexsort((pr, oc)); pr, oc, val = pr[order], oc[order], val[order]
    start = np.searchsorted(oc, np.arange(nO + 1)).astype(np.int32)
    h = highspy.Highs(); h.setOptionValue("output_flag", False)
    h.setOptionValue("solver", solver); h.setOptionValue("time_limit", tl)
    h.addRows(nP, np.ones(nP), np.ones(nP), 0, np.array([], np.int32), np.array([], np.int32), np.array([]))
    h.addCols(nO, np.zeros(nO), np.zeros(nO), np.full(nO, highspy.kHighsInf), len(pr), start[:-1], pr, val)
    t0 = time.time(); h.run(); dt = time.time() - t0
    st = h.modelStatusToString(h.getModelStatus())
    res = {"i": i, "grp": grp, "rows": nP, "cols": nO, "nnz": len(pr), "solver": solver, "status": st, "sec": round(dt, 2),
           "iters": h.getInfo().simplex_iteration_count + h.getInfo().ipm_iteration_count}
    if st == "Infeasible":
        ok, u = h.getDualRay(); res["has_ray"] = bool(ok)
        if ok:
            u = np.array(u); size = np.bincount(porb, minlength=nP)
            np.save(f"work/oray_{i}.npy", u[porb] / size[porb])
    elif st == "Optimal":
        z = np.array(h.getSolution().col_value); np.save(f"work/ox_{i}.npy", z[corb])
    return res

if __name__ == "__main__":
    for i in map(int, sys.argv[2:]):
        print(json.dumps(solve(i, sys.argv[1])), flush=True)
