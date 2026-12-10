"""SDP-RESTMENGE: Kegelproblem aufbauen und mit Clarabel bzw. SCS lösen (native APIs).

PSD-Blöcke werden als (s, cvec, W) übergeben: cvec / W in Reihenfolge des oberen Dreiecks
spaltenweise ((0,0),(0,1),(1,1),(0,2),...), ohne Skalierung; Block(x) = C + sum_v x_v E_v.
"""
import time

import numpy as np
import scipy.sparse as sp


def triu_index(s):
    jj, ii = [], []
    for j in range(s):
        ii.extend(range(j + 1)); jj.extend([j] * (j + 1))
    return np.array(ii), np.array(jj)


def block_from_labels(mat, nv):
    """Unreduzierter Block aus Label-Form (const, [(L, coef)])."""
    C = mat["const"]
    s = C.shape[0]
    ii, jj = triu_index(s)
    cvec = C[ii, jj]
    rows, cols, vals = [], [], []
    for L, coef in mat["L"]:
        lab = L[ii, jj]
        cf = np.broadcast_to(coef, L.shape)[ii, jj]
        m = lab >= 0
        rows.append(np.nonzero(m)[0]); cols.append(lab[m]); vals.append(cf[m])
    W = sp.coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                      shape=(len(ii), nv)).tocsr()
    return (s, cvec, W)


def block_from_dense(C, Wt):
    """Reduzierter Block: C (s x s), Wt (Dreiecksindex x nv), Reihenfolge wie triu_index."""
    s = C.shape[0]
    ii, jj = triu_index(s)
    cvec = C[ii, jj]
    W = sp.csr_matrix(Wt)
    return (s, cvec, W)


def eval_block(blk, x):
    s, cvec, W = blk
    vals = cvec + W @ x
    ii, jj = triu_index(s)
    M = np.zeros((s, s))
    M[ii, jj] = vals
    M[jj, ii] = vals
    return M


def _scale(s, order):
    ii, jj = triu_index(s)
    sc = np.where(ii == jj, 1.0, np.sqrt(2.0))
    if order == "scs":  # unteres Dreieck spaltenweise = oberes zeilenweise
        perm = np.lexsort((jj, ii))  # sortiere nach i, dann j  (Zeile i oben, Spalten j>=i)
        return sc, perm
    return sc, np.arange(len(ii))


def solve(blocks, lin_rows, h, c, solver="clarabel", eps=1e-9, max_iters=200000, verbose=False,
          time_limit=1800, indirect=None):
    nv = len(c)
    # lineare Ungleichungen G x <= h  -> G x + s = h, s >= 0
    r, cc, vv = [], [], []
    for k, (idx, val) in enumerate(lin_rows):
        r.append(np.full(len(idx), k)); cc.append(idx); vv.append(val)
    Glin = sp.coo_matrix((np.concatenate(vv), (np.concatenate(r), np.concatenate(cc))),
                         shape=(len(lin_rows), nv)).tocsc()
    Ablocks, bblocks, sizes = [Glin], [h], []
    for blk in blocks:
        s, cvec, W = blk
        sc, perm = _scale(s, solver)
        Ablocks.append(-(sp.diags(sc) @ W)[perm])
        bblocks.append((sc * cvec)[perm])
        sizes.append(s)
    A = sp.vstack(Ablocks, format="csc")
    del Ablocks
    blocks.clear()  # Speicher: Blöcke werden ab hier aus A x ausgewertet
    b = np.concatenate(bblocks)
    t0 = time.time()
    if solver == "clarabel":
        import clarabel
        cones = [clarabel.NonnegativeConeT(len(h))] + [clarabel.PSDTriangleConeT(s) for s in sizes]
        st = clarabel.DefaultSettings()
        st.verbose = verbose
        st.tol_gap_abs = eps; st.tol_gap_rel = eps; st.tol_feas = eps
        st.max_iter = 500
        st.time_limit = time_limit
        P = sp.csc_matrix((nv, nv))
        sol = clarabel.DefaultSolver(P, c, A, b, cones, st).solve()
        x = np.array(sol.x); status = str(sol.status)
        dual_obj = -float(sol.obj_val_dual)
        zdual = np.array(sol.z)
    else:
        import scs
        data = dict(P=None, A=A, b=b, c=c)
        cone = dict(l=len(h), s=sizes)
        sv = scs.SCS(data, cone, eps_abs=eps, eps_rel=eps, max_iters=max_iters, verbose=verbose,
                     time_limit_secs=time_limit, acceleration_lookback=10,
                     **({} if indirect is None else dict(linear_solver=indirect)))
        sol = sv.solve()
        x = sol["x"]; status = sol["info"]["status"]
        zdual = np.array(sol["y"])
        dual_obj = -sol["info"]["dobj"]
    dt = time.time() - t0
    # Residuen
    lin_viol = float(np.max(Glin @ x - h)) if len(h) else 0.0
    mineig = []
    svals = b - A @ x
    off = len(h)
    for s_ in sizes:
        k = s_ * (s_ + 1) // 2
        sc, perm = _scale(s_, solver)
        v = np.empty(k)
        v[perm] = svals[off: off + k]
        off += k
        ii, jj = triu_index(s_)
        M = np.zeros((s_, s_))
        M[ii, jj] = v / sc
        M[jj, ii] = v / sc
        ev = np.linalg.eigvalsh(M)
        mineig.append(float(ev[0] / max(1.0, abs(ev[-1]))))
    # Dualvektor in Clarabel-Reihenfolge (oberes Dreieck spaltenweise) zurückgeben
    zl = [zdual[: len(h)]]
    off = len(h)
    for s_ in sizes:
        k = s_ * (s_ + 1) // 2
        _, perm = _scale(s_, solver)
        zb = np.empty(k)
        zb[perm] = zdual[off: off + k]
        zl.append(zb)
        off += k
    return dict(dual=zl, x=x, value=1.0 - float(c @ x), status=status, time=dt, lin_viol=lin_viol,
                min_rel_eig=min(mineig) if mineig else None, dual_value=None if dual_obj is None else 1.0 + dual_obj,
                sizes=sizes)
