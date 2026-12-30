"""Gegenlese kappa_r (Opus), Teil C: Trend der Fehlerterme aus §§3-4 in p.

r = 4, d = 3 (L = 8 fest), p = 5 ... 23.  Baut wie wuerfel.py die Vorgabe P
und die Funktion F aus (5), wertet aber schichtweise (x_0 fest) aus und
braucht daher den vollen Wuerfel nicht im Speicher.  Alle Summen exakt.
Ausgegeben werden die mit p bzw. p^2 skalierten Groessen, die nach Astra
beschraenkt bleiben muessen:
  p*E[Z], p^2*E[Z(Z-1)], p*Pr(Z>=1), p^2*E(Z-1)_+, p^2*E|F-F_cut|,
  p*max|F-(1-Z)|, p*max_T,B Mittel X_B ueber die dritte Achse.
"""
import itertools
import os
import sys
from fractions import Fraction

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bits import Scheme  # noqa: E402

R = (0, 1, 2, 3)
P2 = list(itertools.combinations(R, 2))
T3 = list(itertools.combinations(R, 3))


def out_of(A):
    return tuple(x for x in R if x not in A)


def trend(p, d, seed):
    L = 2 ** d
    q = p * L
    m = q // 2
    N = q * q
    sch = Scheme(4, reserve=True, free_bit=False)
    sym = np.arange(q)
    fine = sym % L
    I1 = (sym // L == 0).astype(np.int64)
    half = fine & 1

    def par(vec):
        x = fine & vec
        c = np.zeros(q, dtype=np.int64)
        for t in range(d):
            c ^= (x >> t) & 1
        return c

    def evalform(form):
        return (form & 1) ^ par((form >> 1) & (L - 1))[:, None] \
            ^ par((form >> (1 + d)) & (L - 1))[None, :]

    rng = np.random.default_rng(seed)
    J, XB, dB = {}, {}, {}
    words, origin = [], []
    for a_idx, A in enumerate(P2):
        ok = (I1[:, None] * I1[None, :]).astype(bool)
        for c in sch.constraints(A):
            ok &= evalform(c) == 0
        J[A] = ok
        i, j = A
        k, l = out_of(A)
        ci, cj = evalform(sch.f(A, i, k)), evalform(sch.f(A, j, k))
        for (xk, xl) in zip(*np.nonzero(ok)):
            Hi = sym[half == ci[xk, xl]]
            Hj = rng.permutation(sym[half == cj[xk, xl]])
            for t in range(m):
                w = [0, 0, 0, 0]
                w[i], w[j], w[k], w[l] = Hi[t], Hj[t], xk, xl
                words.append(w)
                origin.append(a_idx)
    Pw = np.array(words, dtype=np.int64)
    origin = np.array(origin)
    for B in P2:
        k, l = out_of(B)
        cnt = np.zeros((q, q), dtype=np.int64)
        np.add.at(cnt, (Pw[:, k], Pw[:, l]), 1)
        dB[B] = cnt
        sel = origin == P2.index(out_of(B))
        x = np.zeros((q, q), dtype=np.int64)
        np.add.at(x, (Pw[sel, k], Pw[sel, l]), 1)
        XB[B] = x
    mx = max(max(int(XB[B].sum(axis=0).max()), int(XB[B].sum(axis=1).max()))
             for B in P2)
    g = {B: 1 + m * J[B] - dB[B] for B in P2}
    # a_U exakt: Nenner p (Mittel von I ueber eine Achse ist 1/p)
    meanI = Fraction(int(I1.sum()), q)
    assert meanI == Fraction(1, p)
    aUp = {}
    for B in P2:
        U = out_of(B)
        k, l = U
        # p * a_U = p*g_B - p*M_U S, M_U S = 1 - I(x_k)*[..] - ...
        mus_p = np.full((q, q), p, dtype=np.int64)
        for T in T3:
            cT = out_of(T)[0]
            if cT == k:
                mus_p -= p * I1[:, None]
            elif cT == l:
                mus_p -= p * I1[None, :]
            else:
                mus_p -= 1
        aUp[U] = p * g[B] - mus_p          # = p * a_U, ganzzahlig
    # Skalierung Dn = p*q^2: a_ell = Mittel ueber eine Achse, a_0 ueber zwei
    Dn = p * q * q
    aU = {U: v * q * q for U, v in aUp.items()}        # Dn * a_U
    a1 = {}
    for ell in R:
        vals = []
        for U, v in aU.items():
            if ell in U:
                vals.append(v.sum(axis=1) // q if U[0] == ell else v.sum(axis=0) // q)
                assert np.all((v.sum(axis=1) if U[0] == ell else v.sum(axis=0)) % q == 0)
        assert all(np.array_equal(vals[0], w) for w in vals[1:])
        a1[ell] = vals[0]
    tot = int(a1[0].sum())
    assert tot % q == 0
    a0 = tot // q
    comps = []
    for U, v in aU.items():
        k, l = U
        comps.append((U, v - a1[k][:, None] - a1[l][None, :] + a0))
    for ell in R:
        comps.append(((ell,), a1[ell] - a0))

    def bc(arr, axes):
        shape = [1, 1, 1, 1]
        for a in axes:
            shape[a] = q
        return arr.reshape(shape)

    Ivec = {T: bc(I1, out_of(T)) for T in T3}
    Xb = {B: bc(XB[B], out_of(B)) for B in P2}
    Cb = [bc(c, U) for U, c in comps]

    def at(arr4, x0):
        return arr4[x0 if arr4.shape[0] == q else 0]

    sZ = sZZ = sZ1 = sZm = sAbs = 0
    maxdev = 0
    for x0 in range(q):
        Z = np.zeros((q, q, q), dtype=np.int64)
        for T in T3:
            Z = Z + at(Ivec[T], x0)
        for B in P2:
            Z = Z + at(Xb[B], x0)
        S = np.ones((q, q, q), dtype=np.int64)
        for T in T3:
            S = S - at(Ivec[T], x0)
        FD = S * Dn + a0
        for c in Cb:
            FD = FD + at(c, x0)
        sZ += int(Z.sum())
        sZZ += int((Z * (Z - 1)).sum())
        sZ1 += int((Z >= 1).sum())
        sZm += int(np.maximum(Z - 1, 0).sum())
        sAbs += int(np.abs(FD[Z >= 1]).sum())
        maxdev = max(maxdev, int(np.abs(FD - (1 - Z) * Dn).max()))
    V = q ** 4
    fmt = lambda x: f"{float(x):.3f}"
    return (f"p={p} q={q} pE[Z]={fmt(Fraction(sZ * p, V))} "
            f"p^2E[Z(Z-1)]={fmt(Fraction(sZZ * p * p, V))} "
            f"pPr(Z>=1)={fmt(Fraction(sZ1 * p, V))} "
            f"p^2E(Z-1)_+={fmt(Fraction(sZm * p * p, V))} "
            f"p^2E|F-F_cut|={fmt(Fraction(sAbs * p * p, V * Dn))} "
            f"p*max|F-(1-Z)|={fmt(Fraction(maxdev * p, Dn))} "
            f"p*maxMittelX={fmt(Fraction(mx * p, q))}")


def main():
    for p, seed in [(5, 4491), (7, 4492), (11, 4493), (13, 4494),
                    (17, 4495), (19, 4496), (23, 4497)]:
        print(trend(p, 3, seed), flush=True)


if __name__ == "__main__":
    main()
