#!/usr/bin/env python3
"""Nachrechnung zu docs/fernziel/LEMMA_Z_GROSSCODE_FABLE.md (Lemma Z, grosse Codes in Fensterarrays).

Geprueft wird an geradeneinfachen blockierenden Mengen S = K u R in [q]^(q+2),
K ein Code mit Mindestabstand 3, R = S \\ K, Hol = Woerter im Abstand >= 2 von K.
cov(x) = Zahl der Zeilen von S im Abstand genau 1 von x, c(x) = Zahl der Zeilen von R im Abstand 1.
m_F, r_F, kap_F = Zeilen von S, R, K in der Flaeche F; k(c) = |S n c| - q; c_l(F) = Wuerfel um F.

  (L)   Landebilanz je Flaeche F:
        sum_{x in F \\ S} (cov(x) - 1) = (q-1) m_F + sum_l k(c_l(F))
  (L3)  dieselbe Bilanz je Wuerfel c (Stufe tau = 3 der Teilwuerfel-Bilanz
        sum_{x in Z \\ S} (cov(x) - 1) = (q-1) q^(tau-2) + ((tau-1) q - 1) k_Z + sum_e k(Z x e)):
        sum_{x in c \\ S} (cov(x) - 1) = q (q-1) + (2q-1) k(c) + sum_e k(sigma_e(c)),
        sigma_e(c) = Viererschnitt c x [q]_e, k(sigma) = |S n sigma| - q^2;
        Stufe tau = n ist N14: sum (cov - 1) = (q-1) B + (q^2+q-1) d
  (LK)  mit Marke: sum_{x in (Hol n F) \\ R} (c(x) - 1) = (q-1)(r_F + kap_F) + sum_l k(c_l(F)) - N_nh(F),
        N_nh(F) = sum_{x in F, x kein Loch, x nicht in K} c(x)
  (G)   Geradenform je Gerade L: sum_{x in L \\ S} (cov(x) - 1) = [L n S leer] + e(L),
        e(L) = sum_{F > L} (m_F - 1)
  (LS)  sum_{x nicht in S} (cov(x) - 1) E(x) = (q-1) sum_F m_F (m_F - 1) + 3 sum_c k(c)^2,
        E(x) = sum_{F ∋ x} (m_F - 1)
  (LSK) sum_{x in Hol \\ R} (c(x) - 1) E(x) = (q-1) sum_F m_F (m_F - 1) + 3 sum_c k(c)^2
                                             - sum_F (m_F - 1) N_nh(F)
  (E'') je Flaeche: |Hol n F| >= r_F + (q-1)(r_F + kap_F) + sum_l k(c_l(F)) - N_nh(F) - Lam3(F),
        Lam3(F) = sum_{x in Hol n F} (c(x) - 2)_+ ; fuer K-freie F folgt |Hol n F| >= (2 r_F - 1) q - N_nh - Lam3
  (V)   je Flaeche: ist cov <= 2 auf F \\ S, so ist m_F <= (q+1)/2
  (FE)  Fremdecken, je Flaeche F mit Kreuz Z (Zellen auf einer Geraden durch eine Zeile von F) und W = F \\ Z:
        sum_{x in W} (cov(x) - 1) = (q-1) m_F - m_F (m_F - 1) + sum_l k(c_l(F)) - Lam_Z(F),
        Lam_Z(F) = Landungen von aussen auf Z \\ S;  Lam_Z <= 2 sum_l k(c_l(F))  und
        Lam_Z <= 2 m_F (q - m_F) + sum_{x in Z \\ S} (cov(x) - 2)_+ ;  also
        sum_{x in W} (cov(x) - 1) >= | sum_l k(c_l(F)) - m_F (q - m_F) | - sum_{x in Z \\ S} (cov(x) - 2)_+
  (E2K) je K-freier Flaeche: Zahl der Loecher in W mit c >= 2
        >= | sum_l k - r_F (q - r_F) | - Lam3(F) - N_nh(F)

  (E''k) je K-freier Flaeche: |Hol n F| >= r_F (2q - r_F) + | sum_l k - r_F (q - r_F) | - Lam3(F) - 2 N_nh(F)
  (L4)  3 sum_c u(c) k(c) - (q-1) P_KR + sum_{x in Hol} (c(x) - 2)_+ E(x)
            >= (q-1) sum_F m_F (m_F - 1) + 3 sum_c k(c)^2 - sum_F (m_F - 1) N_nh(F)
        (aus (LSK) und (HS): 3 sum u k = sum_{Hol} E + (q-1) P_KR, das hier mitgeprueft wird)
  (R)   robuste Fassung von F4a: K0 ein Code mit Mindestabstand 3, K = K0 n S, D = K0 \\ S, u0 = max_c (q - |K0 n c|):
        (q-1) B + (q^2+q-1) d + H0 <= (2 u0 + 9) J d + 4 J |D|
        mit den Zwischenschritten: Pi_D = sum_{w in D} sum_{F ∋ w} m_F <= J |D| + J d;
        sum_{r,j} delta0_j(r) = 2 (P_KR + Pi_D); Guthaben der K-Zeilen <= P_KR; Lemma E fuer K0;
        Guthaben der armen Paare <= (2/q) sum_F (m_F - 1) Y0(F) <= 2 u0 J d.

Ganze Zahlen; Gleitkomma nur in der Anzeige. Keine Suche.
"""
import sys
from collections import Counter
from itertools import combinations, product
from math import comb
from pathlib import Path
from random import Random

import numpy as np

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
FZ = ROOT / "scripts" / "fernziel"
MOD = FZ / "kriterium_b_naben/modelle"
WIT = FZ / "lemma_z_fc0/witness"
WKD = FZ / "lemma_z_kd/witness"
SEED = 20261224
CHECKS = [0, 0]


def ok(name, cond):
    CHECKS[0] += 1
    if not cond:
        CHECKS[1] += 1
        print(f"  FEHLER: {name}")
    return bool(cond)


def load(path):
    return sorted({tuple(map(int, ln.split())) for ln in Path(path).read_text().splitlines() if ln.strip()})


def drop(r, idx):
    return tuple(v for c, v in enumerate(r) if c not in idx)


def thinned_parity(q, seed):
    """Wie lemma_z_fc0/check.py: {x : Summe = 0 mod q}, gierig ausgeduennt."""
    n = q + 2
    S = [x + ((-sum(x)) % q,) for x in product(range(q), repeat=n - 1)]
    dirs = list(combinations(range(n), 2))
    cnt = [Counter(drop(r, d) for r in S) for d in dirs]
    Random(seed).shuffle(S)
    keep = []
    for r in S:
        keys = [drop(r, d) for d in dirs]
        if all(c[k] > 1 for c, k in zip(cnt, keys)):
            for c, k in zip(cnt, keys):
                c[k] -= 1
        else:
            keep.append(r)
    return sorted(keep)


def greedy_code(S, q):
    """Deterministischer gieriger Abstand-3-Teilcode (kleinster Konfliktgrad zuerst), wie lemma_z_fc0."""
    n = q + 2
    dirs = list(combinations(range(n), 2))
    flat = {dr: {} for dr in dirs}
    for r in S:
        for dr in dirs:
            flat[dr].setdefault(drop(r, dr), []).append(r)
    flats_of = {r: [flat[dr][drop(r, dr)] for dr in dirs] for r in S}
    deg = {r: sum(len(F) - 1 for F in flats_of[r]) for r in S}
    alive = set(S)
    K = []
    for r in sorted(S, key=lambda r: (deg[r], r)):
        if r in alive:
            K.append(r)
            for F in flats_of[r]:
                alive.difference_update(F)
    return sorted(K)


def ids(W, q, keep):
    out = np.zeros(len(W), dtype=np.int64)
    for c in keep:
        out = out * q + W[:, c]
    return out


def analyse(name, q, S, K=None):
    n = q + 2
    J = comb(n, 2)
    B = q**q
    S = sorted(set(S))
    d = len(S) - B
    if K is None:
        K = greedy_code(S, q)
    K = sorted(set(K))
    NW = q**n
    W = np.stack([(np.arange(NW) // q**(n - 1 - c)) % q for c in range(n)], axis=1).astype(np.int64)
    pw = np.array([q**(n - 1 - c) for c in range(n)], dtype=np.int64)
    sid = np.array([sum(a * p for a, p in zip(r, pw)) for r in S], dtype=np.int64)
    kid = np.array([sum(a * p for a, p in zip(r, pw)) for r in K], dtype=np.int64)
    inS = np.zeros(NW, bool)
    inS[sid] = True
    inK = np.zeros(NW, bool)
    inK[kid] = True
    inR = inS & ~inK
    if np.any(inK & ~inS):
        print(f"{name}: uebersprungen (K nicht in S)")
        return None
    dirs = list(combinations(range(n), 2))
    trip = list(combinations(range(n), 3))
    fid = {dr: ids(W, q, [c for c in range(n) if c not in dr]) for dr in dirs}
    mS = {dr: np.bincount(fid[dr][inS], minlength=B) for dr in dirs}
    mK = {dr: np.bincount(fid[dr][inK], minlength=B) for dr in dirs}
    mR = {dr: np.bincount(fid[dr][inR], minlength=B) for dr in dirs}
    if not all(mS[dr].min() >= 1 for dr in dirs):
        print(f"{name}: uebersprungen (nicht blockierend)")
        return None
    lid = [ids(W, q, [c for c in range(n) if c != i]) for i in range(n)]
    NL = q**(n - 1)
    lS = [np.bincount(lid[i][inS], minlength=NL) for i in range(n)]
    if not all(x.max() <= 1 for x in lS):
        print(f"{name}: uebersprungen (nicht geradeneinfach)")
        return None
    if not all(mK[dr].max() <= 1 for dr in dirs):
        print(f"{name}: uebersprungen (K kein Code)")
        return None
    U = B - len(K)

    def shift1(i, a):
        return np.arange(NW) + (((W[:, i] + a) % q) - W[:, i]) * pw[i]

    cov = np.zeros(NW, np.int64)
    cR = np.zeros(NW, np.int64)
    cK = np.zeros(NW, np.int64)
    for i in range(n):
        for a in range(1, q):
            sh = shift1(i, a)
            cov[sh[inS]] += 1
            cR[sh[inR]] += 1
            cK[sh[inK]] += 1
    hol = (cK == 0) & ~inK
    ok(f"{name}: Lochzahl", int(hol.sum()) == (q * q + q - 1) * U - (q - 1) * B)
    ok(f"{name}: Nichtloecher ausserhalb K haben genau einen K-Nachbarn", bool(np.all(cK[~hol & ~inK] == 1)))
    ok(f"{name}: cov = 0 auf S (geradeneinfach)", bool(np.all(cov[inS] == 0)))
    out = ~inS
    cm1 = (cov - 1) * out                      # (cov - 1) ausserhalb S, sonst 0
    holR = hol & ~inR
    ck1 = (cR - 1) * holR                      # (c - 1) auf Loechern ausserhalb R
    nh = (~hol) & (~inK)
    nnh = cR * nh
    lam3 = np.maximum(cR - 2, 0) * hol
    # Wuerfel
    cid = {T: ids(W, q, [c for c in range(n) if c not in T]) for T in trip}
    NC = q**(q - 1)
    kk = {T: np.bincount(cid[T][inS], minlength=NC) - q for T in trip}
    sum_k2 = sum(int((kk[T] * kk[T]).sum()) for T in trip)
    # Sternueberschuss E(x)
    E = np.zeros(NW, np.int64)
    for dr in dirs:
        E += mS[dr][fid[dr]] - 1
    sum_mm = sum(int((mS[dr] * (mS[dr] - 1)).sum()) for dr in dirs)
    L_ok = LK_ok = E2_ok = E2f_ok = E2k_ok = V_ok = FE_ok = E2K_ok = True
    wN = 0
    stats = dict(heavy=0, e1=0, e2=0, better=0, lam3=0, nnh=0, cross_only=0, fe=0, hol=0, rows=0)
    max_m = 0
    for (i, j) in dirs:
        dr = (i, j)
        m = mS[dr]
        r = mR[dr]
        kap = mK[dr]
        max_m = max(max_m, int(m.max()))
        rep = np.where((W[:, i] == 0) & (W[:, j] == 0))[0]
        rep = rep[np.argsort(fid[dr][rep])]
        sumk = np.zeros(B, np.int64)
        for l in range(n):
            if l in dr:
                continue
            T = tuple(sorted((i, j, l)))
            sumk += kk[T][cid[T][rep]]
        f = fid[dr]
        lhsL = np.bincount(f, weights=cm1, minlength=B).astype(np.int64)
        L_ok &= bool(np.array_equal(lhsL, (q - 1) * m + sumk))
        lhsK = np.bincount(f, weights=ck1, minlength=B).astype(np.int64)
        NF = np.bincount(f, weights=nnh, minlength=B).astype(np.int64)
        LK_ok &= bool(np.array_equal(lhsK, (q - 1) * (r + kap) + sumk - NF))
        wN += int(((m - 1) * NF).sum())
        holF = np.bincount(f[hol], minlength=B)
        L3 = np.bincount(f, weights=lam3, minlength=B).astype(np.int64)
        E2_ok &= bool(np.all(holF >= r + (q - 1) * (r + kap) + sumk - NF - L3))
        free = kap == 0
        E2f_ok &= bool(np.all(holF[free] >= (2 * r[free] - 1) * q - NF[free] - L3[free]))
        E2k_ok &= bool(np.all(holF[free] >= (r * (2 * q - r) + np.abs(sumk - r * (q - r)) - L3 - 2 * NF)[free]))
        # (V): cov <= 2 auf F \ S  =>  m_F <= (q+1)/2
        cmax = np.zeros(B, np.int64)
        np.maximum.at(cmax, f[out], cov[out])
        V_ok &= bool(np.all((cmax > 2) | (2 * m <= q + 1)))
        # Fremdecken: Zellen ausserhalb der Kreuze (kein Nachbar aus S in F)
        inflat = np.zeros(NW, np.int64)        # Zahl der Zeilen von S n F auf den zwei Geraden durch x in F
        for c in dr:
            for a in range(1, q):
                inflat[shift1(c, a)[inS]] += 1
        onZ = out & (inflat > 0)
        onW = out & (inflat == 0)
        lamZ = np.bincount(f, weights=(cov - inflat) * onZ, minlength=B).astype(np.int64)
        c2Z = np.bincount(f, weights=np.maximum(cov - 2, 0) * onZ, minlength=B).astype(np.int64)
        sW = np.bincount(f, weights=(cov - 1) * onW, minlength=B).astype(np.int64)
        FE_ok &= bool(np.array_equal(sW, (q - 1) * m - m * (m - 1) + sumk - lamZ))
        FE_ok &= bool(np.all(lamZ <= 2 * sumk)) and bool(np.all(lamZ <= 2 * m * (q - m) + c2Z))
        FE_ok &= bool(np.all(sW >= np.abs(sumk - m * (q - m)) - c2Z))
        offc = holR & (inflat == 0) & (cR >= 2)
        fe = np.bincount(f[offc], minlength=B)
        E2K_ok &= bool(np.all(fe[free] >= np.abs(sumk - r * (q - r))[free] - NF[free] - L3[free]))
        hv = free & (r >= 2)
        stats["heavy"] += int(hv.sum())
        stats["rows"] += int(r[hv].sum())
        stats["hol"] += int(holF[hv].sum())
        stats["e1"] += int((2 * q * r[hv] - r[hv] * r[hv]).sum())
        stats["e2"] += int(((2 * r[hv] - 1) * q - NF[hv] - L3[hv]).sum())
        stats["better"] += int(np.sum(((2 * r - 1) * q - NF - L3 > 2 * q * r - r * r)[hv]))
        stats["lam3"] += int(L3[hv].sum())
        stats["nnh"] += int(NF[hv].sum())
        stats["fe"] += int(fe[hv].sum())
    ok(f"{name}: (L) Landebilanz an allen J*B = {J * B} Flaechen", L_ok)
    ok(f"{name}: (LK) Landebilanz mit Marke an allen Flaechen", LK_ok)
    ok(f"{name}: (E'') an allen Flaechen", E2_ok)
    ok(f"{name}: (E'') K-freie Flaechen: |Hol n F| >= (2r-1)q - N_nh - Lam3", E2f_ok)
    ok(f"{name}: (E''k) K-freie Flaechen: |Hol n F| >= r(2q-r) + |sum k - r(q-r)| - Lam3 - 2 N_nh", E2k_ok)
    ok(f"{name}: (V) cov <= 2 auf F \\ S => m_F <= (q+1)/2", V_ok)
    ok(f"{name}: (FE) Fremdecken: Identitaet, Lam_Z-Schranken, Betragsschranke an allen Flaechen", FE_ok)
    ok(f"{name}: (E2K) Loecher ausserhalb der Kreuze mit c >= 2", E2K_ok)
    # (L3) Wuerfelstufe und Stufe n (N14)
    L3_ok = True
    NQ = q**(q - 2)
    for T in trip:
        lhs = np.bincount(cid[T], weights=cm1, minlength=NC).astype(np.int64)
        rep = np.where(np.all(W[:, list(T)] == 0, axis=1))[0]
        rep = rep[np.argsort(cid[T][rep])]
        sk4 = np.zeros(NC, np.int64)
        for e in range(n):
            if e in T:
                continue
            qd = ids(W, q, [c for c in range(n) if c not in T and c != e])
            k4 = np.bincount(qd[inS], minlength=NQ) - q * q
            sk4 += k4[qd[rep]]
        L3_ok &= bool(np.array_equal(lhs, q * (q - 1) + (2 * q - 1) * kk[T] + sk4))
    ok(f"{name}: (L3) Wuerfelbilanz an allen C(n,3)*q^(q-1) = {comb(n, 3) * NC} Wuerfeln", L3_ok)
    ok(f"{name}: Stufe n (N14)", int(cm1.sum()) == (q - 1) * B + (q * q + q - 1) * d)
    # (G) Geradenform
    G_ok = True
    for i in range(n):
        lhs = np.bincount(lid[i], weights=cm1, minlength=NL).astype(np.int64)
        e_pt = np.zeros(NW, np.int64)
        for j in range(n):
            if j == i:
                continue
            dr = (min(i, j), max(i, j))
            e_pt += mS[dr][fid[dr]] - 1
        repL = np.where(W[:, i] == 0)[0]
        repL = repL[np.argsort(lid[i][repL])]
        G_ok &= bool(np.array_equal(lhs, (lS[i] == 0).astype(np.int64) + e_pt[repL]))
    ok(f"{name}: (G) Geradenform an allen n*q^(n-1) = {n * NL} Geraden", G_ok)
    # (LS), (LSK)
    ok(f"{name}: Summe_F m_F(m_F-1) = Summe_x C(cov(x),2)", sum_mm == int((cov[out] * (cov[out] - 1) // 2).sum()))
    ok(f"{name}: (LS)", int((cm1 * E).sum()) == (q - 1) * sum_mm + 3 * sum_k2)
    ok(f"{name}: (LSK)", int((ck1 * E).sum()) == (q - 1) * sum_mm + 3 * sum_k2 - wN)
    uu = {T: q - np.bincount(cid[T][inK], minlength=NC) for T in trip}
    sum_uk = sum(int((uu[T] * kk[T]).sum()) for T in trip)
    PKR = sum(int((mS[dr] - 1)[mK[dr] > 0].sum()) for dr in dirs)
    ok(f"{name}: (HS) 3 Summe uk = Summe_Hol E + (q-1) P_KR", 3 * sum_uk == int(E[hol].sum()) + (q - 1) * PKR)
    ok(f"{name}: (L4)", 3 * sum_uk - (q - 1) * PKR + int((lam3 * E).sum()) >= (q - 1) * sum_mm + 3 * sum_k2 - wN)
    H0 = int((out & (cov == 0)).sum())
    cmaxg = int(cov[out].max())
    hist = np.bincount(cov[out], minlength=4)
    loss = int((np.maximum(cov[out] - 1, 0) * np.maximum(cov[out] - 2, 0) // 2).sum())
    lossless = cmaxg <= 2
    if lossless:
        # verlustfrei: m_F <= (q+1)/2 und d (J (q+1)/2 - (q^2+q-1)) >= (q-1) B
        ok(f"{name}: verlustfrei => max m <= (q+1)/2", 2 * max_m <= q + 1)
        ok(f"{name}: verlustfrei => d (q^3+q+6) >= 4 (q-1) B", d * (q**3 + q + 6) >= 4 * (q - 1) * B)
    print(f"{name}: |S|={len(S)} d={d} |K|={len(K)} U={U} | max cov={cmaxg} H0={H0} "
          f"cov-Verteilung 0/1/2/>=3: {int(hist[0])}/{int(hist[1])}/{int(hist[2])}/{int(hist[3:].sum())} "
          f"Verlust={loss} max m={max_m} verlustfrei={'ja' if lossless else 'nein'}")
    if stats["heavy"]:
        print(f"    K-freie Flaechen mit r >= 2: {stats['heavy']}, Zeilen {stats['rows']}, Loecher {stats['hol']}, "
              f"Summe r(2q-r) {stats['e1']}, Summe (E'')-Schranke {stats['e2']}, "
              f"(E'') ueber r(2q-r) an {stats['better']}, N_nh {stats['nnh']}, Lam3 {stats['lam3']}, Fremdecken {stats['fe']}")
    return dict(d=d, lossless=lossless, max_m=max_m)


def robust(name, q, S, K0):
    """(R): K0 Code, K = K0 n S, D = K0 \\ S; alle Zwischenschritte in ganzen Zahlen (Guthaben mal 420)."""
    n = q + 2
    J = comb(n, 2)
    B = q**q
    S = sorted(set(S))
    K0 = sorted(set(K0))
    d = len(S) - B
    NW = q**n
    W = np.stack([(np.arange(NW) // q**(n - 1 - c)) % q for c in range(n)], axis=1).astype(np.int64)
    pw = np.array([q**(n - 1 - c) for c in range(n)], dtype=np.int64)

    def mark(rows):
        z = np.zeros(NW, bool)
        z[np.array([sum(a * p for a, p in zip(r, pw)) for r in rows], dtype=np.int64)] = True
        return z

    inS, inK0 = mark(S), mark(K0)
    inK = inS & inK0
    inD = inK0 & ~inS
    inR = inS & ~inK
    dirs = list(combinations(range(n), 2))
    trip = list(combinations(range(n), 3))
    fid = {dr: ids(W, q, [c for c in range(n) if c not in dr]) for dr in dirs}
    mS = {dr: np.bincount(fid[dr][inS], minlength=B) for dr in dirs}
    m0 = {dr: np.bincount(fid[dr][inK0], minlength=B) for dr in dirs}
    mKk = {dr: np.bincount(fid[dr][inK], minlength=B) for dr in dirs}
    mRr = {dr: np.bincount(fid[dr][inR], minlength=B) for dr in dirs}
    lines_ok = all(np.bincount(ids(W, q, [c for c in range(n) if c != i])[inS], minlength=q**(n - 1)).max() <= 1
                   for i in range(n))
    if not (all(mS[dr].min() >= 1 for dr in dirs) and lines_ok):
        print(f"{name}: uebersprungen (nicht blockierend oder nicht geradeneinfach)")
        return
    ok(f"{name}: K0 Code", all(m0[dr].max() <= 1 for dr in dirs))
    nD = int(inD.sum())

    def shift1(i, a):
        return np.arange(NW) + (((W[:, i] + a) % q) - W[:, i]) * pw[i]

    cov = np.zeros(NW, np.int64)
    for i in range(n):
        for a in range(1, q):
            cov[shift1(i, a)[inS]] += 1
    H0 = int(((cov == 0) & ~inS).sum())
    lhs = (q - 1) * B + (q * q + q - 1) * d + H0
    # Guthaben g_j(p) mal 420 (kgV von 1..7)
    g = np.zeros((NW, n), np.int64)
    for j in range(n):
        for a in range(1, q):
            x = shift1(j, a)
            cx = cov[x]
            g[:, j] += np.where(inS, 420 - 420 // np.maximum(cx, 1), 0)
    ok(f"{name}: N14 als Summe der Guthaben", int(g[inS].sum()) == 420 * lhs)
    PKR = sum(int((mS[dr] - 1)[mKk[dr] > 0].sum()) for dr in dirs)
    PiD = sum(int(mS[dr][fid[dr][inD]].sum()) for dr in dirs)
    ok(f"{name}: Pi_D <= J|D| + J d", PiD <= J * nD + J * d)
    delta0 = np.zeros((NW, n), np.int64)
    for dr in dirs:
        occ = m0[dr][fid[dr]] > 0
        for c in dr:
            delta0[:, c] += occ
    ok(f"{name}: Summe delta0_j = 2 (P_KR + Pi_D)", int(delta0[inR].sum()) == 2 * (PKR + PiD))
    ok(f"{name}: Guthaben der K-Zeilen <= P_KR", int(g[inK].sum()) <= 420 * PKR)
    good = inR[:, None] & (2 * delta0 >= q)
    arm = inR[:, None] & (2 * delta0 < q)
    ok(f"{name}: Zahl guter Paare <= 4 (P_KR + Pi_D)/q", q * int(good.sum()) <= 4 * (PKR + PiD))
    cid = {T: ids(W, q, [c for c in range(n) if c not in T]) for T in trip}
    NC = q**(q - 1)
    u0 = {T: q - np.bincount(cid[T][inK0], minlength=NC) for T in trip}
    u0max = max(int(u0[T].max()) for T in trip)
    E_ok = True
    sumY = 0
    for (i, j) in dirs:
        dr = (i, j)
        rep = np.where((W[:, i] == 0) & (W[:, j] == 0))[0]
        rep = rep[np.argsort(fid[dr][rep])]
        rcnt = mRr[dr]
        Y = np.zeros(B, np.int64)
        rid = np.where(inR)[0]
        for l in range(n):
            if l in dr:
                continue
            T = tuple(sorted((i, j, l)))
            ul = u0[T][cid[T][rep]]
            Y += np.minimum(rcnt, ul)
            for ax in (i, j):                      # Lemma E fuer K0: Richtung {ax', l} K0-frei, ax' die andere Achse
                other = j if ax == i else i
                d2 = (min(other, l), max(other, l))
                freeflat = m0[d2][fid[d2][rid]] == 0
                cnt = np.bincount(fid[dr][rid][freeflat], minlength=B)
                E_ok &= bool(np.all(cnt <= ul))
        sumY += int(((mS[dr] - 1) * Y).sum())
    ok(f"{name}: Lemma E fuer K0 an allen Flaechen", E_ok)
    ok(f"{name}: Guthaben der armen Paare <= (2/q) Summe (m_F-1) Y0(F)", q * int(g[arm].sum()) <= 420 * 2 * sumY)
    ok(f"{name}: (2/q) Summe (m_F-1) Y0(F) <= 2 u0 J d", sumY <= q * u0max * J * d)
    rhs = (2 * u0max + 9) * J * d + 4 * J * nD
    ok(f"{name}: (R) (q-1)B + (q^2+q-1)d + H0 <= (2 u0 + 9) J d + 4 J |D|", lhs <= rhs)
    print(f"{name}: |S|={len(S)} d={d} |K0|={len(K0)} |K|={int(inK.sum())} |D|={nD} u0={u0max} P_KR={PKR} Pi_D={PiD} "
          f"| links={lhs} rechts={rhs} Verhaeltnis={rhs / lhs:.2f} | (q-1)B/(4J) = {(q - 1) * B / (4 * J):.1f}")


def spur_q5():
    """Spur des MDS-Codes {x in F_7^7 : Summe x_i = 0, Summe i x_i = 0} auf {0,...,4}^7 (wie F1, Q' = 7)."""
    out = []
    for x in product(range(5), repeat=7):
        if sum(x) % 7 == 0 and sum(i * v for i, v in enumerate(x)) % 7 == 0:
            out.append(x)
    return out


def main():
    print("Landebilanz (L), (L3), (LK), Geradenform (G), (LS), (LSK), (E''), (V), (FE), (E2K)")
    inputs = [
        ("CA(33;3,5,3)", 3, MOD / "CA_33_3_5_3_s1.txt", None),
        ("CA(35;3,5,3)", 3, FZ / "streifen_reparatur_dot/CA35.txt", None),
        ("CA(45;3,5,3)+", 3, FZ / "streifen_reparatur_dot/CA45-plus.txt", None),
        ("CA(45;3,5,3)-", 3, FZ / "streifen_reparatur_dot/CA45-minus.txt", None),
        ("CA(4250;5,7,5)", 5, ROOT / "results/phase7/CA_4250_5_7_5.txt", None),
    ]
    for tag, q in (("q3_Q4", 3), ("q3_Q5", 3), ("q3_Q7", 3), ("q4_Q5", 4), ("q4_Q7", 4)):
        K = load(WIT / f"{tag}_K.txt")
        R = load(WIT / f"{tag}_R_einfach.txt")
        inputs.append((f"Faser {tag} + Ergaenzung", q, None, (K, R)))
    res = {}
    for name, q, path, KR in inputs:
        if KR is None:
            res[name] = analyse(name, q, load(path))
        else:
            res[name] = analyse(name, q, KR[0] + KR[1], KR[0])
    for q in (3, 4, 5):
        S = thinned_parity(q, SEED + q)
        analyse(f"ausgeduennt q={q} N={len(S)}", q, S)
    for f in sorted(WKD.glob("*_S.txt")):
        q = int(f.name[1])
        S = load(f)
        K = load(f.with_name(f.name.replace("_S.txt", "_K.txt")))
        analyse(f"CP-SAT {f.name[:-6]}", q, S, K)
    print("Robuste Fassung (R) von F4a: K0 fest, K = K0 n S, D = K0 \\ S")
    K3 = load(WIT / "q3_Q4_K.txt")
    K4 = load(WIT / "q4_Q5_K.txt")
    K5 = spur_q5()
    rob = [("K0 = Faser q3_Q4, S = CA(33;3,5,3)", 3, load(MOD / "CA_33_3_5_3_s1.txt"), K3),
           ("K0 = Faser q3_Q4, S = CA(35;3,5,3)", 3, load(FZ / "streifen_reparatur_dot/CA35.txt"), K3),
           ("K0 = Faser q3_Q4, S = CA(45;3,5,3)+", 3, load(FZ / "streifen_reparatur_dot/CA45-plus.txt"), K3),
           ("K0 = Faser q3_Q4, S = Spur q3_Q7 + Ergaenzung", 3,
            load(WIT / "q3_Q7_K.txt") + load(WIT / "q3_Q7_R_einfach.txt"), K3),
           ("K0 = Faser q3_Q4, S = ausgeduennt q=3", 3, thinned_parity(3, SEED + 3), K3),
           ("K0 = Faser q4_Q5, S = Faser + Ergaenzung", 4, K4 + load(WIT / "q4_Q5_R_einfach.txt"), K4),
           ("K0 = Faser q4_Q5, S = Spur q4_Q7 + Ergaenzung", 4,
            load(WIT / "q4_Q7_K.txt") + load(WIT / "q4_Q7_R_einfach.txt"), K4),
           ("K0 = Faser q4_Q5, S = ausgeduennt q=4", 4, thinned_parity(4, SEED + 4), K4),
           ("K0 = Spur q5_Q7, S = CA(4250;5,7,5)", 5, load(ROOT / "results/phase7/CA_4250_5_7_5.txt"), K5),
           ("K0 = Spur q5_Q7, S = ausgeduennt q=5", 5, thinned_parity(5, SEED + 5), K5)]
    for name, q, S, K0 in rob:
        robust(name, q, S, K0)
    r33 = res["CA(33;3,5,3)"]
    ok("CA(33;3,5,3) ist verlustfrei und straff (d = 4(q-1)B/(q^3+q+6) = 6, alle Mehrfachflaechen m = 2)",
       r33 is not None and r33["lossless"] and r33["d"] * (27 + 3 + 6) == 4 * 2 * 27 and r33["max_m"] == 2)
    print(f"Einzelkontrollen: {CHECKS[0]}, fehlgeschlagen: {CHECKS[1]}")


if __name__ == "__main__":
    main()
