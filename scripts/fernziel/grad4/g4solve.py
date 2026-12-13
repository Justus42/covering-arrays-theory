"""Loesen des Grad-4-Programms: max t mit (PSD-Bloecke - t I) psd, Gleichungen, LP-Zeilen >= 0.

t* < 0 heisst: Programm unzulaessig, also kein W (bzw. keine Pseudoloesung) mit diesem delta.
Loeser: SCS (direkte Schnittstelle, Standardform A x + s = b, s in K).
"""
import time

import numpy as np
import scipy.sparse as sp


def real_embed(M, dim):
    """Hermitesche Bloecke (dim^2 x U, komplex) -> reelle Einbettung (2dim)^2 x U."""
    M = M.tocoo()
    i, j = M.row // dim, M.row % dim
    D = 2 * dim
    re, im = M.data.real, M.data.imag
    rows = np.concatenate([i * D + j, (i + dim) * D + (j + dim), (i + dim) * D + j, i * D + (j + dim)])
    vals = np.concatenate([re, re, im, -im])
    cols = np.tile(M.col, 4)
    keep = vals != 0
    return sp.coo_matrix((vals[keep], (rows[keep], cols[keep])), shape=(D * D, M.shape[1])).tocsr(), D


def svec_op(dim):
    """Sparse (nsvec x dim^2): svec (unteres Dreieck spaltenweise, Nebendiag. * sqrt2) von (M + M^T)/2."""
    rows, cols, vals = [], [], []
    r = 0
    s2 = np.sqrt(2.0)
    for j in range(dim):
        for i in range(j, dim):
            if i == j:
                rows.append(r); cols.append(i * dim + j); vals.append(1.0)
            else:
                rows += [r, r]; cols += [i * dim + j, j * dim + i]; vals += [s2 / 2, s2 / 2]
            r += 1
    return sp.coo_matrix((vals, (rows, cols)), shape=(r, dim * dim)).tocsr()


def svec_to_mat(v, dim):
    M = np.zeros((dim, dim))
    r = 0
    for j in range(dim):
        M[j:, j] = v[r:r + dim - j]
        r += dim - j
    M = M + M.T - np.diag(np.diag(M))
    off = ~np.eye(dim, dtype=bool)
    M[off] /= np.sqrt(2.0)
    return M


def assemble(model):
    """Liefert Bloecke in reeller Form: Liste (art, name, dim, M_real) mit M (dim^2 oder dim) x U."""
    out = []
    for art, name, dim, M, extra in model.items:
        if art == "psd":
            if np.iscomplexobj(M.data) and np.abs(M.data.imag).max(initial=0) > 1e-12:
                M, dim = real_embed(M, dim)
            else:
                M = sp.csr_matrix(M.real) if np.iscomplexobj(M.data) else M
            out.append((art, name, dim, M))
        else:
            M = sp.csr_matrix(M.real) if np.iscomplexobj(M.data) else M
            out.append((art, name, dim, M))
    return out


def solve(model, eps=1e-7, max_iters=200000, log=print, tcap=1.0, verbose=False):
    import scs
    t0 = time.time()
    blocks = assemble(model)
    U = model.U
    eqs = [b for b in blocks if b[0] == "eq"]
    lps = [b for b in blocks if b[0] == "lp"]
    psds = [b for b in blocks if b[0] == "psd"]
    # x = (y_1 .. y_{U-1}, t); y_0 = 1 in b
    def split(M):
        M = M.tocsc()
        return M[:, 1:], np.asarray(M[:, 0].todense()).ravel()
    A_parts, b_parts = [], []
    # Gleichungen:  E y = 0  ->  E' x + s = -E0, s in {0}
    for _, _, _, M in eqs:
        Mx, m0 = split(M)
        A_parts.append(sp.hstack([Mx, sp.csc_matrix((Mx.shape[0], 1))]))
        b_parts.append(-m0)
    nz = sum(p.shape[0] for p in A_parts)
    # LP:  a.y >= 0 -> -a' x + s = a0, s >= 0 ; dazu t <= tcap
    nl = 0
    for _, _, _, M in lps:
        Mx, m0 = split(M)
        A_parts.append(sp.hstack([-Mx, sp.csc_matrix((Mx.shape[0], 1))]))
        b_parts.append(m0)
        nl += Mx.shape[0]
    row = sp.csc_matrix(([1.0], ([0], [U - 1])), shape=(1, U))
    A_parts.append(row); b_parts.append(np.array([tcap])); nl += 1
    # PSD:  svec(B(y) - t I) = s  -> -svec(Bx) x + svec(I) t + s = svec(B0)
    sdims = []
    for _, name, dim, M in psds:
        S = svec_op(dim)
        Mx, m0 = split(M)
        Sx = S @ Mx
        Iv = S @ np.eye(dim).ravel()
        A_parts.append(sp.hstack([-Sx, sp.csc_matrix(Iv.reshape(-1, 1))]))
        b_parts.append(S @ m0)
        sdims.append(dim)
    A = sp.vstack(A_parts).tocsc()
    b = np.concatenate(b_parts)
    c = np.zeros(U); c[-1] = -1.0
    log(f"  SCS: {A.shape[0]} Zeilen, {A.shape[1]} Variablen, nnz {A.nnz}, PSD {sdims}")
    data = dict(A=A, b=b, c=c)
    cone = dict(z=nz, l=nl, s=sdims)
    solver = scs.SCS(data, cone, eps_abs=eps, eps_rel=eps, max_iters=max_iters, verbose=verbose,
                     acceleration_lookback=10)
    sol = solver.solve()
    t = -sol["info"]["pobj"]
    log(f"  status {sol['info']['status']}, t* = {t:.6g} (dual {-sol['info']['dobj']:.6g}), "
        f"{sol['info']['iter']} Iter., {time.time() - t0:.1f} s")
    res = dict(t=t, tdual=-sol["info"]["dobj"], status=sol["info"]["status"], x=sol["x"], y=sol["y"],
               cone=cone, blocks=blocks)
    return res
