"""Gegenlese kappa_r (Opus), Teil B: volle Konstruktion bei r = 4.

Eigene Umsetzung nach dem Text von LEMMA_Z_KAPPA_R_ASTRA.md §§2-6
(ohne check.py).  q = p * 2^d, [q] = F_p x F_2^d (Symbol s: grob s // L,
fein s % L), r = 4, C = {0}, feine Bedingungen aus bits.Scheme
(Astras reservierte Bits, d = 3).

Geprueft wird exakt (ganzzahlig bzw. rational):
  (2) E J_A = 1/(pq), Spaltenzahl je T-Schnitt gleich I_T;
  Haelften: in jedem T-Schnitt mit I_T = 1 zerlegen die beiden
      Flaechen durch jede Achse i in T die Achse genau einmal;
  (3) d_B = m J_B + sum_T I_T + X_B auf allen Flaechen;
  Konflikte von P (Geraden mit >= 2 Woertern), nach Typ;
  (4),(5): Vertraeglichkeit, Wohldefiniertheit von a_V, Randverteilungen
      von F exakt gleich g_B, Masse N + N/(2p) - |P|, |F-(1-Z)| <= c/p;
  Abschneiden, Kuerzen, Trefferidentitaet aus §5;
  Ergaenzung (gewichtet-zufaellig gierig, gekappt bei floor(M)) und
  Reparatur; dann Geradeneinfachheit, Blockierung, Satz K je Orientierung,
  Paaridentitaet sum binom(h,2) = sum_F n_F(n_F-1), Kreuzungen mit h >= 2,
  epsilon, D, #h=2 gegen die Vorhersage (1).
Die Ergaenzung hat keine asymptotische Garantie; die Zahlen zeigen nur,
wie weit kleine p vom Grenzwert entfernt sind.
"""
import itertools
import os
import sys
from fractions import Fraction
from math import floor

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from bits import Scheme  # noqa: E402

R = (0, 1, 2, 3)
P2 = list(itertools.combinations(R, 2))
T3 = list(itertools.combinations(R, 3))


def out_of(A):
    return tuple(x for x in R if x not in A)


def run(p, d, seed):
    L = 2 ** d
    q = p * L
    m = q // 2
    N = q * q
    b = len(P2)
    sch = Scheme(4, reserve=True, free_bit=False)
    assert sch.d == d
    sym = np.arange(q)
    coarse = sym // L
    fine = sym % L
    I1 = (coarse == 0).astype(np.int64)          # I_T als Funktion von x_{R\T}
    half = fine & 1                              # erstes feines Bit
    lines = []

    def par(vec):
        x = fine & vec
        c = np.zeros(q, dtype=np.int64)
        for t in range(d):
            c ^= (x >> t) & 1
        return c

    def evalform(A, form):
        k, l = out_of(A)
        const = form & 1
        vk = (form >> 1) & (L - 1)
        vl = (form >> (1 + d)) & (L - 1)
        return const ^ par(vk)[:, None] ^ par(vl)[None, :]

    # --- §2: ausgezeichnete Flaechen, Formel (2), Haelften -------------
    J, C = {}, {}
    ok2 = True
    for A in P2:
        k, l = out_of(A)
        ok = (I1[:, None] * I1[None, :]).astype(bool)
        for c in sch.constraints(A):
            ok &= evalform(A, c) == 0
        J[A] = ok
        ok2 &= int(ok.sum()) * p * q == N        # E J_A = 1/(pq)
        ok2 &= bool(np.all(ok.sum(axis=0) == I1))   # T = A + k, x_{-T} = x_l
        ok2 &= bool(np.all(ok.sum(axis=1) == I1))   # T = A + l
        i, j = A
        fi_k, fi_l = evalform(A, sch.f(A, i, k)), evalform(A, sch.f(A, i, l))
        fj_k, fj_l = evalform(A, sch.f(A, j, k)), evalform(A, sch.f(A, j, l))
        ok2 &= bool(np.all((fi_k == fi_l)[ok])) and bool(np.all((fj_k == fj_l)[ok]))
        C[(A, i)] = fi_k
        C[(A, j)] = fj_k
    nd = int(J[P2[0]].sum())
    lines.append(f"p={p} d={d} q={q} N={N} m={m} ausgezeichnet_je_Orientierung={nd} "
                 f"N/(pq)={Fraction(N, p * q)} (2)_und_Gleichheit_f^k={ok2}")

    # --- Vorgabe: Matchings ---------------------------------------------
    rng = np.random.default_rng(seed)
    words, origin, oface = [], [], []
    for a_idx, A in enumerate(P2):
        i, j = A
        k, l = out_of(A)
        for (xk, xl) in zip(*np.nonzero(J[A])):
            Hi = sym[half == C[(A, i)][xk, xl]]
            Hj = sym[half == C[(A, j)][xk, xl]]
            assert len(Hi) == m and len(Hj) == m
            Hj = rng.permutation(Hj)
            for t in range(m):
                w = [0, 0, 0, 0]
                w[i], w[j], w[k], w[l] = Hi[t], Hj[t], xk, xl
                words.append(w)
                origin.append(a_idx)
                oface.append((xk, xl))
    Pw = np.array(words, dtype=np.int64)
    origin = np.array(origin)
    nP = len(Pw)
    lines.append(f"|P|={nP} bN/(2p)={Fraction(b * N, 2 * p)}")

    # Haelften im Schnitt: jede Achse i in T genau einmal belegt
    okH = True
    nslices = 0
    for T in T3:
        c = out_of(T)[0]
        for xc in np.nonzero(I1)[0]:
            nslices += 1
            for i in T:
                use = [a for a, A in enumerate(P2) if i in A and set(A) <= set(T)]
                sel = np.isin(origin, use) & (Pw[:, c] == xc)
                vals = np.sort(Pw[sel, i])
                okH &= bool(np.array_equal(vals, sym))
    lines.append(f"Schnitte_mit_I_T=1: {nslices} Haelften_komplementaer={okH}")

    # --- (3) ---------------------------------------------------------------
    dB, XB = {}, {}
    ok3 = True
    for B in P2:
        k, l = out_of(B)
        cnt = np.zeros((q, q), dtype=np.int64)
        np.add.at(cnt, (Pw[:, k], Pw[:, l]), 1)
        dB[B] = cnt
        Aopp = P2.index(out_of(B))
        sel = origin == Aopp
        x = np.zeros((q, q), dtype=np.int64)
        np.add.at(x, (Pw[sel, k], Pw[sel, l]), 1)
        XB[B] = x
        # T = B+k: R\T = {l}; T = B+l: R\T = {k}
        rhs = m * J[B] + I1[None, :] + I1[:, None] + x
        ok3 &= bool(np.array_equal(cnt, rhs))
    lines.append(f"(3)_exakt_auf_allen_Flaechen={ok3}")

    # --- Z ----------------------------------------------------------------
    sh = (q, q, q, q)

    def bc(arr, axes):
        """Funktion der Koordinaten 'axes' (aufsteigend) auf den Wuerfel."""
        shape = [1, 1, 1, 1]
        for a in axes:
            shape[a] = q
        return arr.reshape(shape)

    Z = np.zeros(sh, dtype=np.int16)
    for T in T3:
        Z += bc(I1, out_of(T)).astype(np.int16)
    for B in P2:
        Z += bc(XB[B], out_of(B)).astype(np.int16)
    zz = int((Z.astype(np.int64) * (Z - 1)).sum())
    EZ2 = Fraction(zz, q ** 4)
    hist = np.bincount(Z.ravel()).tolist()
    lines.append(f"Z_hist={hist} E[Z(Z-1)]*p^2={float(EZ2 * p * p):.4f}")
    # §3.2: Mittel von X_B ueber die dritte Achse, maximal
    mx = Fraction(0)
    for B in P2:
        mx = max(mx, Fraction(int(XB[B].sum(axis=0).max()), q),
                 Fraction(int(XB[B].sum(axis=1).max()), q))
    lines.append(f"max_Mittel_X_B_ueber_dritte_Achse*p={float(mx * p):.4f}")

    # --- Konflikte und Streichungen (§3.3) ---------------------------------
    alive = np.ones(nP, dtype=bool)
    ctype = {}
    for ell in R:
        oth = [a for a in R if a != ell]
        key = Pw[:, oth[0]] * q * q + Pw[:, oth[1]] * q + Pw[:, oth[2]]
        order = np.argsort(key, kind="stable")
        ks = key[order]
        for s in np.nonzero(ks[1:] == ks[:-1])[0]:
            w1, w2 = order[s], order[s + 1]
            A1, A2 = P2[origin[w1]], P2[origin[w2]]
            inter = len(set(A1) & set(A2))
            same = bool(np.array_equal(Pw[w1], Pw[w2]))
            tag = ("gleich" if same else
                   f"|A∩B|={inter},Achse_in_A∩B={ell in set(A1) & set(A2)}")
            ctype[tag] = ctype.get(tag, 0) + 1
    deleted = 0
    while True:
        bad = np.zeros(nP, dtype=np.int64)
        idx = np.nonzero(alive)[0]
        for ell in R:
            oth = [a for a in R if a != ell]
            key = Pw[idx, oth[0]] * q * q + Pw[idx, oth[1]] * q + Pw[idx, oth[2]]
            u, inv, cnt = np.unique(key, return_inverse=True, return_counts=True)
            bad[idx] += (cnt[inv] >= 2)
        if bad.max() == 0:
            break
        alive[int(np.argmax(bad))] = False
        deleted += 1
    lines.append(f"Konfliktpaare={dict(sorted(ctype.items()))} gestrichen={deleted} "
                 f"(Schnitte*3={3 * nslices}, N/p^2={Fraction(N, p * p)})")

    # --- §4: Sollwerte, F, Abschneiden ---------------------------------------
    g = {B: 1 + m * J[B] - dB[B] for B in P2}
    # Vertraeglichkeit: Mittel ueber dritte Achse fuer alle B in T gleich
    okV = True
    for T in T3:
        c = out_of(T)[0]
        vals = []
        for B in itertools.combinations(T, 2):
            k, l = out_of(B)
            arr = g[B].sum(axis=0) if k != c else g[B].sum(axis=1)
            vals.append(arr)
        okV &= all(np.array_equal(vals[0], v) for v in vals[1:])
    meanI = Fraction(int(I1.sum()), q)
    aU = {}
    for B in P2:
        U = out_of(B)
        k, l = U
        arr = np.empty((q, q), dtype=object)
        for xk in range(q):
            for xl in range(q):
                mus = Fraction(1)
                for T in T3:
                    cT = out_of(T)[0]
                    if cT == k:
                        mus -= int(I1[xk])
                    elif cT == l:
                        mus -= int(I1[xl])
                    else:
                        mus -= meanI
                arr[xk, xl] = int(g[B][xk, xl]) - mus
        aU[U] = arr
    a1 = {}
    okW = True
    for ell in R:
        cands = []
        for U, arr in aU.items():
            if ell not in U:
                continue
            ax = 1 if U[0] == ell else 0
            cands.append([sum(arr[x, :]) / q if ax == 1 else sum(arr[:, x]) / q
                          for x in range(q)])
        okW &= all(c == cands[0] for c in cands[1:])
        a1[ell] = cands[0]
    a0 = sum(a1[0]) / q
    okW &= all(sum(a1[ell]) / q == a0 for ell in R)
    const_pred = Fraction(len(T3) - 2, p)
    dens = set()
    comps = []
    for U, arr in aU.items():
        k, l = U
        cu = np.empty((q, q), dtype=object)
        for xk in range(q):
            for xl in range(q):
                cu[xk, xl] = arr[xk, xl] - a1[k][xk] - a1[l][xl] + a0
                dens.add(cu[xk, xl].denominator)
        comps.append((U, cu))
    for ell in R:
        cu = [a1[ell][x] - a0 for x in range(q)]
        dens.update(c.denominator for c in cu)
        comps.append(((ell,), cu))
    dens.add(a0.denominator)
    Dn = 1
    for dd in dens:
        Dn = Dn * dd // np.gcd(Dn, dd)
    Dn = int(Dn)
    FD = np.full(sh, int(a0 * Dn), dtype=np.int64)
    S = np.ones(sh, dtype=np.int64)
    for T in T3:
        S -= bc(I1, out_of(T))
    FD += S * Dn
    for U, cu in comps:
        arr = np.array([int(x * Dn) for x in np.ravel(cu)], dtype=np.int64)
        FD += bc(arr.reshape((q,) * len(U)), U)
    okM = True
    for B in P2:
        i, j = B
        okM &= bool(np.array_equal(FD.sum(axis=(i, j)), q * q * Dn * g[B]))
    mass = Fraction(int(FD.sum()), Dn * q * q)
    mass_pred = N + Fraction(N, 2 * p) - nP
    dev = Fraction(int(np.abs(FD - (1 - Z.astype(np.int64)) * Dn).max()), Dn)
    zero = Z == 0
    Fz = FD[zero]
    lines.append(f"Vertraeglich={okV} a_V_wohldefiniert={okW} a_U-Konstante=(C(4,3)-2)/p="
                 f"{const_pred} Raender_gleich_g_B={okM} Nenner={Dn}")
    lines.append(f"Masse={mass} Soll N+N/(2p)-|P|={mass_pred} "
                 f"max|F-(1-Z)|*p={float(dev * p):.4f} "
                 f"F_auf_Z=0_in=[{float(Fz.min() / Dn):.4f},{float(Fz.max() / Dn):.4f}]")
    cut = Fraction(int(Fz.sum()), Dn * q * q)
    abserr = Fraction(int(np.abs(FD[~zero]).sum()), Dn * q ** 4)
    # Trefferidentitaet §5: #getroffene B-Flaechen = N(1-EF) - N E(V_B-1)_+
    EF = mass / N
    okT = True
    for B in P2:
        V = 1 - g[B]
        hits = int((dB[B] > 0).sum())
        okT &= Fraction(hits) == N * (1 - EF) - int(np.maximum(V - 1, 0).sum())
    # Kuerzen
    w = np.where(zero, FD, 0).astype(np.float64) / (Dn * q * q)
    for B in P2:
        i, j = B
        load = w.sum(axis=(i, j))
        fac = np.where(load > 1, 1 / np.maximum(load, 1e-300), 1.0)
        k, l = out_of(B)
        w *= bc(fac, (k, l))
    maxload = max(float(w.sum(axis=B).max()) for B in P2)
    Mtrim = float(w.sum())
    lines.append(f"abgeschnitten={cut} ({float(cut):.3f}) E|F-F_cut|*p^2="
                 f"{float(abserr * p * p):.4f} gekuerzt={Mtrim:.3f} "
                 f"max_Last={maxload:.6f} Trefferidentitaet={okT}")

    # --- Ergaenzung (gierig, gewichtete Zufallsreihenfolge) ---------------
    Wc = np.zeros(sh, dtype=bool)
    keep = Pw[alive]
    Wc[keep[:, 0], keep[:, 1], keep[:, 2], keep[:, 3]] = True
    cand = np.argwhere(w > 0)
    wc = w[w > 0]
    rng2 = np.random.default_rng(seed + 1)
    key = rng2.exponential(size=len(wc)) / wc
    cand = cand[np.argsort(key, kind="stable")]
    used = [bytearray(q * q) for _ in P2]
    fidx = []
    for B in P2:
        k, l = out_of(B)
        fidx.append((cand[:, k] * q + cand[:, l]).tolist())
    cap = floor(Mtrim)
    acc = 0
    nb = len(P2)
    for t in range(len(cand)):
        if acc >= cap:
            break
        ok = True
        for o in range(nb):
            if used[o][fidx[o][t]]:
                ok = False
                break
        if ok:
            for o in range(nb):
                used[o][fidx[o][t]] = 1
            y = cand[t]
            Wc[y[0], y[1], y[2], y[3]] = True
            acc += 1
    # --- Reparatur ---------------------------------------------------------
    rng3 = np.random.default_rng(seed + 2)
    empty = []
    for o, B in enumerate(P2):
        i, j = B
        nf = Wc.sum(axis=(i, j))
        for (xk, xl) in np.argwhere(nf == 0):
            empty.append((o, int(xk), int(xl)))
    nempty = [sum(1 for e in empty if e[0] == o) for o in range(len(P2))]
    vplus = [int(np.maximum(-g[B], 0).sum()) for B in P2]   # N E(V_B-1)_+
    lines.append(f"vor_Reparatur: leer_je_Orientierung={nempty} "
                 f"N*E(V_B-1)_+={vplus} M_signiert-M_gekuerzt={float(mass) - Mtrim:.1f}")
    empty = [empty[t] for t in rng3.permutation(len(empty))]
    rep = 0
    for (o, xk, xl) in empty:
        i, j = P2[o]
        k, l = out_of(P2[o])
        idx = [slice(None)] * 4
        idx[k], idx[l] = xk, xl
        if Wc[tuple(idx)].any():
            continue
        # Gerade in Richtung k durch (y_i, y_j, *, y_l=xl)
        idk = [slice(None)] * 4
        idk[l] = xl
        bk = Wc[tuple(idk)].any(axis=[a for a in R if a != l].index(k))
        idl = [slice(None)] * 4
        idl[k] = xk
        bl = Wc[tuple(idl)].any(axis=[a for a in R if a != k].index(l))
        allowed = ~(bk | bl)        # Achsen (i, j) in aufsteigender Reihenfolge
        pts = np.argwhere(allowed)
        assert len(pts) >= q * q // 2
        yi, yj = pts[rng3.integers(len(pts))]
        y = [0, 0, 0, 0]
        y[i], y[j], y[k], y[l] = yi, yj, xk, xl
        Wc[tuple(y)] = True
        rep += 1

    # --- Endpruefung ---------------------------------------------------------
    nW = int(Wc.sum())
    eps = nW - N
    lin = all(int(Wc.sum(axis=ell).max()) <= 1 for ell in R)
    blk = all(int(Wc.sum(axis=B).min()) >= 1 for B in P2)
    satzK = all(int((Wc.sum(axis=B) - 1).sum()) == eps for B in P2)
    cntl = [Wc.sum(axis=ell).astype(np.int8) for ell in R]
    h = np.zeros(sh, dtype=np.int8)
    for ell in R:
        h += np.expand_dims(cntl[ell], ell)
    h = np.where(Wc, 1, h)
    D = int(np.maximum(h.astype(np.int64) - 1, 0).sum())
    hh = np.bincount(h.ravel()).tolist()
    pair_h = int((h.astype(np.int64) * (h - 1) // 2).sum())
    pair_F = sum(int((Wc.sum(axis=B).astype(np.int64) * (Wc.sum(axis=B) - 1)).sum())
                 for B in P2)
    # Kreuzungen der verbliebenen Vorgaben
    cross = set()
    okC = True
    kept_idx = np.nonzero(alive)[0]
    groups = {}
    for t in kept_idx:
        groups.setdefault((int(origin[t]), oface[t]), []).append(t)
    for (a_idx, _), ws in groups.items():
        i, j = P2[a_idx]
        for t1 in ws:
            for t2 in ws:
                if t1 == t2:
                    continue
                y = Pw[t1].copy()
                y[j] = Pw[t2][j]
                cross.add(tuple(int(v) for v in y))
    for y in cross:
        okC &= h[y] >= 2
    n2 = hh[2] if len(hh) > 2 else 0
    eps_pred = Fraction(N, 2 * p)
    D_pred = Fraction(b * q * N, 4 * p)
    lines.append(f"Ergaenzung: Vorgaben_behalten={int(alive.sum())} gepackt={acc} "
                 f"(Kappe {cap}) repariert={rep}")
    lines.append(f"geradeneinfach={lin} blockierend={blk} SatzK_je_Orientierung={satzK} "
                 f"Paaridentitaet={pair_h == pair_F} ({pair_h})")
    lines.append(f"eps={eps} (Vorhersage N/(2p)={eps_pred}) D={D} "
                 f"(Vorhersage bqN/(4p)={D_pred}) h_hist={hh}")
    lines.append(f"Kreuzungen={len(cross)} alle_h>=2={okC} #h=2={n2} "
                 f"D/(q eps)={D / (q * eps):.4f} Kreuzungen/(q eps)={len(cross) / (q * eps):.4f} "
                 f"Kreuzungen/(q N/(2p))={float(Fraction(len(cross)) / (q * eps_pred)):.4f} "
                 f"b/2={b / 2}")
    return lines


def main():
    for (p, d, seed) in [(3, 3, 4490), (5, 3, 4491), (7, 3, 4492)]:
        for ln in run(p, d, seed):
            print(ln, flush=True)


if __name__ == "__main__":
    main()
