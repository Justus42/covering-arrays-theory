"""Lemma Z ueber Stabilitaet zu Netzrueckzuegen. Exakte Kontrollen zu LEMMA_Z_STABILITAET_FABLE.md.

Je Array und Ankerpaar: Ankerschichten T_sigma in X = [q]^q, g_sigma = A psi_sigma (Nachbarzahl in H(q,q)),
einfarbige Punkte X0, Klassen T_tau0 = T_tau n X0, V(tau, sigma) = Varianzsumme von g_sigma auf T_tau0.
Geprueft werden, in ganzen Zahlen bzw. Bruechen:

L1  Schubfach:  omega(x) >= (q-1) - eps1 - eps2 an jedem einfarbigen Punkt; hoechstens 4qd unsaubere Zeilen.
L2  ungesaettigte Paare (tau, sigma):  a0 <= 2V  und  sum C(g,2) <= 2V.
L3  gesaettigte Paare:  #{g = 0} <= V/2  und  a0(sigma,tau) >= a0(tau,sigma) + n_tau - n_sigma - V/2 - Gx.
L4  Flaechenungleichung (unter (L)):  Ecken = m(m-1);  rho'_F <= k_F;
    kappa_F(sigma) <= D_sigma + k_F + u_F(sigma);  sum_F u_F(sigma) <= 2 V_sigma.
L5  D_sigma <= 2 (Gamma0_sigma + d) / Q;  Gamma0_sigma <= X_sigma (unter (L)).
N9  Flaechenschranke:  Q (m(m-1) - 2 k_F - u_F) <= 2 (Gamma0_sigma + d)  fuer jede Schicht und alte Flaeche.
H   Hauptzaehlung je Schicht (unter (L)), fuer mehrere Schwellen k*:
    (Gamma0_sigma - Xhv_sigma - 2 V_sigma)_+^2 <= 2 (D_sigma + k*) (sum ueber leichte Flaechen von e)^2.
S   Schluss von N10 fuer mehrere (c_max, k*):  (q-1) * #saubere einfarbige Punkte normaler Schichten <= W0_N,
    W0_N <= Gamma0_N + Fehler + 2V,  Gamma0_N <= a^2 + 2b.
Dazu die Kennzahlen V, Spur K' (Klassenprojektion), Spur K (Satz N3, exakt), Streuung.
Gleitkomma nur bei den angezeigten Quotienten (aus exakten Bruechen) und im Schritt Gamma0_N <= a^2 + 2b (Wurzel).
Teil C baut Netzrueckzuege ueber F_3, F_4, F_5; Teil D Zufallsproben mit festem Seed. Keine Suche nach Arrays.
"""
import sys
from fractions import Fraction
from itertools import combinations, product
from math import comb, isqrt, sqrt
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
FZ = ROOT / "scripts" / "fernziel"
MOD = FZ / "kriterium_b_naben/modelle"
INPUTS = [
    (3, MOD / "CA_33_3_5_3_s1.txt"),
    (3, MOD / "CA_34_3_5_3_s1.txt"),
    (3, FZ / "streifen_reparatur_dot/CA35.txt"),
    (3, MOD / "CA_36_3_5_3_s1.txt"),
    (3, MOD / "CA_40_3_5_3_s1.txt"),
    (3, FZ / "streifen_reparatur_dot/CA45-plus.txt"),
    (3, FZ / "streifen_reparatur_dot/CA45-minus.txt"),
    (4, MOD / "CA_380_4_6_4_s1.txt"),
    (4, MOD / "CA_420_4_6_4_s1.txt"),
    (5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
]
CHECKS = {}


def ok(name, cond):
    CHECKS[name] = CHECKS.get(name, 0) + 1
    if not cond:
        raise AssertionError(name)


def load(q, path):
    return sorted({tuple(map(int, line.split())) for line in path.read_text().splitlines() if line.strip()})


def frac_solve(Dm, Mm):
    """Loest D Y = M ueber Q (D symmetrisch positiv semidefinit, Spalten von M im Bild von D); freie Variablen 0."""
    k = Dm.shape[0]
    A = [[Fraction(int(v)) for v in Dm[i]] + [Fraction(int(v)) for v in Mm[i]] for i in range(k)]
    piv = []
    r = 0
    for c in range(k):
        p = next((i for i in range(r, k) if A[i][c] != 0), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        inv = 1 / A[r][c]
        A[r] = [v * inv for v in A[r]]
        for i in range(k):
            if i != r and A[i][c] != 0:
                f = A[i][c]
                A[i] = [vi - f * vr for vi, vr in zip(A[i], A[r])]
        piv.append(c)
        r += 1
    for i in range(r, k):
        assert all(v == 0 for v in A[i]), "M nicht im Bild von D"
    Y = [[Fraction(0)] * k for _ in range(k)]
    for i, c in enumerate(piv):
        Y[c] = A[i][k:]
    return Y


def geometry(q):
    """Nachbarn je Richtung in X = [q]^q und Flaechennummern je Richtungspaar."""
    B = q**q
    digits = np.array(np.unravel_index(np.arange(B), (q,) * q)).T          # B x q
    w = q ** np.arange(q - 1, -1, -1)
    nb = np.zeros((B, q, q - 1), dtype=np.int64)                           # nb[x, i, :] Nachbarn in Richtung i
    for i in range(q):
        for t in range(1, q):
            d2 = digits.copy()
            d2[:, i] = (d2[:, i] + t) % q
            nb[:, i, t - 1] = d2 @ w
    face = {}
    for i, j in combinations(range(q), 2):
        d2 = digits.copy()
        d2[:, i] = 0
        d2[:, j] = 0
        _, inv = np.unique(d2 @ w, return_inverse=True)
        face[(i, j)] = inv                                                 # Q Flaechen je Richtungspaar
    return B, digits, w, nb, face


def analyse(q, rows, I0, geo, thresholds, exactK=False):
    """Alle Kontrollen fuer ein Ankerpaar. Rueckgabe: Kennzahlen. exactK: Spur K als Bruch."""
    B, digits, w, nb, face = geo
    n = q + 2
    Q = q**(q - 2)
    q2 = q * q
    R = np.array(rows, dtype=np.int64)
    old = [c for c in range(n) if c not in I0]
    xs = R[:, old] @ w
    sg = R[:, I0[0]] * q + R[:, I0[1]]
    N = len(rows)
    d = N - B
    psi = np.zeros((q2, B), dtype=np.int64)
    psi[sg, xs] = 1
    ok("Zeilen verschieden", int(psi.sum()) == N)
    c = psi.sum(axis=0)
    ok("Ankerflaechen getroffen", int(c.min()) >= 1)
    single = c == 1
    multi = ~single
    lay = np.where(single, psi.argmax(axis=0), -1)                         # Schicht einfarbiger Punkte
    size = psi.sum(axis=1)
    cs = size - Q
    ok("Schichten blockieren (Groesse)", int(cs.min()) >= 0)
    gdir = psi[:, nb].sum(axis=3)                                          # q2 x B x q
    g = gdir.sum(axis=2)                                                   # q2 x B
    gx = (psi * multi[None, :])[:, nb].sum(axis=(2, 3))                    # mehrfarbige Nachbarn der Farbe sigma
    Lcond = bool((g[psi == 1] == 0).all())                                 # (L): keine zwei Zeilen einer Schicht auf einer Geraden
    delta = c - 1
    ok("Summe delta = d", int(delta.sum()) == d)

    # ---- alte Flaechen: m_F(sigma), k_F
    mF, kF = {}, {}
    for p, fid in face.items():
        m = np.zeros((q2, Q), dtype=np.int64)
        for s in range(q2):
            m[s] = np.bincount(fid, weights=psi[s], minlength=Q).astype(np.int64)
        ok("alte Flaechen getroffen", int(m.min()) >= 1)
        mF[p] = m
        kF[p] = np.bincount(fid, weights=delta, minlength=Q).astype(np.int64)
        ok("k_F = Summe der Schichtueberschuesse", bool((kF[p] == (m - 1).sum(axis=0)).all()))
        ok("Ueberschuss je Richtungspaar = c_sigma", bool(((m - 1).sum(axis=1) == cs).all()))

    # ---- L1: Schubfach
    nfor = np.zeros(B, dtype=np.int64)
    omega = np.clip(g - 1, 0, None).sum(axis=0)                            # omega(x)
    sa, sb = np.arange(q2) // q, np.arange(q2) % q
    unclean_rows = 0
    clean = np.zeros(B, dtype=bool)
    for x in np.flatnonzero(single):
        s = lay[x]
        e1 = int(g[sb == sb[s], x].sum())
        e2 = int(g[sa == sa[s], x].sum())
        ok("L1 punktweise", int(omega[x]) >= (q - 1) - e1 - e2)
        clean[x] = (e1 == 0 and e2 == 0)
    for r in range(N):
        s, x = sg[r], xs[r]
        if g[sb == sb[s], x].sum() + g[sa == sa[s], x].sum() > 0:
            unclean_rows += 1
    ok("L1 unsaubere Zeilen <= 4qd", unclean_rows <= 4 * q * d)
    W0 = int(omega[single].sum())
    ok("L1 Summe", W0 >= (q - 1) * int(clean.sum()))

    # ---- Paarstatistik (tau, sigma) auf einfarbigen Klassen
    nt = np.bincount(lay[single], minlength=q2)                            # n_tau
    idx = np.flatnonzero(single)
    lt = lay[idx]
    S1 = np.zeros((q2, q2), dtype=np.int64)                                # [tau, sigma]
    S2 = np.zeros((q2, q2), dtype=np.int64)
    A0 = np.zeros((q2, q2), dtype=np.int64)
    N2 = np.zeros((q2, q2), dtype=np.int64)
    N0 = np.zeros((q2, q2), dtype=np.int64)
    C2 = np.zeros((q2, q2), dtype=np.int64)
    GX = np.zeros((q2, q2), dtype=np.int64)
    for s in range(q2):
        gs = g[s, idx]
        S1[:, s] = np.bincount(lt, weights=gs, minlength=q2)
        S2[:, s] = np.bincount(lt, weights=gs * gs, minlength=q2)
        A0[:, s] = np.bincount(lt, weights=np.clip(gs - 1, 0, None), minlength=q2)
        N2[:, s] = np.bincount(lt, weights=(gs >= 2), minlength=q2)
        N0[:, s] = np.bincount(lt, weights=(gs == 0), minlength=q2)
        C2[:, s] = np.bincount(lt, weights=gs * (gs - 1) // 2, minlength=q2)
        GX[:, s] = np.bincount(lt, weights=gx[s, idx], minlength=q2)
    ntc = nt[:, None]
    VN = ntc * S2 - S1 * S1                                                # n_tau * V(tau, sigma), ganzzahlig
    ok("V >= 0", bool((VN >= 0).all()))
    sat = (ntc >= 1) & (2 * N2 > ntc)
    uns = ~sat
    # L2
    ok("L2 a0 <= 2V", bool((ntc * A0 <= 2 * VN)[uns].all()))
    ok("L2 Ecken <= 2V", bool((ntc * C2 <= 2 * VN)[uns].all()))
    # L3
    ok("L3 Nullstellen <= V/2", bool((2 * ntc * N0 <= VN)[sat].all()))
    lhs = 2 * ntc * A0.T                                                   # a0(sigma, tau) an Stelle [tau, sigma]
    rhs = 2 * ntc * (A0 + ntc - nt[None, :] - GX) - VN
    ok("L3 Symmetrie", bool((lhs >= rhs)[sat].all()))
    ok("L3 a0 > n/2", bool((2 * A0 > ntc)[sat].all()))
    Vts = np.array([[Fraction(int(VN[t, s]), int(nt[t])) if nt[t] else Fraction(0) for s in range(q2)]
                    for t in range(q2)], dtype=object)
    Vsig = Vts.sum(axis=0)                                                 # V_sigma
    Vtot = Vsig.sum()
    Dsig = sat.sum(axis=0)                                                 # D_sigma (Eingangsgrad)
    Gam0 = C2.sum(axis=0)                                                  # Gamma0_sigma
    ok("L5 D_sigma", bool((Dsig * Q <= 2 * (Gam0 + d)).all()))
    ok("Ueberlast <= Ecken", W0 <= int(Gam0.sum()))

    # ---- L4 und Hauptzaehlung, nur unter (L)
    res_main = {}
    if Lcond:
        Xsig = np.zeros(q2, dtype=np.int64)
        usum = np.zeros(q2, dtype=np.int64)
        kap_sum = np.zeros(q2, dtype=np.int64)
        store = []
        for (i, j), fid in face.items():
            m, k = mF[(i, j)], kF[(i, j)]
            e = m - 1
            Xsig += (m * e).sum(axis=1)
            ok("(L): m_F <= q", int(m.max()) <= q)
            # rho'_F
            cnt = np.zeros((Q, q2), dtype=np.int64)
            np.add.at(cnt, (fid[idx], lt), 1)
            rho = np.clip(cnt - 1, 0, None).sum(axis=1)
            ok("L4 rho' <= k_F", bool((rho <= k).all()))
            corner = (gdir[:, :, i] >= 1) & (gdir[:, :, j] >= 1)           # q2 x B
            for s in range(q2):
                tot = np.bincount(fid, weights=corner[s], minlength=Q).astype(np.int64)
                ok("L4 Ecken = m(m-1)", bool((tot == m[s] * e[s]).all()))
                cs0 = corner[s] & single
                kap = np.bincount(fid, weights=cs0, minlength=Q).astype(np.int64)
                un = cs0.copy()
                un[idx] &= uns[lt, s]
                u = np.bincount(fid, weights=un, minlength=Q).astype(np.int64)
                ok("L4 Flaechenungleichung", bool((kap <= Dsig[s] + k + u).all()))
                ok("N9 Flaechenschranke", bool((Q * (m[s] * e[s] - 2 * k - u) <= 2 * (Gam0[s] + d)).all()))
                ok("L4 kappa <= m(m-1)", bool((kap <= m[s] * e[s]).all()))
                usum[s] += u.sum()
                kap_sum[s] += kap.sum()
            store.append((m, k))
        ok("Gamma0 = Summe kappa", bool((kap_sum == Gam0).all()))
        ok("L4 Summe u <= 2 V_sigma", all(int(usum[s]) <= 2 * Vsig[s] for s in range(q2)))
        ok("L5 Gamma0 <= X", bool((Gam0 <= Xsig).all()))
        kmax = max(int(k.max()) for _, k in store)
        for ks in thresholds(q, d, Q, kmax):
            El = np.zeros(q2, dtype=np.int64)
            Xhv = np.zeros(q2, dtype=np.int64)
            for m, k in store:
                e = m - 1
                light = k <= ks
                El += (e * light[None, :]).sum(axis=1)
                Xhv += (m * e * (~light)[None, :]).sum(axis=1)
            for s in range(q2):
                t = Gam0[s] - Xhv[s] - 2 * Vsig[s]
                if t > 0:
                    ok("H Hauptzaehlung je Schicht", t * t <= 2 * (int(Dsig[s]) + ks) * int(El[s]) ** 2)
                else:
                    ok("H Hauptzaehlung je Schicht", True)
            # Schluss fuer zwei Schwellen c_max
            for cmax in sorted({int(np.median(cs)), int(cs.max())}):
                Nn = cs <= cmax
                Phi = ~Nn
                clean_N = int((clean & single & np.isin(lay, np.flatnonzero(Nn))).sum())
                W0N = int(A0[Nn, :].sum())
                ok("S (q-1)*sauber <= W0_N", (q - 1) * clean_N <= W0N)
                GamN = int(Gam0[Nn].sum())
                err = 0
                for s in np.flatnonzero(Phi):
                    for t in np.flatnonzero(Nn):
                        if sat[t, s]:
                            err += max(0, int(nt[s]) - int(nt[t])) + int(GX[t, s])
                Vpart = sum((Vts[t, s] for t in np.flatnonzero(Nn) for s in np.flatnonzero(Phi)), Fraction(0))
                ok("S W0_N <= Gamma0_N + Fehler + 2V", W0N <= GamN + err + 2 * Vpart)
                dN = int(cs[Nn].sum())
                a = 2 * comb(q, 2) * sqrt(cmax * dN / Q)
                b = comb(q, 2) * dN * sqrt(4 * d / Q + 2 * ks) + int(Xhv[Nn].sum()) + 2 * float(Vsig[Nn].sum())
                ok("S Gamma0_N <= a^2 + 2b (Gleitkomma)", GamN <= a * a + 2 * b + 1e-6)
        res_main = dict(kmax=kmax, X=int(Xsig.sum()))

    # ---- Kennzahlen
    spread = sum(Fraction(int((g[s] * g[s]).sum())) - Fraction(int(g[s].sum()) ** 2, B) for s in range(q2))
    # Klassenprojektion K' (alle Klassen gleicher Farbmenge), exakt
    key = (psi * (1 << np.arange(q2, dtype=object))[:, None]).sum(axis=0) if q2 <= 60 else None
    _, cls = np.unique(np.array([int(v) for v in key], dtype=object).astype(str), return_inverse=True)
    ncl = np.bincount(cls)
    Kp = Fraction(0)
    for s in range(q2):
        t1 = np.bincount(cls, weights=g[s]).astype(np.int64)
        t2 = int((g[s] * g[s]).sum())
        Kp += t2 - sum(Fraction(int(a) ** 2, int(m)) for a, m in zip(t1, ncl))
    ok("K' >= V", Kp >= Vtot)
    # Spur K = sum ||g_sigma||^2 - Spur(M D^+ M) (Satz N3), exakt: D y = M loesen (D = Psi^t Psi, M = Psi^t A Psi)
    Ktr = None
    if exactK:
        Dm = psi @ psi.T
        Mm = psi @ g.T
        Y = frac_solve(Dm, Mm)
        tr = sum(Fraction(int(Mm[t, s])) * Y[t][s] for t in range(q2) for s in range(q2))
        Ktr = Fraction(int((g * g).sum())) - tr
        ok("Spur K >= Spur K'", Ktr >= Kp)
    out = dict(L=Lcond, V=Vtot, Kp=Kp, K=Ktr, spread=spread, W0=W0, clean=int(clean.sum()),
               nsingle=int(single.sum()), sat=int(sat.sum()), Dmax=int(Dsig.max()), Gam0=int(Gam0.sum()),
               unclean=unclean_rows, d=d)
    out.update(res_main)
    return out


def thresholds(q, d, Q, kmax):
    return sorted({0, 1, 2, max(0, kmax // 2), kmax})


def report(name, q, rows, geo):
    n = q + 2
    B, Q = q**q, q**(q - 2)
    d = len(rows) - B
    res = [analyse(q, rows, I0, geo, thresholds, exactK=True) for I0 in combinations(range(n), 2)]
    nL = sum(r["L"] for r in res)
    rv = [float(r["V"] / r["spread"]) for r in res]
    rk = [float(r["Kp"] / r["spread"]) for r in res]
    rK = [float(r["K"] / r["spread"]) for r in res]
    rw = [r["W0"] / ((q - 1) * B) for r in res]
    vq = [float(r["V"]) / (q * B) for r in res]
    km = [r["kmax"] for r in res if r["L"]]
    print(f"{name}: N={len(rows)} d/Q={d / Q:.2f}; Ankerpaare {len(res)}, davon (L): {nL}; "
          f"V/Streuung {min(rv):.3f}/{sum(rv) / len(rv):.3f}/{max(rv):.3f}; "
          f"Spur K'/Streuung {min(rk):.3f}/{sum(rk) / len(rk):.3f}/{max(rk):.3f}; "
          f"Spur K/Streuung {min(rK):.3f}/{sum(rK) / len(rK):.3f}/{max(rK):.3f}; "
          f"V/(qB) {min(vq):.3f}/{sum(vq) / len(vq):.3f}/{max(vq):.3f}; "
          f"W0/((q-1)B) {min(rw):.3f}..{max(rw):.3f}; "
          f"gesaettigte Paare {min(r['sat'] for r in res)}..{max(r['sat'] for r in res)} von {q**4}; "
          f"max k_F {('%d..%d' % (min(km), max(km))) if km else '-'}")
    return res


GF4 = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]


def netz(q, simple=False):
    """Netzrueckzug S_W (Satz N6) ueber F_q, q in {3, 4, 5}: q Parallelenscharen lam_i von AG(2, q),
    Lambda0(x) = sum x_i lam_i, W gierig gewaehlt, bis das duale Array die Staerke 2 hat.
    simple = True: alle Netzpunkte einer Farbe liegen auf einer Geraden der fehlenden Schar; dann gilt (L)."""
    if q == 4:
        add = lambda u, v: u ^ v
        mul = lambda u, v: GF4[u][v]
    else:
        add = lambda u, v: (u + v) % q
        mul = lambda u, v: (u * v) % q
    neg = lambda u: next(v for v in range(q) if add(u, v) == 0)
    lam = [(1, 0), (0, 1)] + [(1, c) for c in range(1, q - 1)]
    miss = (1, q - 1)
    det = lambda l, a: add(mul(l[0], a[1]), neg(mul(l[1], a[0])))
    cand = list(product(range(q), repeat=4))

    def dual(wv):
        return tuple(det(lam[i], wv[:2]) for i in range(q)) + (wv[2], wv[3])

    def cells(wv):
        r = dual(wv)
        return {(i, j, r[i], r[j]) for i, j in combinations(range(q + 2), 2)}
    cs = {wv: cells(wv) for wv in cand}
    need = set().union(*cs.values())
    W, line = [], {}
    while need:
        allowed = [t for t in cand if not simple or line.get(t[2:], det(miss, t[:2])) == det(miss, t[:2])]
        wv = max(allowed, key=lambda t: (len(cs[t] & need), tuple(-u for u in t)))
        assert cs[wv] & need
        W.append(wv)
        line[wv[2:]] = det(miss, wv[:2])
        need -= cs[wv]
    Wset = set(W)
    rows = []
    for x in product(range(q), repeat=q):
        a0 = a1 = 0
        for i in range(q):
            a0 = add(a0, mul(x[i], lam[i][0]))
            a1 = add(a1, mul(x[i], lam[i][1]))
        for s1 in range(q):
            for s2 in range(q):
                if (a0, a1, s1, s2) in Wset:
                    rows.append(x + (s1, s2))
    return sorted(rows), len(W)


def greedy_simple(q, gen, cols=None):
    """Menge, die alle 2-Flaechen von [q]^(q+2) trifft, gierig: je ungetroffener Flaeche eine zufaellige Zeile,
    die zu keiner bisherigen Zeile Abstand 1 mit Unterschied in einer Spalte aus cols hat.
    cols = alle Spalten: geradeneinfach. cols = alte Spalten: (L) fuer das Ankerpaar (q, q+1).
    None, falls eine Flaeche so nicht zu treffen ist."""
    n = q + 2
    cols = range(n) if cols is None else cols
    rows = set()
    for p in combinations(range(n), 2):
        rest = [i for i in range(n) if i not in p]
        hit = {tuple(r[i] for i in rest) for r in rows}
        for fix in product(range(q), repeat=q):
            if fix in hit:
                continue
            cand = []
            for u in range(q):
                for v in range(q):
                    r = [0] * n
                    for i, t in zip(rest, fix):
                        r[i] = t
                    r[p[0]], r[p[1]] = u, v
                    r = tuple(r)
                    if not any(r[:i] + (t,) + r[i + 1:] in rows for i in cols for t in range(q) if t != r[i]):
                        cand.append(r)
            if not cand:
                return None
            r = cand[next(gen) % len(cand)]
            rows.add(r)
            hit.add(fix)
    return sorted(rows)


def lcg(seed):
    state = seed
    while True:
        state = (state * 6364136223846793005 + 1442695040888963407) % (1 << 64)
        yield state >> 33


def main():
    geos = {q: geometry(q) for q in (3, 4, 5)}
    print("== Teil A: vorhandene Arrays, alle Ankerpaare (min/Mittel/max ueber die Ankerpaare)")
    keep = {}
    for q, path in INPUTS:
        rows = load(q, path)
        keep[path.name] = (q, rows, report(path.name, q, rows, geos[q]))

    print("== Teil B: CA(4250; 5, 7, 5) je Ankerpaar")
    q, rows, res = keep["CA_4250_5_7_5.txt"]
    B = q**q
    for I0, r in zip(combinations(range(q + 2), 2), res):
        print(f"Anker {I0}: (L)={'ja' if r['L'] else 'nein'} V={float(r['V']):.1f} K'={float(r['Kp']):.1f} "
              f"K={float(r['K']):.1f} Streuung={float(r['spread']):.1f} V/(qB)={float(r['V']) / (q * B):.4f} "
              f"gesaettigt={r['sat']} max D={r['Dmax']} max k_F={r.get('kmax', '-')} "
              f"sauber={r['clean']}/{r['nsingle']} W0={r['W0']} Gamma0={r['Gam0']}")

    print("== Teil C: Netzrueckzuege (Satz N6), Anker (q, q+1); mit (L): Farben je auf einer Geraden der fehlenden Schar")
    for q, simple in ((3, False), (5, False), (3, True), (4, True), (5, True)):
        rows, nW = netz(q, simple)
        r = analyse(q, rows, (q, q + 1), geos[q], thresholds, exactK=True)
        assert r["L"] == simple or not simple
        print(f"q={q}{' mit (L)' if simple else ''}: |W|={nW} N={len(rows)} d/Q={nW - q * q}; "
              f"(L)={'ja' if r['L'] else 'nein'} V={float(r['V']):.1f} K'={float(r['Kp']):.1f} K={float(r['K']):.1f} "
              f"Streuung={float(r['spread']):.1f} einfarbig={r['nsingle']} gesaettigt={r['sat']} max D={r['Dmax']} "
              f"max k_F={r.get('kmax', '-')} W0={r['W0']} Gamma0={r['Gam0']}")
        if q <= 4:
            report(f"Netzrueckzug q={q}{' mit (L)' if simple else ''}, alle Ankerpaare", q, rows, geos[q])

    print("== Teil D: Zufallsproben (blockierende Obermengen, fester Seed), alle Ankerpaare")
    gen = lcg(20261223)
    for q, base, extra, reps in ((3, "CA_33_3_5_3_s1.txt", (1, 3, 8, 20), 6), (4, "CA_380_4_6_4_s1.txt", (5, 40), 2)):
        rows0 = keep[base][1]
        n = q + 2
        cnt = 0
        for ex in extra:
            for _ in range(reps):
                rs = set(rows0)
                while len(rs) < len(rows0) + ex:
                    rs.add(tuple(next(gen) % q for _ in range(n)))
                rr = sorted(rs)
                for I0 in combinations(range(n), 2):
                    analyse(q, rr, I0, geos[q], thresholds)
                    cnt += 1
        print(f"q={q}: {cnt} Paare (Array, Ankerpaar) aus {base} plus {extra} Zufallszeilen, alle Kontrollen bestanden")
    # gierig gebaute geradeneinfache Mengen: (L) gilt fuer jedes Ankerpaar
    q, reps = 3, 12
    n = q + 2
    sizes, tries = [], 0
    while len(sizes) < reps:
        tries += 1
        assert tries <= 2000
        rr = greedy_simple(q, gen)
        if rr is None:
            continue
        sizes.append(len(rr))
        for I0 in combinations(range(n), 2):
            assert analyse(q, rr, I0, geos[q], thresholds)["L"]
    print(f"q={q}: {reps} gierig gebaute geradeneinfache Arrays (N = {sorted(sizes)}; {tries} Versuche), "
          f"je {comb(n, 2)} Ankerpaare, alle mit (L); alle Kontrollen bestanden")
    print("== Teil E: Zahlen zu Satz N10 (rational)")
    for q in (64, 256, 1024, 4096, 10**4, 10**6):
        for C in (1, 2, 4, 8):
            if q < 64 * C * C:
                continue
            kappa = Fraction(q, 4 * C)
            ks = Fraction(q * q, 32 * C * C)
            # rechte Seite der Schlussungleichung, geteilt durch B; Wurzel nach oben abgeschaetzt
            root = Fraction(isqrt(int((4 * C + 2 * ks) * 10**12)) + 1, 10**6)
            rhs = ((q - 1) * (1 - Fraction((4 * q + 2) * C, q * q) - C / kappa) - kappa * C - C * root
                   - 3 * C - 2 * C * C / kappa)
            assert rhs >= Fraction(q, 4), (q, C)
            print(f"q={q} C={C}: rechte Seite / (qB) >= {float(rhs / q):.4f} >= 1/4")
    print("== Kontrollen (Anzahl ausgewerteter Bedingungen)")
    for k in sorted(CHECKS):
        print(f"{k}: {CHECKS[k]}")


if __name__ == "__main__":
    main()
