#!/usr/bin/env python3
"""Nachrechnung zu docs/fernziel/LEMMA_Z_FC0.md.

Teil A: Saetze F2 (Packungsdefekt), Lemma E und Ungleichung (E1) exakt an
        geradeneinfachen blockierenden Mengen S = K u R in [q]^(q+2).
Teil B: Satz F1 an Spuren von MDS-Codes ueber GF(Q'), Q' > q: Faser-
        groessen, Mindestabstand, max f(p) gegen f*, Wuerfeldefekt gegen
        2(Q'-q), Untergrenze fuer jede Ergaenzung.
Teil C: Ergaenzungen aus witness/ (von solve.py gefunden): Deckung,
        Geradeneinfachheit, Kostenzerlegung J*d = P_KR + O.

Ganze Zahlen und Brueche; Gleitkomma nur in der Anzeige. Keine Suche.
"""
import sys
from collections import Counter, defaultdict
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
SEED = 20261224
CHECKS = [0, 0]


def ok(name, cond):
    CHECKS[0] += 1
    if not cond:
        CHECKS[1] += 1
        print(f"  FEHLER: {name}")
    return cond


def load(path):
    return sorted({tuple(map(int, ln.split())) for ln in Path(path).read_text().splitlines() if ln.strip()})


def drop(r, idx):
    return tuple(v for c, v in enumerate(r) if c not in idx)


def thinned_parity(q, seed):
    """{x : Summe = 0 mod q}, gierig ausgeduennt (bleibt blockierend, geradeneinfach)."""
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


def greedy_code(S, flats_of):
    """Deterministischer gieriger Abstand-3-Teilcode (kleinster Konfliktgrad zuerst)."""
    deg = {r: sum(len(F) - 1 for F in flats_of[r]) for r in S}
    alive = set(S)
    K = []
    for r in sorted(S, key=lambda r: (deg[r], r)):
        if r in alive:
            K.append(r)
            for F in flats_of[r]:
                alive.difference_update(F)
    return sorted(K)


# ---------------------------------------------------------------- Teil A

def analyse(name, q, S, K=None, show=True):
    n = q + 2
    J = comb(n, 2)
    B = q**q
    Q = q**(q - 2)
    S = sorted(set(S))
    Sset = set(S)
    d = len(S) - B
    dirs = list(combinations(range(n), 2))
    flat = {dr: defaultdict(list) for dr in dirs}
    for r in S:
        for dr in dirs:
            flat[dr][drop(r, dr)].append(r)
    blocking = all(len(flat[dr]) == B for dr in dirs)
    lines = Counter((i, drop(r, (i,))) for r in S for i in range(n))
    simple = max(lines.values()) == 1
    if not (blocking and simple):
        if show:
            print(f"{name}: uebersprungen (blockierend={blocking}, geradeneinfach={simple})")
        return None
    flats_of = {r: [flat[dr][drop(r, dr)] for dr in dirs] for r in S}
    if K is None:
        K = greedy_code(S, flats_of)
    K = sorted(set(K))
    Kset = set(K)
    ok(f"{name}: K in S", Kset <= Sset)
    ok(f"{name}: K Mindestabstand 3", all(sum(1 for F in flats_of[k] for r in F if r in Kset) == J for k in K))
    R = [r for r in S if r not in Kset]
    Rset = set(R)
    # gieriges Konfliktmatching: untere Schranke fuer jede Knotenueberdeckung, also obere fuer jeden Teilcode
    used = set()
    nu = 0
    for r in S:
        if r in used:
            continue
        for F in flats_of[r]:
            partner = next((s2 for s2 in F if s2 != r and s2 not in used), None)
            if partner is not None:
                used.update((r, partner))
                nu += 1
                break
    ok(f"{name}: |K| <= |S| - Matching", len(K) <= len(S) - nu)
    U = B - len(K)
    ok(f"{name}: |R| = U + d", len(R) == U + d)
    # Kostenzerlegung
    PKR = O = P2 = pairs = 0
    for dr in dirs:
        for F in flat[dr].values():
            m = len(F)
            mk = sum(1 for r in F if r in Kset)
            ok(f"{name}: hoechstens ein K-Wort je Flaeche", mk <= 1)
            pairs += comb(m, 2)
            P2 += comb(m - mk, 2)
            if mk:
                PKR += m - 1
            else:
                O += m - 1
    ok(f"{name}: J*d = P_KR + O", J * d == PKR + O)
    ok(f"{name}: P2 + P_KR = Summe C(m,2) <= q*J*d/2", P2 + PKR == pairs and 2 * pairs <= q * J * d)
    # Loecher von K
    def nbrs(x):
        for i in range(n):
            for a in range(q):
                if a != x[i]:
                    yield x[:i] + (a,) + x[i + 1:]
    ballK = set(K)
    for k in K:
        ballK.update(nbrs(k))
    ok(f"{name}: K-Kugeln disjunkt", len(ballK) == len(K) * (q * q + q - 1))
    nhol = q**n - len(ballK)
    ok(f"{name}: Lochzahl", nhol == U * (q * q + q - 1) - (q - 1) * B)
    ok(f"{name}: R in Loechern", not (Rset & ballK))
    delta = {}
    cR = Counter()
    X = 0
    for r in R:
        dl = sum(1 for F in flats_of[r] if any(s in Kset for s in F))
        delta[r] = dl
        h = 0
        for x in nbrs(r):
            if x not in ballK:
                h += 1
                cR[x] += 1
        ok(f"{name}: h = n(q-1) - 2 delta", h == n * (q - 1) - 2 * dl)
        X += h
    ok(f"{name}: Summe delta = P_KR", sum(delta.values()) == PKR)
    ok(f"{name}: Loch-Nachbarn von R nicht in R", not (set(cR) & Rset))
    N = nhol - len(R)
    ok(f"{name}: N = (q-1)(nU-B) - d", N == (q - 1) * (n * U - B) - d)
    sumC2 = sum(comb(c, 2) for c in cR.values())
    ok(f"{name}: Summe C(c,2) <= 2 P2", sumC2 <= 2 * P2)
    ok(f"{name}: Jensen 4 P2 N >= X (X - N)", 4 * P2 * N >= X * (X - N))
    ok(f"{name}: F2 roh: 2 q J d N >= X (X - N)", 2 * q * J * d * N >= X * (X - N))
    ok(f"{name}: X >= n(q-1)U - 2nd", X >= n * (q - 1) * U - 2 * n * d)
    f2 = None
    if (q - 1) * B > 2 * n * d and n * U > B:
        lhs = 2 * q * J * d * (q - 1) * (n * U - B)
        rhs = ((q - 1) * n * U - 2 * n * d) * ((q - 1) * B - 2 * n * d)
        ok(f"{name}: F2 geschlossen", lhs >= rhs)
        f2 = Fr(rhs, 2 * q * J * (q - 1) * (n * U - B) * Q)
    # Wuerfeldefekte, Lemma E, (E1)
    cubeK = Counter()
    for k in K:
        for T in combinations(range(n), 3):
            cubeK[(T, drop(k, T))] += 1
    def udef(T, y):
        return q - cubeK.get((T, y), 0)
    cubeS = Counter()
    for r in S:
        for T in combinations(range(n), 3):
            cubeS[(T, drop(r, T))] += 1
    ok(f"{name}: Summe Wuerfelueberschuss = C(n,3) d",
       sum(v - q for v in cubeS.values()) == comb(n, 3) * d and len(cubeS) == comb(n, 3) * q**(q - 1))
    sum_uk = sum(udef(T, y) * (v - q) for (T, y), v in cubeS.items())
    sum_k = comb(n, 3) * d
    free = {r: {dr for dr, F in zip(dirs, flats_of[r]) if not any(s in Kset for s in F)} for r in R}
    # Lemma E an jeder Flaeche mit mindestens zwei Zeilen; Y(F) und Zahl der armen Paare je Flaeche
    # (r, j) heisst arm, wenn delta_j(r) < q/2
    dj = {r: [sum(1 for l in range(n) if l != j and tuple(sorted((j, l))) not in free[r]) for j in range(n)] for r in R}
    ok(f"{name}: Summe delta_j = 2 P_KR", sum(map(sum, dj.values())) == 2 * PKR)
    sum_mY = 0
    wpoor = 0
    for (i, j) in dirs:
        for F in flat[(i, j)].values():
            if len(F) < 2:
                continue
            RF = [r for r in F if r in Rset]
            Y = 0
            for l in range(n):
                if l in (i, j):
                    continue
                T = tuple(sorted((i, j, l)))
                u = udef(T, drop(F[0], T))
                fj = sum(1 for r in RF if tuple(sorted((j, l))) in free[r])
                fi = sum(1 for r in RF if tuple(sorted((i, l))) in free[r])
                ok(f"{name}: Lemma E", fj <= u and fi <= u)
                Y += min(len(RF), u)
            bi = sum(1 for r in RF if 2 * dj[r][i] < q)
            bj = sum(1 for r in RF if 2 * dj[r][j] < q)
            ok(f"{name}: arme Zeilen je Flaeche und Achse <= 2Y/q", q * bi <= 2 * Y and q * bj <= 2 * Y)
            sum_mY += (len(F) - 1) * Y
            wpoor += (len(F) - 1) * (bi + bj)
    ok(f"{name}: Summe (m-1) Y <= 3 Summe u k", sum_mY <= 3 * sum_uk)
    # Guthaben je Zeile und Achse (N14), exakt
    cov = Counter()
    for r in S:
        cov[r] += 1
        for x in nbrs(r):
            cov[x] += 1
    H0 = q**n - len(cov)
    total_g = Fr(0)
    gK = Fr(0)
    gGood = Fr(0)
    gPoor = Fr(0)
    ngood = 0
    for p in S:
        for j in range(n):
            gj = Fr(0)
            for a in range(q):
                if a != p[j]:
                    gj += 1 - Fr(1, cov[p[:j] + (a,) + p[j + 1:]])
            wj = sum(len(F) - 1 for dr, F in zip(dirs, flats_of[p]) if j in dr)
            ok(f"{name}: g_j <= min(q-1, w_j/2)", gj <= q - 1 and 2 * gj <= wj)
            total_g += gj
            if p in Kset:
                gK += gj
            elif 2 * dj[p][j] >= q:
                gGood += gj
                ngood += 1
            else:
                gPoor += gj
    ok(f"{name}: N14 Summe g", total_g == (q - 1) * B + (q * q + q - 1) * d + H0)
    ok(f"{name}: Guthaben an K <= P_KR", gK <= PKR)
    ok(f"{name}: gute Paare <= 4 P_KR/q", q * ngood <= 4 * PKR)
    ok(f"{name}: Guthaben guter Paare <= (q-1) mal Anzahl", gGood <= (q - 1) * ngood)
    ok(f"{name}: Guthaben armer Paare <= (2/q) Summe (m-1) Y", 2 * gPoor <= wpoor and q * wpoor <= 4 * sum_mY)
    e1 = PKR + Fr(4 * (q - 1) * PKR, q) + Fr(2 * sum_mY, q)
    ok(f"{name}: (E1)", total_g <= e1)
    e2 = 5 * PKR + Fr(6 * sum_uk, q)
    ok(f"{name}: (E2)", (q - 1) * B <= e2)
    uall = q - min(cubeK.values()) if len(cubeK) == comb(n, 3) * q**(q - 1) else q
    ok(f"{name}: F4a", (q - 1) * B <= (2 * uall + 5) * J * d)
    CS = Fr(d, Q)
    gam = Fr(n * U - B, B)
    if show:
        print(f"{name}: |S|={len(S)} d/Q={float(CS):.3f} |K|={len(K)} U={U} gamma={float(gam):.3f} "
              f"P_KR/Jd={float(Fr(PKR, J * d)):.3f} F2: d/Q>={'-' if f2 is None else format(float(f2), '.3f')} | "
              f"jeder Teilcode <= {len(S) - nu} = {float(Fr(len(S) - nu, B)):.3f} B")
        print(f"    Guthaben/((q-1)B): gesamt={float(total_g / ((q - 1) * B)):.3f} an K={float(gK / ((q - 1) * B)):.3f} "
              f"gute Paare={float(gGood / ((q - 1) * B)):.3f} arme Paare={float(gPoor / ((q - 1) * B)):.3f} | "
              f"(E1) rechts/links={float(e1 / total_g):.3f} (E2) rechts/links={float(e2 / ((q - 1) * B)):.3f}")
        print(f"    Wuerfeldefekt: max={uall} Mittel={float(Fr(q * U, B)):.3f} nach k gewichtet={float(Fr(sum_uk, sum_k)):.3f} "
              f"| F4a: d/Q >= {float(Fr((q - 1) * B, (2 * uall + 5) * J * Q)):.3f}")
    return dict(K=K, R=R, d=d, PKR=PKR, O=O, U=U)


def part_a():
    print("Teil A: F2, Lemma E, (E1) an geradeneinfachen blockierenden Mengen (K gierig, wenn nicht angegeben)")
    inputs = [
        ("CA(33;3,5,3)", 3, MOD / "CA_33_3_5_3_s1.txt"),
        ("CA(34;3,5,3)", 3, MOD / "CA_34_3_5_3_s1.txt"),
        ("CA(35;3,5,3)", 3, FZ / "streifen_reparatur_dot/CA35.txt"),
        ("CA(36;3,5,3)", 3, MOD / "CA_36_3_5_3_s1.txt"),
        ("CA(40;3,5,3)", 3, MOD / "CA_40_3_5_3_s1.txt"),
        ("CA(45;3,5,3)+", 3, FZ / "streifen_reparatur_dot/CA45-plus.txt"),
        ("CA(45;3,5,3)-", 3, FZ / "streifen_reparatur_dot/CA45-minus.txt"),
        ("CA(328;4,6,4)", 4, FZ / "nachopt464/out/CA_328_4_6_4_start_c0.txt"),
        ("CA(340;4,6,4)", 4, FZ / "konstruktiv464/out/best_fam2_d2n0_B85_340.txt"),
        ("CA(380;4,6,4)", 4, MOD / "CA_380_4_6_4_s1.txt"),
        ("CA(4250;5,7,5)", 5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
    ]
    for name, q, path in inputs:
        analyse(name, q, load(path))
    for q in (3, 4, 5):
        S = thinned_parity(q, SEED + q)
        analyse(f"ausgeduennt q={q} N={len(S)}", q, S)


# ---------------------------------------------------------------- Teil B

IRRED = {4: (2, [1, 1, 1]), 8: (2, [1, 1, 0, 1]), 9: (3, [1, 0, 1])}


def field(Qf):
    """Additions- und Multiplikationstafel von GF(Qf), Elemente 0..Qf-1."""
    a = np.arange(Qf)
    if Qf not in IRRED:
        assert all(Qf % r for r in range(2, Qf))
        return (a[:, None] + a[None, :]) % Qf, (a[:, None] * a[None, :]) % Qf
    p, poly = IRRED[Qf]
    m = len(poly) - 1
    dec = lambda v: [(v // p**k) % p for k in range(m)]
    enc = lambda c: sum(int(c[k]) * p**k for k in range(m))
    add = np.zeros((Qf, Qf), dtype=np.int64)
    mul = np.zeros((Qf, Qf), dtype=np.int64)
    for x in range(Qf):
        for y in range(Qf):
            cx, cy = dec(x), dec(y)
            add[x, y] = enc([(u + v) % p for u, v in zip(cx, cy)])
            prod = [0] * (2 * m - 1)
            for i, u in enumerate(cx):
                for j, v in enumerate(cy):
                    prod[i + j] = (prod[i + j] + u * v) % p
            for k in range(2 * m - 2, m - 1, -1):
                c = prod[k]
                if c:
                    for t in range(m + 1):
                        prod[k - m + t] = (prod[k - m + t] - c * poly[t]) % p
            mul[x, y] = enc(prod[:m])
    for x in range(1, Qf):
        assert (mul[x] == 1).sum() == 1
    return add, mul


def words(q, n):
    idx = np.arange(q**n, dtype=np.int64)
    return np.stack([(idx // q**(n - 1 - i)) % q for i in range(n)], axis=1)


def trace_family(q, Qf, alph, cols):
    """Syndrom jedes Worts von alph^n unter H mit Spalten (1,t) bzw. (0,1) fuer 'inf'."""
    n = q + 2
    assert len(cols) == n and len(set(cols)) == n and len(set(alph)) == q
    add, mul = field(Qf)
    W = words(q, n)
    A = np.array(alph, dtype=np.int64)
    s1 = np.zeros(len(W), dtype=np.int64)
    s2 = np.zeros(len(W), dtype=np.int64)
    for i, t in enumerate(cols):
        x = A[W[:, i]]
        if t == "inf":
            s2 = add[s2, x]
        else:
            s1 = add[s1, x]
            s2 = add[s2, mul[x, t]]
    return W, s1 * Qf + s2


def sub_ids(W, q, idx):
    n = W.shape[1]
    out = np.zeros(len(W), dtype=np.int64)
    for c in range(n):
        if c not in idx:
            out = out * q + W[:, c]
    return out


TRACES = [
    (3, 4, [1, 2, 3], [0, 1, 2, 3, "inf"], "F*"),
    (3, 5, [0, 1, 2], [0, 1, 2, 3, 4], "{0,1,2}"),
    (3, 5, [0, 1, 3], [0, 1, 2, 3, "inf"], "{0,1,3}, mit inf"),
    (3, 7, [1, 2, 4], [0, 1, 2, 3, 4], "Quadrate"),
    (4, 5, [1, 2, 3, 4], [0, 1, 2, 3, 4, "inf"], "F*"),
    (4, 7, [0, 1, 2, 3], [0, 1, 2, 3, 4, 5], "{0,1,2,3}"),
    (4, 7, [0, 1, 2, 4], [0, 1, 2, 3, 4, "inf"], "{0,1,2,4}, mit inf"),
    (4, 8, [0, 1, 2, 3], [0, 1, 2, 3, 4, 5], "F_2-Unterraum"),
    (4, 9, [1, 2, 4, 8], [0, 1, 2, 3, 4, 5], "{1,2,4,8}"),
    (5, 7, [0, 1, 2, 3, 4], [0, 1, 2, 3, 4, 5, 6], "{0..4}"),
    (5, 7, [1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, "inf"], "{1..5}, mit inf"),
    (5, 8, [0, 1, 2, 3, 4], [0, 1, 2, 3, 4, 5, 6], "{0..4}"),
    (5, 9, [0, 1, 2, 3, 4], [0, 1, 2, 3, 4, 5, 6], "{0..4}"),
    (5, 11, [1, 3, 4, 5, 9], [0, 1, 2, 3, 4, 5, 6], "Quadrate"),
    (6, 7, [1, 2, 3, 4, 5, 6], [0, 1, 2, 3, 4, 5, 6, "inf"], "F*"),
    (6, 8, [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, 6, 7], "{0..5}"),
    (6, 9, [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, 6, 7], "{0..5}"),
    (6, 11, [0, 1, 2, 3, 4, 5], [0, 1, 2, 3, 4, 5, 6, 7], "{0..5}"),
]


def part_b():
    print("Teil B: Spuren von MDS-Codes (Satz F1); je Familie die groesste und die kleinste Faser")
    print("  q Q' Alphabet | |K| U0 | max f, f*, J | max Wuerfeldefekt, 2(Q'-q) | |R| >= , d >= , d/B >=")
    cache = {}
    for q, Qf, alph, cols, label in TRACES:
        n = q + 2
        J = comb(n, 2)
        B = q**q
        W, syn = trace_family(q, Qf, alph, cols)
        if q not in cache:
            cache.clear()
            cache[q] = ({dr: sub_ids(W, q, dr) for dr in combinations(range(n), 2)},
                        {T: sub_ids(W, q, T) for T in combinations(range(n), 3)})
        fid, cid = cache[q]
        sizes = np.bincount(syn, minlength=Qf * Qf)
        ok(f"B {q},{Qf}: Fasern zerlegen", int(sizes.sum()) == q**n)
        fstar = max(n * (Qf - q), (n - 1) * (Qf - q + 1))
        order = np.argsort(-sizes, kind="stable")
        for s in (int(order[0]), int(order[-1])):
            inK = syn == s
            size = int(inK.sum())
            if size == 0:
                continue
            f = np.zeros(len(W), dtype=np.int64)
            for dr, ids in fid.items():
                occ = np.bincount(ids[inK], minlength=q**(n - 2))
                ok(f"B {q},{Qf},{s}: Mindestabstand 3", int(occ.max()) <= 1)
                f += occ[ids] == 0
            fmax = int(f[~inK].max())
            ok(f"B {q},{Qf},{s}: max f <= min(f*, J)", fmax <= min(fstar, J))
            umax = 0
            for T, ids in cid.items():
                occ = np.bincount(ids[inK], minlength=q**(n - 3))
                umax = max(umax, q - int(occ.min()))
            ok(f"B {q},{Qf},{s}: Wuerfeldefekt <= 2(Q'-q)", umax <= 2 * (Qf - q))
            U0 = B - size
            rmin = -(-J * U0 // fmax)
            print(f"  {q} {Qf:2d} {label:18s} | {size:6d} {U0:6d} | {fmax:3d} {fstar:3d} {J:3d} | "
                  f"{umax:2d} {2 * (Qf - q):2d} | {rmin:6d} {rmin - U0:6d} {(rmin - U0) / B:.3f}")


# ---------------------------------------------------------------- Teil C

def part_c():
    print("Teil C: Ergaenzungen aus witness/ (K = Faser, R von solve.py)")
    wdir = HERE / "witness"
    for kf in sorted(wdir.glob("*_K.txt")):
        stem = kf.name[:-6]
        K = load(kf)
        q = len(K[0]) - 2
        B = q**q
        for rf in sorted(wdir.glob(stem + "_R_*.txt")):
            R = load(rf)
            ok(f"C {rf.name}: K und R disjunkt", not (set(K) & set(R)))
            res = analyse(f"{rf.name[:-4]}", q, K + R, K=K, show=True)
            if res is None:
                # nicht geradeneinfach: nur Deckung pruefen
                S = K + R
                n = q + 2
                good = all(len({drop(r, dr) for r in S}) == B for dr in combinations(range(n), 2))
                ok(f"C {rf.name}: blockierend", good)
                print(f"    {rf.name}: |K|={len(K)} |R|={len(R)} N={len(S)} blockierend={good} (nicht geradeneinfach)")
            else:
                print(f"    {rf.name}: |K|={len(K)} |R|={len(R)} N={len(K) + len(R)} d={res['d']} P_KR={res['PKR']} O={res['O']}")


if __name__ == "__main__":
    part_a()
    part_b()
    part_c()
    print(f"Kontrollen: {CHECKS[0]}, fehlgeschlagen: {CHECKS[1]}")
