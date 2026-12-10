"""SDP-RESTMENGE: gerundetes duales Zertifikat mit Fehlerschranke (Stufe LP + M3, auch mit M4).

Für jede Packung R (m = #R) ist x = G-Mittel von (g, T) zulässig mit 0 <= x <= 1 komponentenweise.
Für lambda >= 0 und Y ⪰ 0 (volle Matrix über der Indexmenge von M3 bzw. M4) gilt
   m - 1 = w^T x <= lambda^T h + <Y, C> + sum_v x_v r_v,   r_v = w_v - (G^T lambda)_v + <Y, E_v>,
also  m <= 1 + lambda^T h + <Y, C> + sum_v max(r_v, 0).
Y = L L^T mit L aus der Eigenzerlegung der rückgerechneten Dualmatrix (negative Eigenwerte auf 0):
PSD nach Konstruktion. Gleitkommafehler: |fl(L L^T) - L L^T| <= gamma_n |L||L|^T (Higham, Satz 3.5),
gamma_n = n u/(1 - n u), u = 2^-53; Summen mit gamma der Termanzahl. Alle Schranken nach oben.
Die numerische Blockbasis geht nur in die Wahl von Y ein, nicht in die Prüfung: geprüft wird gegen
die exakten 0/1-Label-Matrizen E_v auf der vollen Indexmenge.
"""
import numpy as np

U = 2.0 ** -53


def gamma(n):
    return n * U / (1 - n * U)


def dual_full(N, blocks_info, Ys):
    """Y_full = sum_i norm_i sum_k Phi_i[:,:,k] Y_i Phi_i[:,:,k]^T."""
    Y = np.zeros((N, N))
    for (Phi, norm), Yi in zip(blocks_info, Ys):
        for k in range(Phi.shape[2]):
            B = Phi[:, :, k]
            Y += norm * (B @ Yi @ B.T)
    return (Y + Y.T) / 2


def svec_to_mat(z, s):
    ii, jj = [], []
    for j in range(s):
        ii.extend(range(j + 1)); jj.extend([j] * (j + 1))
    ii, jj = np.array(ii), np.array(jj)
    M = np.zeros((s, s))
    vals = np.where(ii == jj, z, z / np.sqrt(2.0))
    M[ii, jj] = vals
    M[jj, ii] = vals
    return M


def certify(mod, rows, h, mats, lam, Yfulls):
    """mats: Liste (label-Form) der vollen Matrizen; Yfulls: zugehörige Dualmatrizen (numerisch)."""
    nv = mod.nv
    w = np.zeros(nv)
    w[: mod.ng] = mod.gsize
    lam = np.maximum(np.asarray(lam, float), 0.0)
    # G^T lambda und lambda^T h mit Fehlerschranke
    GTl = np.zeros(nv)
    GTl_abs = np.zeros(nv)
    cnt = np.zeros(nv)
    for (idx, val), l in zip(rows, lam):
        GTl[idx] += val * l
        GTl_abs[idx] += np.abs(val * l)
        cnt[idx] += 1
    err_G = gamma(int(cnt.max()) + 2) * GTl_abs + 2 * U * GTl_abs  # inkl. Darstellungsfehler von val
    lh = float(lam @ h)
    err_lh = gamma(len(h) + 1) * float(np.abs(lam) @ np.abs(h))
    YE = np.zeros(nv)
    err_YE = np.zeros(nv)
    YC = 0.0
    err_YC = 0.0
    info = []
    for mat, Yf in zip(mats, Yfulls):
        N = Yf.shape[0]
        ev, V = np.linalg.eigh(Yf)
        info.append(dict(N=N, min_eig_dual=float(ev[0]), max_eig_dual=float(ev[-1])))
        ev = np.clip(ev, 0.0, None)
        L = V * np.sqrt(ev)[None, :]
        Y = L @ L.T          # fl(L L^T)
        La = np.abs(L)
        Eabs = gamma(N + 2) * (La @ La.T) * (1 + 4 * U * N)  # Schranke für |fl(LL^T) - LL^T|, selbst gerundet
        const = mat["const"]
        nz = const != 0
        YC += float((Y[nz] * const[nz]).sum())
        err_YC += float((Eabs[nz] * np.abs(const[nz])).sum()) + gamma(int(nz.sum()) + 1) * float(np.abs(Y[nz] * const[nz]).sum())
        for Lb, cf in mat["L"]:
            cfm = np.broadcast_to(cf, Lb.shape)
            m = Lb >= 0
            lab = Lb[m]
            terms = Y[m] * cfm[m]
            YE += np.bincount(lab, weights=terms, minlength=nv)
            tabs = np.bincount(lab, weights=np.abs(terms), minlength=nv)
            n_v = np.bincount(lab, minlength=nv)
            err_YE += np.bincount(lab, weights=Eabs[m] * np.abs(cfm[m]), minlength=nv) + gamma(int(n_v.max()) + 2) * tabs
    r = w - GTl + YE
    r_up = r + err_G + err_YE + gamma(4) * (np.abs(w) + np.abs(GTl) + np.abs(YE))
    pos = np.maximum(r_up, 0.0)
    bound = 1.0 + lh + YC + pos.sum()
    err_total = err_lh + err_YC + gamma(nv + 4) * (abs(lh) + abs(YC) + pos.sum() + 1)
    bound_up = bound + err_total
    return dict(bound=float(bound_up), floor=int(np.floor(bound_up)), lam_h=lh, YC=YC, sum_pos_r=float(pos.sum()),
                max_abs_r=float(np.abs(r).max()), err_total=float(err_total + err_YE.max()), blocks=info)
