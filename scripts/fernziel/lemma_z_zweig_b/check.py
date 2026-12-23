"""Lemma Z, Zweig (b) der Dichotomie N10. Exakte Kontrollen zu LEMMA_Z_ZWEIG_B_FABLE.md.

Teil A  je Array und Ankerpaar mit (L), alles in ganzen Zahlen:
  Z1  k_F = sum_sigma e_F(sigma) = delta-Masse von F = |S n Viererschnitt| - q^2 (aus den rohen Zeilen gezaehlt).
  Z3  sum_{i,L} e_i(L)^2 = q D0 + D1;  sum_F k_F^2 = C(q,2) D0 + (q-1) D1 + D2 (D2 direkt gezaehlt);
      je Richtungspaar  sum_F k_F^2 <= q * min(sum_{L in i} e^2, sum_{L in j} e^2).
  Z5  Loecher ueber einfarbigen Punkten x:  #{sigma : (x, sigma) hat Abstand >= 2 zu S}
      = omega_c(x) - (q-1) - delta-Masse der Nachbarn von x + eps(x); fuer saubere Punkte ist eps = 0, omega_c = omega.
  Z4  gekappte Zaehlung fuer mehrere Schwellen k*:  (g-1)_+ <= c_l + min(c_h, g-1) an jedem einfarbigen Punkt;
      Omega_sigma <= Gamma_light_sigma + Xi_sigma;  D_sigma <= 2 (Omega_sigma + d) / Q;
      kappa_F(sigma) <= min(e(e+1), D_sigma + k_F + u_F(sigma));  sum_F u_F(sigma) <= 2 V_sigma;
      (Omega_sigma - Xi_sigma - 2 V_sigma)_+^2 <= 2 (D_sigma + k*) (sum ueber leichte Flaechen von e)^2;
      Xi <= X^hv  und  Xi <= Ueberlast der einfarbigen Punkte in schweren Flaechen.
Teil B  Scheibenueberlagerung (Satz Z2) fuer jede Scheibe und zwei Permutationen pi (dazu Teil A auf S+):
      S+ blockiert, (L) bleibt, |S+| <= |S| + Q, ausgelassene Woerter <= u-unsaubere Woerter der Scheibe,
      sum_{F in Scheibe} sum_k m+_F(sigma_k) >= C(q-2,2) |G|,  Cauchy-Schranke fuer die Ecken X_Lambda.
Teil C  Schlussrechnung von Satz Z2 rational fuer Stichproben (q, C) mit q >= 64 (C+1)^2.
Zufall nur in Teil B (gierig ausgeduennte Mengen der Klasse (L), fester Seed). Keine Suche nach Tabellenarrays.
"""
import sys
from fractions import Fraction
from itertools import combinations
from math import comb
from pathlib import Path

import numpy as np

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
FZ = ROOT / "scripts" / "fernziel"
MOD = FZ / "kriterium_b_naben/modelle"
INPUTS = [
    ("CA(33;3,5,3)", 3, MOD / "CA_33_3_5_3_s1.txt"),
    ("CA(34;3,5,3)", 3, MOD / "CA_34_3_5_3_s1.txt"),
    ("CA(35;3,5,3)", 3, FZ / "streifen_reparatur_dot/CA35.txt"),
    ("CA(36;3,5,3)", 3, MOD / "CA_36_3_5_3_s1.txt"),
    ("CA(40;3,5,3)", 3, MOD / "CA_40_3_5_3_s1.txt"),
    ("CA(45;3,5,3)+", 3, FZ / "streifen_reparatur_dot/CA45-plus.txt"),
    ("CA(45;3,5,3)-", 3, FZ / "streifen_reparatur_dot/CA45-minus.txt"),
    ("CA(380;4,6,4)", 4, MOD / "CA_380_4_6_4_s1.txt"),
    ("CA(420;4,6,4)", 4, MOD / "CA_420_4_6_4_s1.txt"),
    ("CA(4250;5,7,5)", 5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
]
SEED = 20261223
CHECKS = {}


def THR(q):
    return sorted({q * q // 32, q * q // 8, 1, q, 2 * q, q * (q - 1) - 1})


def ok(name, cond):
    CHECKS[name] = CHECKS.get(name, 0) + 1
    if not cond:
        raise AssertionError(name)


def load(path):
    return sorted({tuple(map(int, line.split())) for line in path.read_text().splitlines() if line.strip()})


GEO = {}


def geometry(q):
    if q in GEO:
        return GEO[q]
    B = q**q
    digits = np.array(np.unravel_index(np.arange(B), (q,) * q)).T
    w = q ** np.arange(q - 1, -1, -1)
    nb = np.zeros((B, q, q - 1), dtype=np.int64)
    line = np.zeros((q, B), dtype=np.int64)
    for i in range(q):
        for t in range(1, q):
            d2 = digits.copy()
            d2[:, i] = (d2[:, i] + t) % q
            nb[:, i, t - 1] = d2 @ w
        d2 = digits.copy()
        d2[:, i] = 0
        _, line[i] = np.unique(d2 @ w, return_inverse=True)
    face = {}
    for i, j in combinations(range(q), 2):
        d2 = digits.copy()
        d2[:, i] = 0
        d2[:, j] = 0
        _, face[(i, j)] = np.unique(d2 @ w, return_inverse=True)
    GEO[q] = (B, digits, w, nb, line, face)
    return GEO[q]


def layers(q, rows, I0):
    """psi[sigma, x] aus den Zeilen; sigma = u * q + v."""
    B, digits, w, nb, line, face = geometry(q)
    R = np.array(rows, dtype=np.int64)
    old = [c for c in range(q + 2) if c not in I0]
    psi = np.zeros((q * q, B), dtype=np.int64)
    psi[R[:, I0[0]] * q + R[:, I0[1]], R[:, old] @ w] = 1
    return psi, old


def has_L(q, psi):
    nb = geometry(q)[3]
    return bool((psi[:, nb].sum(axis=(2, 3))[psi == 1] == 0).all())


def blocks(q, rows):
    R = np.array(rows, dtype=np.int64)
    n = q + 2
    for a, b in combinations(range(n), 2):
        keep = [c for c in range(n) if c not in (a, b)]
        key = R[:, keep] @ (q ** np.arange(q - 1, -1, -1))
        if len(np.unique(key)) != q**q:
            return False
    return True


def face_tables(q, psi):
    B, digits, w, nb, line, face = geometry(q)
    Q = q ** (q - 2)
    mF = {}
    for p, fid in face.items():
        m = np.zeros((q * q, Q), dtype=np.int64)
        for s in range(q * q):
            m[s] = np.bincount(fid, weights=psi[s], minlength=Q).astype(np.int64)
        mF[p] = m
    return mF


def teil_a(name, q, rows, I0, thresholds):
    B, digits, w, nb, line, face = geometry(q)
    Q, q2, N = q ** (q - 2), q * q, len(rows)
    d = N - B
    psi, old = layers(q, rows, I0)
    c = psi.sum(axis=0)
    ok("A: jede Ankerflaeche getroffen", int(c.min()) >= 1)
    delta = c - 1
    single = c == 1
    lay = np.where(single, psi.argmax(axis=0), -1)
    gdir = psi[:, nb].sum(axis=3)                      # q2 x B x q, unter (L) in {0, 1}
    g = gdir.sum(axis=2)
    ok("A: (L) gibt hoechstens einen Schichtpunkt je Gerade", int(gdir.max()) <= 1)
    mF = face_tables(q, psi)

    # ---- Z1
    R = np.array(rows, dtype=np.int64)
    kF = {}
    for (i, j), fid in face.items():
        e = mF[(i, j)] - 1
        ok("Z1: m_F(sigma) >= 1", int(e.min()) >= 0)
        kF[(i, j)] = e.sum(axis=0)
        ok("Z1: k_F = delta-Masse", np.array_equal(kF[(i, j)], np.bincount(fid, weights=delta, minlength=Q).astype(np.int64)))
        rest = [old[t] for t in range(q) if t not in (i, j)]
        cnt = np.unique(R[:, rest] @ (q ** np.arange(q - 3, -1, -1)), return_counts=True)[1] if q > 2 else None
        ok("Z1: k_F = |Viererschnitt| - q^2 (roh)", sorted(cnt - q2) == sorted(kF[(i, j)].tolist()))
        ok("Z1: sum_F k_F = d", int(kF[(i, j)].sum()) == d)

    # ---- Z3
    D0 = int((delta * delta).sum())
    D1 = int((delta * delta[nb].sum(axis=(1, 2))).sum())
    D2 = 0
    for i, j in combinations(range(q), 2):
        D2 += int((delta * delta[nb[nb[:, i, :], j, :]].sum(axis=(1, 2))).sum())
    e2 = []
    for i in range(q):
        eL = np.bincount(line[i], weights=delta, minlength=B // q).astype(np.int64)
        ok("Z3: Wuerfelueberschuss sum_L e_i(L) = d", int(eL.sum()) == d)
        e2.append(int((eL * eL).sum()))
    ok("Z3: sum e_i(L)^2 = q D0 + D1", sum(e2) == q * D0 + D1)
    sk2 = 0
    for (i, j) in face:
        s = int((kF[(i, j)] ** 2).sum())
        sk2 += s
        ok("Z3: sum_F k_F^2 <= q min(...)", s <= q * min(e2[i], e2[j]))
    ok("Z3: sum_F k_F^2 = C(q,2) D0 + (q-1) D1 + D2", sk2 == comb(q, 2) * D0 + (q - 1) * D1 + D2)
    ok("Z3: sum_F k_F^2 <= C(q,2) (q D0 + D1)", sk2 <= comb(q, 2) * (q * D0 + D1))

    # ---- Saettigung, Varianz
    over = np.maximum(g - 1, 0)
    n_tau = np.array([int((lay == t).sum()) for t in range(q2)])
    sat = np.zeros((q2, q2), dtype=bool)               # sat[tau, sigma]
    Vnum = [[Fraction(0)] * q2 for _ in range(q2)]
    for t in range(q2):
        pts = lay == t
        if n_tau[t] == 0:
            continue
        gt = g[:, pts]
        sat[t] = 2 * (gt >= 2).sum(axis=1) > n_tau[t]
        s1 = gt.sum(axis=1)
        s2 = (gt * gt).sum(axis=1)
        for s in range(q2):
            Vnum[t][s] = Fraction(int(n_tau[t] * s2[s] - s1[s] * s1[s]), int(n_tau[t]))
    Vs = [sum(Vnum[t][s] for t in range(q2)) for s in range(q2)]
    D = sat.sum(axis=0)
    Omega = (over * single[None, :]).sum(axis=1)
    for s in range(q2):
        ok("Z4: D_sigma <= 2 (Omega_sigma + d) / Q", D[s] * Q <= 2 * (int(Omega[s]) + d))

    # ---- Ecken je Flaeche
    corner = {}
    kap, uF = {}, {}
    unsat_pt = np.zeros((q2, B), dtype=np.int64)       # x einfarbig, (lay(x), sigma) ungesaettigt
    for s in range(q2):
        unsat_pt[s, single] = ~sat[lay[single], s]
    for (i, j), fid in face.items():
        cm = gdir[:, :, i] * gdir[:, :, j]             # q2 x B
        corner[(i, j)] = cm
        kap[(i, j)] = np.zeros((q2, Q), dtype=np.int64)
        uF[(i, j)] = np.zeros((q2, Q), dtype=np.int64)
        for s in range(q2):
            ok("Z4: Ecken = m(m-1)", np.array_equal(np.bincount(fid, weights=cm[s], minlength=Q).astype(np.int64),
                                                    mF[(i, j)][s] * (mF[(i, j)][s] - 1)))
            kap[(i, j)][s] = np.bincount(fid, weights=cm[s] * single, minlength=Q)
            uF[(i, j)][s] = np.bincount(fid, weights=cm[s] * unsat_pt[s], minlength=Q)
    for s in range(q2):
        ok("Z4: sum_F u_F(sigma) <= 2 V_sigma", sum(int(uF[p][s].sum()) for p in face) <= 2 * Vs[s])
        for p in face:
            e = mF[p][s] - 1
            ok("Z4: kappa_F <= min(e(e+1), D + k_F + u_F)",
               bool((kap[p][s] <= np.minimum(e * (e + 1), D[s] + kF[p] + uF[p][s])).all()))
    # ---- Z5: Loecher ueber sauberen einfarbigen Punkten
    cube = psi.reshape(q, q, B)
    ucol, vcol = cube.sum(axis=1), cube.sum(axis=0)
    unb, vnb = ucol[:, nb].sum(axis=(2, 3)), vcol[:, nb].sum(axis=(2, 3))
    xs1 = np.flatnonzero(single)
    clean = np.zeros(B, dtype=bool)
    clean[xs1] = (unb[lay[xs1] // q, xs1] == 0) & (vnb[lay[xs1] % q, xs1] == 0)
    free = (np.repeat(ucol, q, axis=0) == 0) & (np.tile(vcol, (q, 1)) == 0) & (g == 0)
    holes = free.sum(axis=0)
    omega = over.sum(axis=0)
    nbdelta = delta[nb].sum(axis=(1, 2))
    sa, sb = np.arange(q2) // q, np.arange(q2) % q
    compat = (sa[:, None] != (lay // q)[None, :]) & (sb[:, None] != (lay % q)[None, :]) & single[None, :]
    share = ~compat & single[None, :]
    om_c = (over * compat).sum(axis=0)
    eps = (g * share).sum(axis=0)
    ok("Z5: Loecher = omega_c - (q-1) - delta-Masse der Nachbarn + eps (alle einfarbigen Punkte)",
       np.array_equal(holes[single], (om_c - (q - 1) - nbdelta + eps)[single]))
    ok("Z5: sauber heisst eps = 0 und omega_c = omega", bool((eps[clean] == 0).all()) and np.array_equal(om_c[clean], omega[clean]))
    ok("Z5: omega >= q - 1 an sauberen einfarbigen Punkten", bool((omega[clean] >= q - 1).all()))
    V = sum(Vs)
    Xtot = sum(int((mF[p] * (mF[p] - 1)).sum()) for p in face)
    out = dict(d=d, V=V, D0=D0, D1=D1, D2=D2, sk2=sk2, X=Xtot, thr={}, holes=int(holes[single].sum()), mono=int(single.sum()), clean=int(clean.sum()))
    for ks in thresholds:
        ch = np.zeros((q2, B), dtype=np.int64)
        cl = np.zeros((q2, B), dtype=np.int64)
        Xhv = 0
        elight = np.zeros(q2, dtype=np.int64)
        inheavy = np.zeros(B, dtype=bool)
        Kh = 0
        for p, fid in face.items():
            heavy = kF[p] > ks
            hx = heavy[fid]
            ch += corner[p] * hx[None, :]
            cl += corner[p] * (~hx)[None, :]
            e = mF[p] - 1
            Xhv += int((e * (e + 1))[:, heavy].sum())
            elight += e[:, ~heavy].sum(axis=1)
            inheavy |= hx
            Kh += int(kF[p][heavy].sum())
        ok("Z4: Ecken = c_l + c_h = C(g,2)", np.array_equal(ch + cl, g * (g - 1) // 2))
        capped = np.minimum(ch, over)
        ok("Z4: (g-1)_+ <= c_l + min(c_h, g-1)", bool((over <= cl + capped).all()))
        Xi_s = (capped * single[None, :]).sum(axis=1)
        Gl_s = (cl * single[None, :]).sum(axis=1)
        for s in range(q2):
            ok("Z4: Omega <= Gamma_light + Xi", int(Omega[s]) <= int(Gl_s[s]) + int(Xi_s[s]))
            lhs = max(Fraction(int(Omega[s] - Xi_s[s])) - 2 * Vs[s], 0)
            ok("Z4: Hauptzaehlung gekappt", lhs * lhs <= 2 * (int(D[s]) + ks) * int(elight[s]) ** 2)
        Xi = int(Xi_s.sum())
        ok("Z4: Xi <= X^hv", Xi <= Xhv)
        ok("Z4: Xi <= Ueberlast in schweren Flaechen", Xi <= int((over * (single & inheavy)[None, :]).sum()))
        ok("Z4: X^hv <= q * sum_{schwer} k_F", Xhv <= q * Kh)
        out["thr"][ks] = (Xhv, Xi, Kh)
    out["W"] = int((over * single[None, :]).sum())
    return out


# ------------------------------------------------------------------ Teil B

def thin_latin(q, seed):
    """Klasse (L): {x : x_0 + ... + x_q = 0 mod q}, gierig ausgeduennt, solange alle 2-Flaechen getroffen bleiben."""
    rng = np.random.default_rng(seed)
    n = q + 2
    pts = np.array(np.unravel_index(np.arange(q ** (q + 1)), (q,) * (q + 1))).T
    last = (-pts[:, :q].sum(axis=1) - pts[:, q]) % q
    rows = np.column_stack([pts[:, :q], last, pts[:, q]])          # Spalte q: Summenspalte, Spalte q+1 frei
    wts = q ** np.arange(q - 1, -1, -1)
    pairs = list(combinations(range(n), 2))
    keys = np.stack([rows[:, [c for c in range(n) if c not in p]] @ wts for p in pairs], axis=1)
    cnt = np.zeros((len(pairs), q**q), dtype=np.int64)
    for t in range(len(pairs)):
        cnt[t] = np.bincount(keys[:, t], minlength=q**q)
    alive = np.ones(len(rows), dtype=bool)
    ar = np.arange(len(pairs))
    for r in rng.permutation(len(rows)):
        if (cnt[ar, keys[r]] >= 2).all():
            cnt[ar, keys[r]] -= 1
            alive[r] = False
    return sorted(map(tuple, rows[alive].tolist()))


def teil_b(name, q, rows, I0, report):
    B, digits, w, nb, line, face = geometry(q)
    Q, q2 = q ** (q - 2), q * q
    psi, old = layers(q, rows, I0)
    N = int(psi.sum())
    c = psi.sum(axis=0)
    first = psi.argmax(axis=0)                         # gewaehlte Farbe: kleinste
    a_of = first // q
    ucol = psi.reshape(q, q, B).sum(axis=1)            # ucol[a, x] = Zahl der Farben (a, .) ueber x
    unb = ucol[:, nb].sum(axis=(2, 3))                 # Nachbarn mit u-Anker a
    u_unsauber = unb[a_of, np.arange(B)] > 0
    ok("Z2: u-unsaubere Woerter <= 2qd", int(u_unsauber.sum()) <= 2 * q * (N - B))
    nface = comb(q - 2, 2)
    best = None
    for (i0, j0) in combinations(range(q), 2):
        inner = [p for p in face if i0 not in p and j0 not in p]
        for a0 in range(q):
            for b0 in range(q):
                lam = np.flatnonzero((digits[:, i0] == a0) & (digits[:, j0] == b0))
                u = int(u_unsauber[lam].sum())
                for pi_shift in (0, 1):
                    pi = (np.arange(q) + pi_shift) % q
                    psi2 = psi.copy()
                    added = skipped = 0
                    G = []
                    for x in lam:
                        s = int(a_of[x] * q + pi[a_of[x]])
                        if psi2[s, nb[x]].sum() > 0:
                            skipped += 1
                            continue
                        if psi2[s, x] == 0:
                            psi2[s, x] = 1
                            added += 1
                        G.append(x)
                    ok("Z2: (L) bleibt erhalten", has_L(q, psi2))
                    ok("Z2: S+ enthaelt S", bool((psi2 >= psi).all()))
                    ok("Z2: |S+| <= |S| + Q", int(psi2.sum()) == N + added and added <= Q)
                    ok("Z2: ausgelassen <= u-unsauber", skipped <= u)
                    ok("Z2: |G| >= Q - u", len(G) >= Q - u)
                    stack = [k * q + int(pi[k]) for k in range(q)]
                    summ = X_lam = 0
                    kmin = None
                    delta2 = psi2.sum(axis=0) - 1
                    for p in inner:
                        fid = face[p]
                        fl = np.unique(fid[lam])
                        for s in stack:
                            m = np.bincount(fid, weights=psi2[s], minlength=Q).astype(np.int64)[fl]
                            summ += int(m.sum())
                            X_lam += int((m * (m - 1)).sum())
                        kf = np.bincount(fid, weights=delta2, minlength=Q).astype(np.int64)[fl]
                        kmin = int(kf.min()) if kmin is None else min(kmin, int(kf.min()))
                    ok("Z2: sum m+ >= C(q-2,2) |G|", summ >= nface * len(G))
                    if nface:
                        ok("Z2: Cauchy-Schranke X_Lambda", X_lam * Q >= nface * (Q - u) * (q * (Q - u) - Q))
                    c2 = delta2 + 1
                    om = int(np.maximum(psi2[:, nb[lam]].sum(axis=(2, 3)) - 1, 0).sum())    # Ueberlast aller Scheibenwoerter
                    inner_nb = np.isin(nb[lam], lam)
                    rows_near = int((c2[nb[lam]] * inner_nb).sum()) + int((c2[nb[lam]] * ~inner_nb).sum())
                    ok("Z2: Ueberlast der Scheibe <= Zeilen ueber Nachbarn", om <= rows_near)
                    ok("Z2: Zeilen ueber Nachbarn = (q-2)(q-1) c(Lambda) + c(Rand)",
                       int((c2[nb[lam]] * inner_nb).sum()) == (q - 2) * (q - 1) * int(c2[lam].sum()))
                    key = (u, -X_lam)
                    if report and (best is None or key < best[0]):
                        best = (key, (i0, j0, a0, b0, pi_shift), added, skipped, u, X_lam, kmin, psi2, om)
    if not report:
        return None
    _, slab, added, skipped, u, X_lam, kmin, psi2, om = best
    # volle Kennzahlen vor und nach der Ueberlagerung fuer die beste Scheibe
    res = {}
    for tag, P in (("vor", psi), ("nach", psi2)):
        delta = P.sum(axis=0) - 1
        mF = face_tables(q, P)
        X = sum(int((mF[p] * (mF[p] - 1)).sum()) for p in face)
        D2 = 0
        for i, j in combinations(range(q), 2):
            D2 += int((delta * delta[nb[nb[:, i, :], j, :]].sum(axis=(1, 2))).sum())
        g = P[:, nb].sum(axis=(2, 3))
        single = delta == 0
        W = int((np.maximum(g - 1, 0) * single[None, :]).sum())
        res[tag] = (int(P.sum()), X, D2, W)
    # S+ als Zeilenmenge zurueckbauen und Blockieren direkt pruefen
    ss, xx = np.nonzero(psi2)
    full = np.zeros((len(ss), q + 2), dtype=np.int64)
    full[:, old] = digits[xx]
    full[:, I0[0]] = ss // q
    full[:, I0[1]] = ss % q
    plus = sorted(map(tuple, full.tolist()))
    ok("Z2: S+ blockiert (direkt)", blocks(q, plus))
    ks = q * (q - 1) - 1
    cap = {"vor": teil_a(name, q, rows, I0, [ks])["thr"][ks], "nach": teil_a(name + "+", q, plus, I0, THR(q))["thr"][ks]}
    return slab, added, skipped, u, X_lam, kmin, res, cap, om


def teil_c():
    lines = []
    for C in (1, 2, 4, 8):
        for q in (64 * (C + 1) ** 2, 4096, 10**4, 10**6):
            if q < 64 * (C + 1) ** 2:
                continue
            u = Fraction(6 * C, q)                      # u / Q
            kstar = Fraction(q * q, 32 * (C + 1) ** 2)
            lhs = comb(q - 2, 2) * ((1 - u) * (q * (1 - u) - 1) - kstar / q)     # X^hv(S+) / Q, untere Schranke
            rhs = Fraction(q**3, 16)                                              # q B / 16 / Q
            ok("C: X^hv(S+) >= qB/16", lhs >= rhs)
            d2 = (1 - Fraction(2 * (6 * C + 1), q)) * comb(q - 2, 2) * (q - 1) ** 2   # D2(S+) / Q
            ok("C: D2/q^2 > B/(600 (C+1)^2)", d2 / q**2 > Fraction(q * q, 600 * (C + 1) ** 2))
            om = 2 + Fraction(4 * C, q * q)                                            # Ueberlast der Scheibe / B
            ok("C: Ueberlast der Scheibe < qB/16", om < Fraction(q, 16))
            lines.append(f"  C = {C}, q = {q}: X^hv(S+)/(qB) >= {float(lhs / q**3):.4f}, D2(S+)/(q^2 B) >= {float(d2 / q**4):.4f}, "
                         f"Ueberlast der Scheibe/(qB) <= {float(om / q):.6f}")
    return lines


def main():
    print("Lemma Z, Zweig (b): Kontrollen zu LEMMA_Z_ZWEIG_B_FABLE.md")
    print(f"Python {sys.version.split()[0]}, NumPy {np.__version__}, Seed {SEED}")
    data = [(name, q, load(path)) for name, q, path in INPUTS]
    for q, seeds in ((4, (0, 1)), (5, (0,))):
        for sd in seeds:
            rows = thin_latin(q, SEED + 100 * q + sd)
            ok("Eingabe: ausgeduennte Menge blockiert", blocks(q, rows))
            data.append((f"L-duenn(q={q},s={sd},N={len(rows)})", q, rows))

    print("\nTeil A. Je Array: Ankerpaare mit (L); Kennzahlen als min / max ueber diese Ankerpaare.")
    print("  Schwellen k* aus {q^2/32, q^2/8, 1, q, 2q, q(q-1)-1} (abgerundet); Xhv/X und Xi/W je Schwelle (W = Ueberlast einfarbiger Punkte)")
    Lpairs = {}
    for name, q, rows in data:
        n = q + 2
        ok("Eingabe: Array blockiert", blocks(q, rows))
        thresholds = THR(q)
        res = []
        for I0 in combinations(range(n), 2):
            psi, _ = layers(q, rows, I0)
            if has_L(q, psi):
                res.append((I0, teil_a(name, q, rows, I0, thresholds)))
        Lpairs[name] = [I0 for I0, _ in res]
        if not res:
            print(f"  {name}: kein Ankerpaar mit (L)")
            continue
        B, Q = q**q, q ** (q - 2)
        d = res[0][1]["d"]
        print(f"  {name}: d/Q = {d / Q:.3f}, Ankerpaare mit (L): {len(res)} von {comb(n, 2)}")
        f = lambda xs: f"{min(xs):.3f} / {max(xs):.3f}"
        print(f"    (qD0+D1)/B: {f([(q * r['D0'] + r['D1']) / B for _, r in res])};  "
              f"sum k_F^2/(q^2 B): {f([r['sk2'] / (q * q * B) for _, r in res])};  "
              f"V/(qB): {f([float(r['V']) / (q * B) for _, r in res])};  "
              f"Loecher je einfarbigem Punkt: {f([r['holes'] / r['mono'] if r['mono'] else 0.0 for _, r in res])};  "
              f"saubere einfarbige Punkte / B: {f([r['clean'] / B for _, r in res])}")
        for ks in thresholds:
            xs = [r["thr"][ks][0] / r["X"] if r["X"] else 0.0 for _, r in res]
            ys = [r["thr"][ks][1] / r["W"] if r["W"] else 0.0 for _, r in res]
            zs = [r["thr"][ks][2] / (comb(q, 2) * d) if d else 0.0 for _, r in res]
            print(f"    k* = {ks}: Xhv/X {f(xs)};  Xi/W {f(ys)};  Anteil des Ueberschusses in schweren Schnitten {f(zs)}")

    print("\nTeil B. Scheibenueberlagerung. Alle Scheiben und pi = id, pi = Verschiebung um 1; Bericht fuer die Scheibe")
    print("  mit kleinstem u (dann groesstem X_Lambda). X = Ecken, D2, W = Ueberlast einfarbiger Punkte, vor -> nach.")
    for name, q, rows in data:
        if q < 4 or not Lpairs[name]:
            continue
        B, Q = q**q, q ** (q - 2)
        nfaces = comb(q - 2, 2) * q ** (q - 4) if q >= 4 else 0
        for idx, I0 in enumerate(Lpairs[name]):
            out = teil_b(name, q, rows, I0, report=(idx == 0 or idx == len(Lpairs[name]) - 1))
            if out is None:
                continue
            slab, added, skipped, u, X_lam, kmin, res, cap, om = out
            (N0, X0, D20, W0), (N1, X1, D21, W1) = res["vor"], res["nach"]
            print(f"  {name}, Anker {I0}, Scheibe (i0, j0, a0, b0, pi) = {slab}: +{added} Zeilen (Q = {Q}), "
                  f"ausgelassen {skipped}, u = {u}")
            print(f"    Flaechen in der Scheibe: {nfaces}, X_Lambda = {X_lam} (voll: {nfaces * q * q * (q - 1)}), "
                  f"kleinstes k_F dort: {kmin}, Ueberlast aller Scheibenwoerter: {om}")
            print(f"    X/(qB): {X0 / (q * B):.3f} -> {X1 / (q * B):.3f};  D2/(q^2 B): {D20 / (q * q * B):.3f} -> "
                  f"{D21 / (q * q * B):.3f};  W/(qB): {W0 / (q * B):.3f} -> {W1 / (q * B):.3f}")
            print(f"    Schwelle k* = q(q-1)-1 = {q * (q - 1) - 1}: X^hv {cap['vor'][0]} -> {cap['nach'][0]};  "
                  f"Xi {cap['vor'][1]} -> {cap['nach'][1]}")

    print("\nTeil C. Schlussrechnung von Satz Z2 (rational)")
    for ln in teil_c():
        print(ln)

    print("\nKontrollen (Name: Anzahl), alle bestanden:")
    for k in sorted(CHECKS):
        print(f"  {k}: {CHECKS[k]}")


if __name__ == "__main__":
    main()
