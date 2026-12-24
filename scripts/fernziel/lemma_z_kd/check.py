#!/usr/bin/env python3
"""Nachrechnung zu docs/fernziel/LEMMA_Z_KD_OPUS.md (Bedingung (KD) fuer Lemma Z).

Geprueft wird an geradeneinfachen blockierenden Mengen S = K u R in [q]^(q+2),
K ein Code mit Mindestabstand 3, R = S \\ K, Hol = Woerter im Abstand >= 2 von K:

  (H)  Lochidentitaet je Flaeche F:  sum_l u(c_l(F)) = |Hol n F| + (q-1)[K n F != 0]
  (HS) 3 sum_c u(c)k(c) = sum_F (m_F - 1)|Hol n F| + (q-1) P_KR
  (Q)  3 sum_c u(c)^2 = sum_{x in Hol} f(x),  f(x) = Zahl der K-freien Flaechen durch x
  (P)  Punktform fuer jedes Wort x:
       3 sum_{c ∋ x} u(c) = J [x in Hol] + (n-1) h1(x) + h2(x) + (q-1) o(x)
       (h_s = Loecher im Abstand genau s, o = K-belegte Flaechen durch x;
        h1, h2, o werden unabhaengig durch Aufzaehlung der Nachbarn bestimmt)
  (E')  Flaechenschranke je Flaeche F (Richtung {i,j}) und A, B in R n F:
       sum_l u(c_l(F)) >= q(|A|+|B|) - |A||B| - sum_A delta_j - sum_B delta_i
       geprueft fuer A = B = R n F und fuer die armen Zeilen (delta <= q/4)
  (E3) (q-1)B + (q^2+q-1)d + H0 <= (9 - 8/q) P_KR + (1/q) sum_F lam_F (m_F-1) sum_l u(c_l(F)),
       lam_F = 1 fuer m_F <= q/2, sonst 4/3; dazu die Bausteine je Flaeche:
       a_F + b_F <= (2/q) sum_l u_l (m_F <= q/2) und 3q(a_F + b_F) <= 8 Y(F) (jede Flaeche),
       a_F, b_F = Zeilen von R n F mit delta_j <= q/4 bzw. delta_i <= q/4, Y(F) = sum_l min(r_F, u_l).

Ganze Zahlen und Brueche; Gleitkomma nur in der Anzeige. Keine Suche.
"""
import sys
from collections import Counter
from fractions import Fraction as Fr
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
    ok(f"{name}: K in S", not np.any(inK & ~inS))
    dirs = list(combinations(range(n), 2))
    trip = list(combinations(range(n), 3))
    # Flaechen, Linien
    fid = {dr: ids(W, q, [c for c in range(n) if c not in dr]) for dr in dirs}
    mS = {dr: np.bincount(fid[dr][inS], minlength=B) for dr in dirs}
    mK = {dr: np.bincount(fid[dr][inK], minlength=B) for dr in dirs}
    if not all(mS[dr].min() >= 1 for dr in dirs):
        print(f"{name}: uebersprungen (nicht blockierend)")
        return None
    simple = all(np.bincount(ids(W, q, [c for c in range(n) if c != i])[inS], minlength=q**(n - 1)).max() <= 1
                 for i in range(n))
    if not simple:
        print(f"{name}: uebersprungen (nicht geradeneinfach)")
        return None
    ok(f"{name}: K Mindestabstand 3 (<= 1 Wort je Flaeche)", all(mK[dr].max() <= 1 for dr in dirs))
    U = B - len(K)
    # Loecher
    nbr_shift = [(i, a) for i in range(n) for a in range(1, q)]

    def shift1(i, a):
        return np.arange(NW) + (((W[:, i] + a) % q) - W[:, i]) * pw[i]

    ballK = inK.copy()
    for i, a in nbr_shift:
        ballK[shift1(i, a)[inK]] = True
    ok(f"{name}: K-Kugeln disjunkt", int(ballK.sum()) == len(K) * (q * q + q - 1))
    hol = ~ballK
    ok(f"{name}: Lochzahl (q^2+q-1)U - (q-1)B", int(hol.sum()) == (q * q + q - 1) * U - (q - 1) * B)
    ok(f"{name}: R in Loechern", not np.any(inR & ~hol))
    # h1, h2, o unabhaengig durch Aufzaehlung
    h1 = np.zeros(NW, np.int64)
    for i, a in nbr_shift:
        h1 += hol[shift1(i, a)]
    h2 = np.zeros(NW, np.int64)
    for i, j in dirs:
        for a in range(1, q):
            for b in range(1, q):
                y = (np.arange(NW) + (((W[:, i] + a) % q) - W[:, i]) * pw[i]
                     + (((W[:, j] + b) % q) - W[:, j]) * pw[j])
                h2 += hol[y]
    o = np.zeros(NW, np.int64)
    for dr in dirs:
        o += (mK[dr][fid[dr]] > 0)
    # Wuerfel
    cid = {T: ids(W, q, [c for c in range(n) if c not in T]) for T in trip}
    NC = q**(q - 1)
    u = {T: q - np.bincount(cid[T][inK], minlength=NC) for T in trip}
    kk = {T: np.bincount(cid[T][inS], minlength=NC) - q for T in trip}
    ok(f"{name}: Summe u je Tripel = U", all(int(u[T].sum()) == U for T in trip))
    ok(f"{name}: Summe k je Tripel = d", all(int(kk[T].sum()) == d for T in trip))
    sum_uk = sum(int((u[T] * kk[T]).sum()) for T in trip)
    sum_uu = sum(int((u[T] * u[T]).sum()) for T in trip)
    # (P) Punktform
    su = np.zeros(NW, np.int64)
    for T in trip:
        su += u[T][cid[T]]
    rhs = J * hol.astype(np.int64) + (n - 1) * h1 + h2 + (q - 1) * o
    ok(f"{name}: (P) Punktform an allen {NW} Woertern", np.array_equal(3 * su, rhs))
    # (Q)
    ok(f"{name}: (Q) 3 Summe u^2 = Summe_Hol f", 3 * sum_uu == int((J - o)[hol].sum()))
    # je Flaeche: (H), Konflikte, (E'), (E3)-Bausteine
    PKR = 0
    lhs_HS = 0
    # delta_j(r): K-belegte Flaechen durch r mit j in der Richtung
    occ = {dr: (mK[dr][fid[dr]] > 0) for dr in dirs}
    delta_ax = np.zeros((NW, n), np.int64)
    for dr in dirs:
        for c in dr:
            delta_ax[:, c] += occ[dr]
    H_ok = True
    E_ok = True
    E_arm_ok = True
    lam_sum = Fr(0)
    tight_E = 0
    AB_ok = True
    heavy_share = [0, 0]
    for (i, j) in dirs:
        dr = (i, j)
        m = mS[dr]
        occF = mK[dr] > 0
        PKR += int((m[occF] - 1).sum())
        holF = np.bincount(fid[dr][hol], minlength=B)
        # Repraesentanten der Flaechen: x_i = x_j = 0
        rep = np.where((W[:, i] == 0) & (W[:, j] == 0))[0]
        order = np.argsort(fid[dr][rep])
        rep = rep[order]
        sumu = np.zeros(B, np.int64)
        for l in range(n):
            if l in dr:
                continue
            T = tuple(sorted((i, j, l)))
            sumu += u[T][cid[T][rep]]
        H_ok &= bool(np.array_equal(sumu, holF + (q - 1) * occF))
        lhs_HS += int(((m - 1) * holF).sum())
        # (E') mit A = B = R n F sowie mit armen Zeilen
        rid = np.where(inR)[0]
        fr = fid[dr][rid]
        r_cnt = np.bincount(fr, minlength=B)
        sdj = np.bincount(fr, weights=delta_ax[rid, j], minlength=B).astype(np.int64)
        sdi = np.bincount(fr, weights=delta_ax[rid, i], minlength=B).astype(np.int64)
        bound_all = 2 * q * r_cnt - r_cnt * r_cnt - sdj - sdi
        E_ok &= bool(np.all(sumu >= bound_all))
        tight_E += int(np.sum((sumu == bound_all) & (r_cnt >= 2)))
        armj = 4 * delta_ax[rid, j] <= q
        armi = 4 * delta_ax[rid, i] <= q
        a_cnt = np.bincount(fr[armj], minlength=B)
        b_cnt = np.bincount(fr[armi], minlength=B)
        sa = np.bincount(fr[armj], weights=delta_ax[rid[armj], j], minlength=B).astype(np.int64)
        sb = np.bincount(fr[armi], weights=delta_ax[rid[armi], i], minlength=B).astype(np.int64)
        E_arm_ok &= bool(np.all(sumu >= q * (a_cnt + b_cnt) - a_cnt * b_cnt - sa - sb))
        light = 2 * m <= q
        Y = np.zeros(B, np.int64)
        for l in range(n):
            if l in dr:
                continue
            T = tuple(sorted((i, j, l)))
            Y += np.minimum(r_cnt, u[T][cid[T][rep]])
        AB_ok &= bool(np.all(q * (a_cnt + b_cnt)[light] <= 2 * sumu[light]))
        AB_ok &= bool(np.all(3 * q * (a_cnt + b_cnt) <= 8 * Y))
        lam_sum += int(((m - 1) * sumu)[light].sum()) + Fr(4, 3) * int(((m - 1) * sumu)[~light].sum())
        heavy_share[0] += int((m - 1)[~light].sum())
        heavy_share[1] += int((m - 1).sum())
    ok(f"{name}: (H) Lochidentitaet an allen J*B = {J * B} Flaechen", H_ok)
    ok(f"{name}: (HS) 3 Summe uk = Summe (m-1)|Hol n F| + (q-1) P_KR", 3 * sum_uk == lhs_HS + (q - 1) * PKR)
    ok(f"{name}: (E') fuer A = B = R n F", E_ok)
    ok(f"{name}: (E') fuer arme Zeilen", E_arm_ok)
    ok(f"{name}: (E3) Bausteine a+b je Flaeche", AB_ok)
    ok(f"{name}: Summe delta_j = 2 P_KR", int(delta_ax[inR].sum()) == 2 * PKR)
    # Guthaben (N14) zur Pruefung von (E3)
    cov = np.zeros(NW, np.int64)
    cov += inS
    for i, a in nbr_shift:
        cov[shift1(i, a)[inS]] += 1
    H0 = int((cov == 0).sum())
    lhs_E3 = (q - 1) * B + (q * q + q - 1) * d + H0
    rhs_E3 = (9 - Fr(8, q)) * PKR + lam_sum / q
    ok(f"{name}: (E3)", lhs_E3 <= rhs_E3)
    rhs_E2 = 5 * PKR + Fr(6 * sum_uk, q)
    sum_k = comb(n, 3) * d
    poor = sum(int(kk[T][u[T] * 2 * 1 >= q].sum()) for T in trip)
    mean_u = Fr(q * U, B)
    wu = Fr(sum_uk, sum_k) if sum_k else Fr(0)
    print(f"{name}: |S|={len(S)} d={d} |K|={len(K)} U={U} | P_KR={PKR} | Mittel u={float(mean_u):.3f} "
          f"nach k gewichtet={float(wu):.3f} Verhaeltnis={float(wu / mean_u):.3f} | "
          f"Ueberschuss in Wuerfeln mit u>=q/2: {float(Fr(poor, sum_k)):.3f}")
    print(f"    (E3) rechts/links={float(rhs_E3 / lhs_E3):.3f}  (E2) rechts/((q-1)B)={float(rhs_E2 / ((q - 1) * B)):.3f}"
          f"  | Flaechen (m>=2) mit Gleichheit in (E'): {tight_E} | Ueberschussanteil in Flaechen mit m>q/2: "
          f"{float(Fr(heavy_share[0], heavy_share[1])) if heavy_share[1] else 0:.3f}")
    return dict(sum_uk=sum_uk, d=d, U=U)


def main():
    print("Lochidentitaet (H), Punktform (P), zweites Moment (Q), Flaechenschranke (E'), (E3)")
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
    for name, q, path, KR in inputs:
        if KR is None:
            analyse(name, q, load(path))
        else:
            analyse(name, q, KR[0] + KR[1], KR[0])
    for q in (3, 4, 5):
        S = thinned_parity(q, SEED + q)
        analyse(f"ausgeduennt q={q} N={len(S)}", q, S)
    for f in sorted((HERE / "witness").glob("*_S.txt")):
        q = int(f.name[1])
        S = load(f)
        K = load(f.with_name(f.name.replace("_S.txt", "_K.txt")))
        analyse(f"CP-SAT {f.name[:-6]}", q, S, K)
    print(f"Einzelkontrollen: {CHECKS[0]}, fehlgeschlagen: {CHECKS[1]}")


if __name__ == "__main__":
    main()
