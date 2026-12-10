"""SDP-RESTMENGE-2: exakt rationales duales Zertifikat (Claude Code, 10.12.2026).

Ungleichung wie in zertifikat.py (SDP_RESTMENGE.md §5): für jede Packung R (m = #R) ist x = G-Mittel
von (g, T) zulässig, 0 <= x <= 1, G x <= h und M(x) = C + sum_v x_v E_v ⪰ 0 für jede gerechnete
Matrix (M3, ggf. M4). Für lambda >= 0 und Y ⪰ 0:
    m <= 1 + lambda^T h + sum_M <Y_M, C_M> + sum_v max(r_v, 0),
    r_v = w_v - (G^T lambda)_v + sum_M <Y_M, E_{M,v}>,   w_v = |Bahn v| für g-Variablen, 0 für T.

Exakte Fassung (keine Gleitkommazahl in der Prüfung):
  * lambda_i = max(0, round(2^t lambda_i^num)) / 2^t  (nichtnegativ, rational, t = 40).
  * L = V sqrt(max(ev, 0)) aus der numerischen Dualmatrix, L_int = round(2^s L) (int64, |L_int| < 2^52),
    Y = L_int L_int^T / 4^s: exakt PSD (Gram-Matrix).
  * Zeilen von G exakt: Schranken- und Ordnungszeilen haben Einträge ±1; die Fourier-Zeilen
    (projektive Hyperebenen) werden als Fractions neu berechnet: -#(Bahn ∩ H) + #(Bahn ∖ H)/(q-1).
  * L_int L_int^T exakt über Ziffern zur Basis 2^w (balanciert, |Ziffer| <= 2^(w-1)):
    D_i D_j^T in float64 ist exakt, weil jedes Produkt und jede Teilsumme eine ganze Zahl vom Betrag
    <= r 2^(2w-2) <= 2^53 ist (r = Spaltenzahl von L; w so gewählt, vorab geprüft). Summen je Label
    in int64 getrennt nach oberen/unteren 32 Bit (kein Überlauf, solange Termzahl < 2^31),
    Zusammensetzen mit Python-Integern; Schlussrechnung mit fractions.Fraction.
  * Stichprobe: 300 zufällige Einträge und die ganze Zeile 0 von L_int L_int^T mit Python-Integern
    nachgerechnet (Kontrolle der float64-Exaktheit).
Die Labels (E_v, C) kommen aus model.py (0/1-Matrizen mit ganzzahligen Koeffizienten, geprüft).
"""
import hashlib
import math
from fractions import Fraction

import numpy as np

T_LAM = 40


def exact_rows(mod):
    """Lineare Zeilen wie Model.linear(lp_fourier=True), Koeffizienten als Fraction."""
    rows, h = mod.linear(lp_fourier=True, extra=False)
    us, masks = mod.geo.hyperplanes()
    nF = len(masks)
    q = mod.geo.q
    out = []
    for (idx, val) in rows[: len(rows) - nF]:
        assert np.all(np.abs(val) == 1.0)
        out.append((tuple(int(i) for i in idx), tuple(int(v) for v in val)))
    Ap = mod.Ap
    for (idx, val), msk in zip(rows[len(rows) - nF:], masks):
        inH = msk[Ap]
        cin = np.bincount(mod.gid[Ap][inH], minlength=mod.ng)
        cout = np.bincount(mod.gid[Ap][~inH], minlength=mod.ng)
        # Zeilenwerte (Zeile: rowval . g <= 1): -#(Bahn ∩ H) + #(Bahn ∖ H)/(q-1)
        rowval = [Fraction(-int(cin[c])) + Fraction(int(cout[c]), q - 1) for c in range(mod.ng)]
        nz = [c for c in range(mod.ng) if rowval[c] != 0]
        fl = np.zeros(mod.ng)
        fl[np.asarray(idx, dtype=np.int64)] = val
        # gleiche Zeile wie im Löser (Gleitkomma), exakt neu berechnet
        assert max(abs(float(rowval[c]) - fl[c]) for c in range(mod.ng)) < 1e-9, "Fourier-Zeile weicht ab"
        out.append((tuple(nz), tuple(rowval[c] for c in nz)))
    hh = [Fraction(int(v)) for v in h]
    assert np.array_equal(np.array([float(v) for v in hh]), h)
    return out, hh


def round_lambda(lam):
    lam = np.asarray(lam, float)
    num = np.rint(np.clip(lam, 0.0, None) * 2.0 ** T_LAM).astype(np.int64)
    return num  # lambda_i = num_i / 2^T_LAM


def round_L(Yf):
    Yf = (Yf + Yf.T) / 2
    ev, V = np.linalg.eigh(Yf)
    keep = ev > 0
    L = V[:, keep] * np.sqrt(ev[keep])[None, :]
    Lmax = float(np.abs(L).max())
    s = 52 - int(math.ceil(math.log2(Lmax))) - 1
    Lint = np.rint(L * 2.0 ** s).astype(np.int64)
    assert np.abs(Lint).max() < 2 ** 52
    return Lint, s, dict(min_eig_dual=float(ev[0]), max_eig_dual=float(ev[-1]), rank=int(keep.sum()))


def _digits(Lint, w):
    D = []
    R = Lint.copy()
    half = 1 << (w - 1)
    while np.any(R != 0):
        d = ((R + half) & ((1 << w) - 1)) - half
        D.append(d)
        R = (R - d) >> w
    rec = np.zeros_like(Lint)
    for k in range(len(D) - 1, -1, -1):
        rec = (rec << w) + D[k]
    assert np.array_equal(rec, Lint)
    assert all(np.abs(d).max() <= half for d in D)
    return D


def _terms(mat, nv):
    """Einträge der Label-Form als (flacher Index, Label, ganzzahliger Koeffizient); Label nv = Konstante."""
    N = mat["const"].shape[0]
    flat, lab, cof = [], [], []
    const = mat["const"]
    nz = np.nonzero(const.ravel() != 0)[0]
    cv = const.ravel()[nz]
    assert np.array_equal(cv, np.rint(cv))
    flat.append(nz); lab.append(np.full(len(nz), nv)); cof.append(np.rint(cv).astype(np.int64))
    for Lb, cf in mat["L"]:
        cfm = np.broadcast_to(cf, Lb.shape).ravel()
        m = np.nonzero(Lb.ravel() >= 0)[0]
        c = cfm[m]
        assert np.array_equal(c, np.rint(c))
        flat.append(m); lab.append(Lb.ravel()[m]); cof.append(np.rint(c).astype(np.int64))
    return N, np.concatenate(flat), np.concatenate(lab), np.concatenate(cof)


def exact_label_sums(Lint, mat, nv, rng_seed=11):
    """S[v] = sum_{(a,b): Label v} coef * (L_int L_int^T)_ab als Python-int; v = nv: Konstante."""
    N, flat, lab, cof = _terms(mat, nv)
    r = Lint.shape[1]
    w = (55 - int(math.ceil(math.log2(max(r, 2))))) // 2
    assert r * (1 << (2 * w - 2)) <= 1 << 53, "Exaktheit der float64-Produkte"
    assert np.abs(cof).max() <= 2 and len(flat) < 2 ** 31
    D = _digits(Lint, w)
    Df = [d.astype(np.float64) for d in D]
    rng = np.random.default_rng(rng_seed)
    samp = [tuple(int(x) for x in ab) for ab in rng.integers(0, N, size=(300, 2))] + [(0, b) for b in range(N)]
    sa = np.array([a for a, _ in samp]); sb = np.array([b for _, b in samp])
    Ysamp = [0] * len(samp)
    S = [0] * (nv + 1)
    for i in range(len(D)):
        for j in range(i, len(D)):
            P = Df[i] @ Df[j].T
            assert np.abs(P).max() <= 2.0 ** 53
            Pi = P.astype(np.int64)
            assert np.array_equal(Pi.astype(np.float64), P)
            if i != j:
                Pi = Pi + Pi.T
            sh = w * (i + j)
            for k, val in enumerate(Pi[sa, sb]):
                Ysamp[k] += int(val) << sh
            vals = Pi.ravel()[flat] * cof  # |.| <= 2^55
            hi = vals >> 32
            lo = vals & ((1 << 32) - 1)
            shi = np.zeros(nv + 1, dtype=np.int64)
            slo = np.zeros(nv + 1, dtype=np.int64)
            np.add.at(shi, lab, hi)
            np.add.at(slo, lab, lo)
            for v in np.nonzero((shi != 0) | (slo != 0))[0]:
                S[v] += ((int(shi[v]) << 32) + int(slo[v])) << sh
    # Stichprobe: Einträge von L_int L_int^T mit Python-Integern nachgerechnet
    Lpy = [[int(x) for x in row] for row in Lint]
    for (a, b), val in zip(samp, Ysamp):
        assert val == sum(x * y for x, y in zip(Lpy[a], Lpy[b])), "Stichprobe exakt"
    # Plausibilität gegen Gleitkomma (nur Kontrolle, nicht Teil des Beweises)
    Yfl = (Lint.astype(np.float64) / 2.0 ** 26) @ (Lint.astype(np.float64) / 2.0 ** 26).T
    approx = np.bincount(lab, weights=Yfl.ravel()[flat] * cof, minlength=nv + 1)
    dev = max(abs(float(S[v]) / 2.0 ** 52 - approx[v]) for v in range(nv + 1))
    return S, dict(w=w, limbs=len(D), rank=r, stichprobe=len(samp), abw_float=dev)


def certify_exact(mod, mats, lam, Yfulls, keep=None):
    """Runden (lambda, L) und exakt prüfen."""
    lam_num = round_lambda(lam)
    Lints, ss, infos = [], [], []
    for Yf in Yfulls:
        Lint, s, inf = round_L(Yf)
        Lints.append(Lint); ss.append(s); infos.append(inf)
        if keep is not None:
            keep.append(dict(Lint=Lint, s=s))
    return certify_data(mod, mats, lam_num, Lints, ss, infos)


def certify_data(mod, mats, lam_num, Lints, ss, infos=None):
    """Exakte Prüfung aus den gerundeten Daten: lambda_i = lam_num_i / 2^40, Y_M = L_int L_int^T / 4^s."""
    nv = mod.nv
    rows, h = exact_rows(mod)
    lam_num = np.asarray(lam_num, dtype=np.int64)
    assert len(lam_num) == len(rows) and (lam_num >= 0).all()
    den_l = 1 << T_LAM
    # G^T lambda und lambda^T h exakt
    GTl = [Fraction(0)] * nv
    lh = Fraction(0)
    for (idx, val), ln, hh in zip(rows, lam_num, h):
        if ln == 0:
            continue
        lf = Fraction(int(ln), den_l)
        lh += lf * hh
        for i, v in zip(idx, val):
            GTl[i] += lf * v
    YE = [Fraction(0)] * nv
    YC = Fraction(0)
    info = []
    hsh = hashlib.sha256()
    hsh.update(lam_num.tobytes())
    for k, (mat, Lint, s) in enumerate(zip(mats, Lints, ss)):
        assert Lint.shape[0] == mat["const"].shape[0]
        inf = dict(infos[k]) if infos else {}
        hsh.update(np.int64(s).tobytes()); hsh.update(np.ascontiguousarray(Lint).tobytes())
        S, inf2 = exact_label_sums(Lint, mat, nv)
        inf2["abw_float"] = inf2["abw_float"] / 2.0 ** (2 * s - 52)  # in Einheiten von Y
        inf.update(inf2); inf["s"] = int(s); inf["N"] = int(Lint.shape[0])
        den = 1 << (2 * int(s))
        YC += Fraction(S[nv], den)
        for v in range(nv):
            if S[v]:
                YE[v] += Fraction(S[v], den)
        info.append(inf)
    w = [Fraction(int(g)) for g in mod.gsize] + [Fraction(0)] * mod.nT
    r = [w[v] - GTl[v] + YE[v] for v in range(nv)]
    pos = sum((rv for rv in r if rv > 0), Fraction(0))
    bound = 1 + lh + YC + pos
    fl = bound.numerator // bound.denominator
    return dict(bound_float=float(bound), floor=int(fl), bound_num=str(bound.numerator),
                bound_den=str(bound.denominator), lam_h=float(lh), YC=float(YC), sum_pos_r=float(pos),
                n_pos_r=sum(1 for rv in r if rv > 0), max_abs_r=float(max(abs(rv) for rv in r)),
                t_lambda=T_LAM, lam_nonzero=int((lam_num != 0).sum()), blocks=info,
                sha256_daten=hsh.hexdigest())


def main():
    """Standalone: python3 zertifikat_exakt.py <lauf.npz> [--speichern <zert.npz>]."""
    import argparse
    import json
    import os
    import sys
    import time
    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    from geom import Geo
    from model import Model
    ap = argparse.ArgumentParser()
    ap.add_argument("npz")
    ap.add_argument("--speichern", default=None, help="gerundete Daten (lambda_num, L_int, s) ablegen")
    a = ap.parse_args()
    t0 = time.time()
    d = np.load(a.npz)
    q, lage = int(d["q"]), str(d["lage"])
    geo = Geo(q, lage)
    _, G = geo.stabilizer()
    P = geo.perms(G)
    if "frobenius" in d.files and bool(d["frobenius"]):
        F = geo.frobenius_perms()
        P = np.unique(np.concatenate([P[:, f] for f in F]), axis=0)
    mod = Model(geo, P)
    mats, Yf = [mod.m3()], [d["Yfull_M3"]]
    if "Yfull_M4" in d.files:
        mats.append(mod.m4()); Yf.append(d["Yfull_M4"])
    keep = []
    cert = certify_exact(mod, mats, d["lam"], Yf, keep=keep)
    cert.update(q=q, lage=lage, matrizen=["M3"] + (["M4"] if len(mats) > 1 else []),
                zeit=round(time.time() - t0, 1), quelle=os.path.basename(a.npz))
    print(json.dumps(cert))
    if a.speichern:
        np.savez_compressed(a.speichern, lam_num=round_lambda(d["lam"]), t_lambda=T_LAM,
                            **{f"Lint_{i}": k["Lint"] for i, k in enumerate(keep)},
                            **{f"s_{i}": k["s"] for i, k in enumerate(keep)})


if __name__ == "__main__":
    main()
