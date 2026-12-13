"""Exakt rationale Pruefung eines Unzulaessigkeitszertifikats (Fassung R, 0/1).

Aus der SCS-Dualloesung des Programms max t:
  Z_b  (PSD-Bloecke)  ->  Z_b = L Lᵀ / D², L ganzzahlig (also exakt psd),
  lam  (LP-Zeilen)    ->  rationale Zahlen >= 0,
  mu   (Gleichungen)  ->  rationale Zahlen.
Fuer jeden zulaessigen Momentvektor y (y_0 = 1) gilt
  Phi(y) = sum_b <Z_b, B_b(y)> + sum lam_i lp_i(y) + sum mu_j eq_j(y) >= 0.
Phi(y) = sum_u phi_u y_u wird exakt berechnet.  Fuer echte W ist 0 <= y_u <= 1 (Anteil der
Mengen der Bahn u, die in W liegen).  Gilt  phi_0 + sum_{u>0} max(phi_u, 0) < 0,
so gibt es keine blockierende Menge mit |W| = A + delta.
"""
import sys
import time
from fractions import Fraction

import numpy as np
import scipy.sparse as sp

from g4solve import svec_to_mat, assemble

LIMB = 20


def int_contract(Zint, M):
    """Exakt: Zint (Liste/obj-Array von Python-ints, Laenge M.shape[0]) mal M (ganzzahlig, sparse) -> ints je Spalte."""
    Mt = M.T.tocsr().astype(np.float64)
    z = np.array(Zint, dtype=object)
    res = [0] * M.shape[1]
    k = 0
    while True:
        if all(v == 0 for v in z):
            break
        limb = np.array([int(v) % (1 << LIMB) for v in z], dtype=np.float64)
        z = np.array([int(v) >> LIMB for v in z], dtype=object)
        part = Mt @ limb
        assert np.abs(part).max(initial=0) < 2 ** 52
        pr = np.rint(part).astype(np.int64)
        assert np.all(pr == part)
        for u in np.nonzero(pr)[0]:
            res[u] += int(pr[u]) << (LIMB * k)
        k += 1
        if k > 12:
            # verbleibende Werte sind -1 (negative Zahlen): Rest exakt behandeln
            neg = np.array([int(v) for v in z], dtype=np.float64)
            pr = Mt @ neg
            prr = np.rint(pr).astype(np.int64)
            assert np.all(prr == pr)
            for u in np.nonzero(prr)[0]:
                res[u] += int(prr[u]) << (LIMB * k)
            break
    return res


def certify(model, sol, bits=36, log=print):
    t0 = time.time()
    blocks = assemble(model)
    U = model.U
    eqs = [b for b in blocks if b[0] == "eq"]
    lps = [b for b in blocks if b[0] == "lp"]
    psds = [b for b in blocks if b[0] == "psd"]
    yv = sol["y"]
    pos = 0
    phi = [Fraction(0)] * U
    D = 1 << bits
    # Gleichungen: mu' = -mu (siehe g4solve: Zeilen M y = 0)
    for _, _, _, M in eqs:
        r = M.shape[0]
        mu = [-Fraction(int(round(v * D)), D) for v in yv[pos:pos + r]]
        pos += r
        Mc = M.tocoo()
        for i, u, v in zip(Mc.row, Mc.col, Mc.data):
            fv = Fraction(v).limit_denominator(1)
            assert float(fv) == v
            phi[u] += mu[i] * fv
    # LP
    for _, _, _, M in lps:
        r = M.shape[0]
        lam = [Fraction(max(0, int(round(v * D))), D) for v in yv[pos:pos + r]]
        pos += r
        Mc = M.tocoo()
        for i, u, v in zip(Mc.row, Mc.col, Mc.data):
            fv = Fraction(v).limit_denominator(1)
            assert float(fv) == v
            phi[u] += lam[i] * fv
    pos += 1  # t-Deckel
    # PSD
    n = model.n
    for _, name, dim, M in psds:
        nsv = dim * (dim + 1) // 2
        Z = svec_to_mat(yv[pos:pos + nsv], dim)
        pos += nsv
        w, V = np.linalg.eigh(Z)
        w = np.clip(w, 0, None)
        Lf = V * np.sqrt(w)[None, :]
        Lint = np.rint(Lf * D).astype(np.int64)
        Lo = Lint.astype(object)
        Zint = (Lo @ Lo.T).reshape(-1)            # = D^2 * Z_rat
        # Koeffizienten ganzzahlig machen: Block f=0 hat 1/n
        scale = 1
        Mi = M * scale
        if np.any(np.abs(Mi.data - np.rint(Mi.data)) > 1e-9):
            scale = n
            Mi = M * scale
        Mi = sp.csr_matrix((np.rint(Mi.data), Mi.indices, Mi.indptr), shape=M.shape)
        assert np.abs(Mi.data - M.data * scale).max(initial=0) < 1e-9
        contr = int_contract(Zint, Mi)
        den = D * D * scale
        for u, v in enumerate(contr):
            if v:
                phi[u] += Fraction(v, den)
    assert pos == len(yv)
    worst = phi[0] + sum(max(p, 0) for p in phi[1:])
    log(f"  Zertifikat: phi_0 = {float(phi[0]):.6e}, Summe positiver Reste = "
        f"{float(sum(max(p, 0) for p in phi[1:])):.3e}, max|phi_u| = {float(max(abs(p) for p in phi[1:])):.3e}")
    ok = worst < 0
    log(f"  EXAKT GEPRUEFT: {'unzulaessig (Zertifikat gueltig)' if ok else 'NICHT zertifiziert'}; "
        f"Schranke phi_0 + sum max(phi_u,0) = {float(worst):.6e} ({time.time() - t0:.1f} s)")
    return ok, worst, phi


if __name__ == "__main__":
    import os
    from g4sdp import Modell
    from g4solve import solve
    q, delta = int(sys.argv[1]), int(sys.argv[2])
    assert q in (3, 4), "Exakte Pruefung nur fuer reelle Charaktere (q = 4) bzw. q = 3 nicht noetig"
    m = Modell(q, "bin", delta)
    sol = solve(m, eps=float(os.environ.get("EPS", "1e-7")))
    if sol["t"] >= 0:
        print("  numerisch zulaessig, kein Zertifikat")
    else:
        certify(m, sol)
