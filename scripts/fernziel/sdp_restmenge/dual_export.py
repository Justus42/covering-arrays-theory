"""SDP-RESTMENGE-2, Teil 3: optimale Dualvariablen lesbar als CSV (Claude Code, 10.12.2026).

Aufruf: python3 dual_export.py <lauf.npz> <ausgabe.csv>
Der Lauf (sdp_restmenge.py --stufe sdp --nur-m3 --npz ...) liefert lambda (lineare Zeilen G x <= h) und
die volle Dualmatrix Y zu M3 über A (Index 0 = Nullvektor). Ziel max sum_c |c| g_c = m - 1; am Optimum
SDP - 1 ≈ lambda^T h + Y[0,0] (Konstante von M3 nur im Eintrag (0,0)).

Eine Datei je Fall, Spalte `art`:
  art = lambda : eine Zeile je linearer Bedingung (id = Zeilennummer im Modell), `bedeutung`, Vertreter,
                 Bahngröße der Variablen, `wert` = lambda.
  art = Y      : eine Zeile je G-Bahn von Paaren (a, b) in A x A (simultane Wirkung von G; Bahn und
                 transponierte Bahn zusammengefasst, Y symmetrisch), Vertreter (a, b), `bahngroesse` =
                 Zahl der geordneten Paare (beide Bahnen), `wert` = Y_ab (Mittel über die Bahn),
                 `var` = Eintrag von M3 auf der Bahn (1, g_c oder T_c; '-' = 0), Invarianten des Vertreters.
Invarianten (für Vektoren über F_q, Koordinaten wie im Modell):
  hyp_a, hyp_b, hyp_amb : Zahl der Spalten-Hyperebenen (Hyperebenen mit >= 3 Spalten von Lambda) durch
                          a, b bzw. a - b;
  gem_sek               : 1, wenn eine Sekantenebene U_ij beide, a und b, enthält (für a, b in A' stets 0);
  rang_ab               : Rang von <a, b>;
  sp_in_ab              : Zahl der Spalten (projektiv) in <a, b>;
  rang_mit_spalte       : Häufigkeiten von rang <a, b, lambda_i> über die Spalten i (z. B. 3:7;2:1);
  rang_mit_spaltenpaar  : Häufigkeiten von rang <a, b, lambda_i, lambda_j> über die Paare i < j.
"""
import csv
import itertools
import os
import sys
from collections import Counter

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from geom import Geo  # noqa: E402
from model import Model  # noqa: E402
import blockdiag as BD  # noqa: E402


def rank_fq(geo, vecs):
    M = [list(int(x) for x in v) for v in vecs]
    r = 0
    for col in range(4):
        piv = next((i for i in range(r, len(M)) if M[i][col]), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = geo.INV[M[r][col]]
        M[r] = [int(geo.MUL[iv, e]) for e in M[r]]
        for i in range(len(M)):
            if i != r and M[i][col]:
                f = M[i][col]
                M[i] = [int(geo.ADD[e, geo.NEG[geo.MUL[f, p]]]) for e, p in zip(M[i], M[r])]
        r += 1
    return r


def main(src, dst):
    d = np.load(src)
    q, lage = int(d["q"]), str(d["lage"])
    geo = Geo(q, lage)
    _, G = geo.stabilizer()
    P = geo.perms(G)
    mod = Model(geo, P)
    A = geo.A
    N = len(A)
    lam = np.asarray(d["lam"])
    Y = np.asarray(d["Yfull_M3"])
    rows, h = mod.linear(lp_fourier=True, extra=False)
    assert len(rows) == len(lam)
    us, masks = geo.hyperplanes()
    Inc = np.array(masks).T  # n x #Hyperebenen
    lamv = [tuple(int(c) for c in v) for v in geo.lam]
    lam_idx = np.array([geo.enc(v) for v in lamv])
    colhyp = np.nonzero(Inc[lam_idx].sum(0) >= 3)[0]
    nhyp = Inc[:, colhyp].sum(1)
    planes = []
    for v1, v2 in itertools.combinations(lamv, 2):
        S = set()
        for s_ in range(q):
            for t_ in range(q):
                S.add(int(geo.enc(geo.ADD[geo.MUL[s_, np.array(v1)], geo.MUL[t_, np.array(v2)]])))
        planes.append(S)

    def invariants(a, b):
        ca, cb = tuple(geo.C[a]), tuple(geo.C[b])
        amb = int(geo.sub(a, b))
        rab = rank_fq(geo, [ca, cb])
        rs = Counter(rank_fq(geo, [ca, cb, v]) for v in lamv)
        rp = Counter(rank_fq(geo, [ca, cb, v, w]) for v, w in itertools.combinations(lamv, 2))
        sp = sum(1 for v in lamv if rank_fq(geo, [ca, cb, v]) == rab) if rab == 2 else \
            (sum(1 for v in lamv if rank_fq(geo, [ca, cb, v]) == 1) if rab == 1 else 0)
        gem = int(any(a in S and b in S for S in planes))
        fmt = lambda c: ";".join(f"{k}:{c[k]}" for k in sorted(c, reverse=True))
        return dict(hyp_a=int(nhyp[a]), hyp_b=int(nhyp[b]), hyp_amb=int(nhyp[amb]), gem_sek=gem, rang_ab=rab,
                    sp_in_ab=sp, rang_mit_spalte=fmt(rs), rang_mit_spaltenpaar=fmt(rp))

    vs = lambda x: "(" + ",".join(str(int(c)) for c in geo.C[x]) + ")"
    out = []
    # --- lambda ---
    ng = mod.ng
    grep = {}
    for x in mod.Ap:
        grep.setdefault(int(mod.gid[x]), int(x))
    pa, pb = mod.trep
    nF = len(masks)
    for i, ((idx, val), hh) in enumerate(zip(rows, h)):
        rec = dict(art="lambda", id=i, wert=f"{lam[i]:.12g}")
        if i >= len(rows) - nF:
            u = us[i - (len(rows) - nF)]
            ncol = int(Inc[lam_idx, i - (len(rows) - nF)].sum())
            rec.update(bedeutung=f"Fourier H_u: 1 + sum_(H_u) g - sum_(nicht H_u) g/(q-1) >= 0; Spalten in H_u: {ncol}",
                       a="(" + ",".join(map(str, u)) + ")")
        elif len(idx) == 1 and idx[0] < ng:
            c = int(idx[0])
            rec.update(bedeutung=f"g_{c} >= 0", a=vs(grep[c]), b=vs(0), bahngroesse=int(mod.gsize[c]), var=f"g_{c}",
                       **invariants(grep[c], 0))
        elif len(idx) == 1:
            c = int(idx[0]) - ng
            a, b = int(pa[c]), int(pb[c])
            rec.update(bedeutung=f"T_{c} >= 0", a=vs(a), b=vs(b), bahngroesse=int(mod.tsize[c]), var=f"T_{c}",
                       **invariants(a, b))
        else:
            c = int(idx[0]) - ng
            y = int(idx[1])
            a, b = int(pa[c]), int(pb[c])
            dd = int(geo.sub(a, b))
            wer = [nm for nm, z in (("a", a), ("b", b), ("a-b", dd)) if int(mod.gid[z]) == y]
            rec.update(bedeutung=f"T_{c} <= g_{y} (g von {','.join(wer)})", a=vs(a), b=vs(b),
                       bahngroesse=int(mod.tsize[c]), var=f"T_{c}", **invariants(a, b))
        out.append(rec)
    # --- Y je Bahn ---
    pos = -np.ones(geo.n, dtype=np.int64)
    pos[A] = np.arange(N)
    PX = pos[P[:, A]]
    gi = [int(np.where((P == g).all(1))[0][0]) for g in BD.generators(P)] if P.shape[0] > 64 else list(range(P.shape[0]))
    ox, oy, ocnt, inv = BD.orbitals_gen(PX, gi)
    norb = len(ox)
    s = np.bincount(inv.ravel(), weights=Y.ravel(), minlength=norb)
    mean = s / ocnt
    dev = float(np.abs(Y - mean[inv]).max())
    m3 = mod.m3()
    L1 = m3["L"][0][0]
    tr = inv.T  # Bahn des transponierten Paares
    seen = np.zeros(norb, bool)
    for o in range(norb):
        if seen[o]:
            continue
        a_i, b_i = int(ox[o]), int(oy[o])
        ot = int(tr[a_i, b_i])
        seen[o] = seen[ot] = True
        size = int(ocnt[o]) + (int(ocnt[ot]) if ot != o else 0)
        lab = int(L1[a_i, b_i])
        if a_i == 0 and b_i == 0:
            var = "1"
        elif lab < 0:
            var = "-"
        elif lab < ng:
            var = f"g_{lab}"
        else:
            var = f"T_{lab - ng}"
        a, b = int(A[a_i]), int(A[b_i])
        out.append(dict(art="Y", id=o, a=vs(a), b=vs(b), bahngroesse=size, wert=f"{mean[o]:.12g}", var=var,
                        **invariants(a, b)))
    cols = ["art", "id", "bedeutung", "var", "a", "b", "bahngroesse", "wert", "hyp_a", "hyp_b", "hyp_amb",
            "gem_sek", "rang_ab", "sp_in_ab", "rang_mit_spalte", "rang_mit_spaltenpaar"]
    with open(dst, "w", newline="") as f:
        wri = csv.DictWriter(f, fieldnames=cols)
        wri.writeheader()
        for r in out:
            wri.writerow(r)
    lh = float(lam @ h)
    print(f"q={q} {lage}: {len(rows)} lineare Zeilen ({int((lam > 1e-9).sum())} mit lambda > 1e-9), "
          f"{norb} Bahnen auf A x A ({sum(1 for r in out if r['art'] == 'Y')} Zeilen nach Transposition), "
          f"Abweichung Y vom Bahnmittel {dev:.2e}; lambda^T h = {lh:.6f}, Y[0,0] = {Y[0, 0]:.6f}, "
          f"1 + lambda^T h + Y00 = {1 + lh + Y[0, 0]:.6f}; Spalten-Hyperebenen {len(colhyp)}", flush=True)


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
