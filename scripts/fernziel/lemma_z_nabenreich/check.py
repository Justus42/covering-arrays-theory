#!/usr/bin/env python3
"""Nachrechnung zu docs/fernziel/LEMMA_Z_NABENREICH_FABLE.md.

Teil A: exakte Kontrollen der Saetze N14-N18 an geradeneinfachen blockierenden
        Mengen in [q]^(q+2) (vorhandene Arrays und ausgeduennte Paritaetsmengen).
Teil B: Hamming-Fasern (Nr. 141) als Fast-Codes: Groessen, Mindestabstand,
        Zahl K-freier Richtungen je Wort, Untergrenze fuer jede Ergaenzung.
Teil C: Nabenstatistik des L_4-Zeugen (Nr. 314): Schnitttypen P und H
        aufgezaehlt, Ungleichung (N-W) in fuehrender Ordnung ausgewertet.

Ganze Zahlen und Brueche; Gleitkomma nur in der Anzeige. Keine Suche.
"""
import sys
from collections import Counter, defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb, isqrt
from pathlib import Path
from random import Random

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
    ("CA(340;4,6,4)", 4, FZ / "konstruktiv464/out/best_fam2_d2n0_B85_340.txt"),
    ("CA(380;4,6,4)", 4, MOD / "CA_380_4_6_4_s1.txt"),
    ("CA(420;4,6,4)", 4, MOD / "CA_420_4_6_4_s1.txt"),
    ("CA(4250;5,7,5)", 5, ROOT / "results/phase7/CA_4250_5_7_5.txt"),
]
SEED = 20261223
CHECKS = Counter()


def ok(name, cond):
    CHECKS[name] += 1
    if not cond:
        raise AssertionError(name)


def load(path):
    return sorted({tuple(map(int, ln.split())) for ln in path.read_text().splitlines() if ln.strip()})


def drop(r, i, j):
    return r[:i] + r[i + 1:j] + r[j + 1:]


def thinned_parity(q, seed):
    """{x : Summe = 0 mod q}, gierig ausgeduennt (bleibt blockierend, geradeneinfach)."""
    n = q + 2
    S = [x + ((-sum(x)) % q,) for x in product(range(q), repeat=n - 1)]
    dirs = list(combinations(range(n), 2))
    cnt = [Counter(drop(r, i, j) for r in S) for i, j in dirs]
    Random(seed).shuffle(S)
    keep = []
    for r in S:
        keys = [drop(r, i, j) for i, j in dirs]
        if all(c[k] > 1 for c, k in zip(cnt, keys)):
            for c, k in zip(cnt, keys):
                c[k] -= 1
        else:
            keep.append(r)
    return sorted(keep)


def analyse(name, q, S):
    n = q + 2
    B = q ** q
    Q = q ** (q - 2)
    J = comb(n, 2)
    N = len(S)
    d = N - B
    dirs = list(combinations(range(n), 2))
    Sset = set(S)
    # blockierend, geradeneinfach
    flat = {e: defaultdict(list) for e in dirs}
    for idx, r in enumerate(S):
        for e in dirs:
            flat[e][drop(r, *e)].append(idx)
    blocking = all(len(flat[e]) == B for e in dirs)
    simple = all(len({r[:i] + r[i + 1:] for r in S}) == N for i in range(n))
    if not (blocking and simple):
        return None
    # Ueberdeckung
    cov = Counter()
    for r in S:
        for i in range(n):
            for a in range(q):
                if a != r[i]:
                    cov[r[:i] + (a,) + r[i + 1:]] += 1
    ok("x in S hat keinen Nachbarn in S", not any(x in Sset for x in cov))
    H0 = q ** n - N - len(cov)
    rhs = (q - 1) * B + (q * q + q - 1) * d + H0
    ok("Summe (cov-1) ueber cov>=1", sum(c - 1 for c in cov.values()) == rhs)
    Wc = sum(comb(c - 1, 2) for c in cov.values())
    G = sum((q - len(v)) * (len(v) - 1) for e in dirs for v in flat[e].values())
    n2x2 = sum(len(v) * (len(v) - 1) for e in dirs for v in flat[e].values())
    ok("Lochbilanz Nr. 306", n2x2 == rhs + Wc)
    ok("Fensterbilanz d(q^3+q^2+2)/2 = (q-1)B + H0 + Wc + G",
       d * (q ** 3 + q * q + 2) == 2 * ((q - 1) * B + H0 + Wc + G))
    # Flaechengroesse je Zeile und Richtung
    m = [dict() for _ in S]
    for e in dirs:
        for v in flat[e].values():
            for idx in v:
                m[idx][e] = len(v)
    # N14: Guthaben je Zeile
    credit = []
    for r in S:
        c = Fr(0)
        for i in range(n):
            for a in range(q):
                if a != r[i]:
                    c += 1 - Fr(1, cov[r[:i] + (a,) + r[i + 1:]])
        credit.append(c)
    ok("N14 Guthaben-Identitaet", sum(credit) == rhs)
    ok("N14 Guthaben <= min(deg2, n(q-1))",
       all(c <= min(sum(m[idx][e] - 1 for e in dirs), n * (q - 1)) for idx, c in enumerate(credit)))
    CS = Fr(d, Q)
    thr = sorted({1, 2, q - 1} | ({int((q - 4) / CS)} if (q - 4) / CS >= 1 else set()))
    out = {}
    for m0 in thr:
        D = [[0] * n for _ in S]
        t = [0] * N
        light = [0] * N
        for idx in range(N):
            for e in dirs:
                mm = m[idx][e]
                if mm > m0:
                    D[idx][e[0]] += 1
                    D[idx][e[1]] += 1
                    t[idx] += 1
                elif mm >= 2:
                    light[idx] += mm - 1
        L2 = sum(light)
        e_ = [sum(Fr(x, x + 1) for x in D[idx]) for idx in range(N)]
        Ih = sum(t)
        E = sum(e_)
        ok("N15 je Zeile: Guthaben <= leichte Paare + (q-1) e(p)",
           all(credit[idx] <= light[idx] + (q - 1) * e_[idx] for idx in range(N)))
        ok("N15 Saettigung", (q - 1) * E + L2 >= rhs)
        ok("N15 e(p) <= min(t, v, n)",
           all(e_[idx] <= min(t[idx], sum(1 for x in D[idx] if x), n) for idx in range(N)))
        ok("N15 leichte Paare <= m0 * Ueberschuss", L2 <= m0 * J * d)
        # N16
        for idx in range(N):
            A = sum(comb(x, 2) for x in D[idx])
            ok("N16 C(t,2) <= (n/4)(A+t)", 4 * comb(t[idx], 2) <= n * (A + t[idx]))
            if A == 0:
                ok("N16 verlustfrei => Paarung, t <= n/2", 2 * t[idx] <= n and e_[idx] == t[idx])
        # Kappung
        for lam in (Fr(1, 2), 1, 2, 4):
            low = sum(t[idx] for idx in range(N) if t[idx] <= lam * n)
            ok("N15b Kappung", low >= E - Fr(Ih) / lam)
        smin = sum(min(x, n) for x in t)
        ok("Summe min(t,n) >= Summe e", smin >= E)
        ok("(N-W) Summe t^2 <= 2n I_h + 2J (I_h - Summe min(t,n))",
           sum(x * x for x in t) <= 2 * n * Ih + 2 * J * (Ih - smin))
        out[m0] = (Ih, E, L2, max(t), sum(t[idx] - e_[idx] for idx in range(N)))
    # N17: drei (bzw. fuenf) Ankerpaare, maximale Matchings, Restcode
    anchors = [(0, 1), (2, 3), (4, 5)] if n >= 6 else [(0, 1), (1, 2), (2, 3), (3, 4), (0, 4)]
    ok("jede Richtung meidet ein Ankerpaar", all(any(not set(e) & set(a) for a in anchors) for e in dirs))
    R = set()
    nus = []
    for a in anchors:
        used = set()
        nu = 0
        for e in dirs:
            if set(e) & set(a):
                continue
            for v in flat[e].values():
                free = [i for i in v if i not in used]
                for k in range(0, len(free) - 1, 2):
                    used.add(free[k])
                    used.add(free[k + 1])
                    nu += 1
        # maximal: kein Konfliktpaar ganz ausserhalb von used
        ok("Matching maximal", all(sum(1 for i in v if i not in used) <= 1
                                   for e in dirs if not set(e) & set(a) for v in flat[e].values()))
        nus.append(nu)
        R |= used
    Kidx = [i for i in range(N) if i not in R]
    ok("N17 Rest ist Code mit Mindestabstand 3",
       all(sum(1 for i in v if i not in R) <= 1 for e in dirs for v in flat[e].values()))
    ok("N17 |K| >= |S| - 2 Summe nu", len(Kidx) >= N - 2 * sum(nus))
    U = B - len(Kidx)
    ok("Lemma 5a: |K| <= q^(q+1)/(q+1)", len(Kidx) * (q + 1) <= q ** (q + 1))
    # N18
    for e in dirs:
        notalone = sum(1 for v in flat[e].values() if len(v) >= 2 for i in v if i in R)
        ok("N18a: hoechstens 2d Zeilen von R nicht allein", notalone <= 2 * d)
    f = {}
    for i in R:
        f[i] = sum(1 for e in dirs if not any(j not in R for j in flat[e][drop(S[i], *e)]))
    ok("N18d Deckung: Summe f >= J U", sum(f.values()) >= J * U)
    for den in (2, 4):
        delta = Fr(1, den)
        ok("N18d: fast freie Woerter", sum(1 for v in f.values() if v >= (1 - delta) * J) >= U - (1 - delta) * d / delta)
    Kset = {S[i] for i in Kidx}
    for x, c in cov.items():
        rn = kn = 0
        for i in range(n):
            for a in range(q):
                if a != x[i]:
                    y = x[:i] + (a,) + x[i + 1:]
                    if y in Kset:
                        kn += 1
                    elif y in Sset:
                        rn += 1
        ok("N18b: hoechstens ein K-Nachbar", kn <= 1 and kn + rn == c)
    heavy_at_K = sum(1 for i in Kidx for e in dirs if m[i][e] >= 2)
    nflat = sum(1 for e in dirs for v in flat[e].values() if len(v) >= 2)
    ok("N18c: je Mehrpunktflaeche hoechstens eine K-Zeile", heavy_at_K <= nflat)
    exact = None
    if N <= 50:
        exact = max_code(S, flat, dirs, J, B, d)
    return dict(name=name, q=q, N=N, d=d, CS=CS, H0=H0, Wc=Wc, G=G, rhs=rhs, out=out,
                nus=nus, K=len(Kidx), R=len(R), U=U, B=B, Q=Q, J=J, n=n, exact=exact)


def max_code(S, flat, dirs, J, B, d):
    """Groesster Teilcode mit Mindestabstand 3 (exakt, Verzweigen und Beschraenken), dazu die Deckung durch den Rest."""
    N = len(S)
    adj = [0] * N
    for e in dirs:
        for v in flat[e].values():
            for i in v:
                for j in v:
                    if i != j:
                        adj[i] |= 1 << j
    best = [0, 0]

    def bk(cand, chosen, size):
        if size + bin(cand).count("1") <= best[0]:
            return
        if not cand:
            best[0], best[1] = size, chosen
            return
        v = cand.bit_length() - 1
        bk(cand & ~adj[v] & ~(1 << v), chosen | (1 << v), size + 1)
        bk(cand & ~(1 << v), chosen, size)

    bk((1 << N) - 1, 0, 0)
    K = {i for i in range(N) if (best[1] >> i) & 1}
    U = B - len(K)
    f = sorted(sum(1 for e in dirs if not any(j in K for j in flat[e][drop(S[i], *e)])) for i in range(N) if i not in K)
    ok("N18d am groessten Teilcode: Summe f >= J U", sum(f) >= J * U)
    ok("N18: |R| = U + d", N - len(K) == U + d)
    return len(K), U, N - len(K), sum(f), J * U, f[0], f[-1]


def part_a():
    print("Teil A: geradeneinfache blockierende Mengen")
    sets = [(nm, q, load(p)) for nm, q, p in INPUTS]
    for q in (3, 4, 5):
        sets.append((f"ausgeduennt q={q}", q, thinned_parity(q, SEED + q)))
    res = []
    for nm, q, S in sets:
        r = analyse(nm, q, S)
        if r is None:
            print(f"  {nm}: nicht geradeneinfach oder nicht blockierend, uebersprungen")
        else:
            res.append(r)
    print("  Menge | N | d/Q | H0/(qB) | Wc/(qB) | G/(qB) | m0 | I_h/B | Summe e/B | Verlust/B | max t | L2/((q-1)B)")
    for r in res:
        q, B = r["q"], r["B"]
        for m0, (Ih, E, L2, tmax, loss) in r["out"].items():
            print(f"  {r['name']} | {r['N']} | {float(r['CS']):.3f} | {r['H0'] / (q * B):.3f} | {r['Wc'] / (q * B):.3f} | "
                  f"{r['G'] / (q * B):.3f} | {m0} | {Ih / B:.3f} | {float(E) / B:.3f} | {float(loss) / B:.3f} | {tmax} | "
                  f"{L2 / ((q - 1) * B):.3f}")
    print("  Menge | nu je Ankerpaar (gierig, maximal) | |R| | |K| | U = B-|K| | |K|/B")
    for r in res:
        print(f"  {r['name']} | {r['nus']} | {r['R']} | {r['K']} | {r['U']} | {r['K'] / r['B']:.3f}")
    print("  Menge | groesster Teilcode |K| (exakt) | U | |R| | Summe f ueber R | J U | min f | max f")
    for r in res:
        if r["exact"]:
            print(f"  {r['name']} | " + " | ".join(str(v) for v in r["exact"]))


# ---------------------------------------------------------------- Teil B
def field(Qf):
    """Additions- und Multiplikationstafel von F_Q fuer Q in {4, 5, 7, 8, 9}."""
    if Qf in (5, 7):
        a = np.arange(Qf)
        return (a[:, None] + a[None, :]) % Qf, (a[:, None] * a[None, :]) % Qf
    if Qf == 4:  # F_2[w]/(w^2+w+1), Element = Bitmuster
        add = np.array([[x ^ y for y in range(4)] for x in range(4)])
        mul = np.zeros((4, 4), dtype=np.int64)
        for x in range(4):
            for y in range(4):
                p = 0
                for b in range(2):
                    if (y >> b) & 1:
                        p ^= x << b
                if p & 4:
                    p ^= 0b111
                mul[x, y] = p
        return add, mul
    raise ValueError(Qf)


def part_b():
    print("Teil B: Hamming-Fasern als Fast-Codes (q = Q-1, n = Q+1)")
    print("  Q | q | Faser | |K| | U = B-|K| | |K|/B | max f | 2q+2 | J | Zeilen jeder Ergaenzung >= | d >= | d/B >=")
    for Qf in (4, 5, 7):
        q, n = Qf - 1, Qf + 1
        B, J = q ** q, comb(n, 2)
        add, mul = field(Qf)
        cols = [(1, a) for a in range(Qf)] + [(0, 1)]
        ok("Spalten paarweise unabhaengig",
           all((mul[u[0], v[1]] != mul[u[1], v[0]]) for u, v in combinations(cols, 2)))
        V = q ** n
        idx = np.arange(V, dtype=np.int64)
        digs = [(idx // q ** (n - 1 - i)) % q for i in range(n)]  # Ziffer 0..q-1 steht fuer Element Ziffer+1
        s1 = np.zeros(V, dtype=np.int64)
        s2 = np.zeros(V, dtype=np.int64)
        for i, (h1, h2) in enumerate(cols):
            x = digs[i] + 1
            s1 = add[s1, mul[x, h1]]
            s2 = add[s2, mul[x, h2]]
        syn = s1 * Qf + s2
        sizes = np.bincount(syn, minlength=Qf * Qf)
        ok("Fasern zerlegen (F_Q*)^n", int(sizes.sum()) == V)
        ok("Nr. 141: groesste Faser >= q^(q+2)/(q+1)^2", int(sizes.max()) * Qf * Qf >= V)
        ok("Lemma 5a an den Fasern", int(sizes.max()) * (q + 1) <= q ** (q + 1))
        dirs = list(combinations(range(n), 2))
        fkeys = {}
        for (i, j) in dirs:
            key = np.zeros(V, dtype=np.int64)
            for l in range(n):
                if l not in (i, j):
                    key = key * q + digs[l]
            fkeys[(i, j)] = key
        for s in sorted({0, int(np.argmax(sizes)), int(np.argmin(sizes))}):
            inK = syn == s
            K = int(inK.sum())
            f = np.zeros(V, dtype=np.int64)
            freeflats = 0
            for e in dirs:
                cnt = np.bincount(fkeys[e][inK], minlength=q ** (n - 2))
                ok("Faser hat Mindestabstand 3 (je Flaeche hoechstens ein Wort)", int(cnt.max()) <= 1)
                free = cnt == 0
                freeflats += int(free.sum())
                f += free[fkeys[e]]
            U = B - K
            covK = np.zeros(V, dtype=np.int64)
            lkeys = []
            for i in range(n):
                key = np.zeros(V, dtype=np.int64)
                for l in range(n):
                    if l != i:
                        key = key * q + digs[l]
                lkeys.append(key)
                covK += np.bincount(key[inK], minlength=q ** (n - 1))[key]
            hole = covK == 0
            ok("Lochzahl q^n - |K|(q^2+q-1)", int(hole.sum()) == V - K * (q * q + q - 1))
            hdeg = np.zeros(V, dtype=np.int64)
            for i in range(n):
                hdeg += np.bincount(lkeys[i][hole], minlength=q ** (n - 1))[lkeys[i]]
            hdeg -= n * hole
            ok("Lochidentitaet f = n + h/2 an jedem Loch", bool(np.all(2 * f[hole] == 2 * n + hdeg[hole])))
            ok("Lochgrad <= 2q", int(hdeg[hole].max()) <= 2 * q)
            ok("K-freie Flaechen: U je Richtung", freeflats == J * U)
            ok("kein K-Wort hat eine K-freie Richtung", int(f[inK].max()) == 0)
            ok("Summe f = q^2 J U", int(f.sum()) == q * q * J * U)
            fmax = int(f.max())
            ok("f(p) <= 2q+2", fmax <= 2 * q + 2)
            need = -(-J * U // fmax)
            dmin = K + need - B
            print(f"  {Qf} | {q} | {s} | {K} | {U} | {K / B:.4f} | {fmax} | {2 * q + 2} | {J} | {need} | {dmin} | {dmin / B:.4f}")
            ok("allgemeine Schranke d >= B(q-2)/(4(q+1))", 4 * (q + 1) * dmin >= B * (q - 2))


# ---------------------------------------------------------------- Teil C
def slice_stats(pts, q):
    P = sorted(set(pts))
    dirs = list(combinations(range(4), 2))
    fl = {e: Counter(drop(r, *e) for r in P) for e in dirs}
    full = sum(1 for e in dirs for c in fl[e].values() if c == q)
    two = sum(1 for e in dirs for c in fl[e].values() if c == 2)
    other = sum(1 for e in dirs for c in fl[e].values() if c not in (1, 2, q))
    dis = adj = 0
    for r in P:
        H = [e for e in dirs if fl[e][drop(r, *e)] == q]
        for e, g in combinations(H, 2):
            if set(e) & set(g):
                adj += 1
            else:
                dis += 1
    simple = all(len({r[:i] + r[i + 1:] for r in P}) == len(P) for i in range(4))
    return len(P), full, two, other, dis, adj, simple


def part_c():
    print("Teil C: Nabenstatistik des L_4-Zeugen (Nr. 314)")
    print("  Typ | q | Punkte | volle Flaechen | Zweierflaechen | getrennte volle Paare | angrenzende volle Paare")
    for q in (5, 7, 8, 9, 11):
        P = [(a, a, b, b) for a in range(q) for b in range(q)] + [(a, b, a, b) for a in range(q) for b in range(q)]
        npts, full, two, other, dis, adj, simple = slice_stats(P, q)
        ok("Typ P", (npts, full, two, other, dis, adj, simple) == (2 * q * q - q, 4 * q, 2 * (q * q - q), 0, 2 * q * q, 4 * q, True))
        print(f"  P | {q} | {npts} | {full} | {two} | {dis} | {adj}")
    for q in (5, 7):
        Hs = [x + ((-sum(x)) % q,) for x in product(range(q), repeat=3)]
        npts, full, two, other, dis, adj, simple = slice_stats(Hs, q)
        ok("Typ H", (npts, full, two, other, dis, adj, simple) == (q ** 3, 6 * q * q, 0, 0, 3 * q ** 3, 12 * q ** 3, True))
        print(f"  H | {q} | {npts} | {full} | {two} | {dis} | {adj}")
    # Kopplung ueber fuenf Spalten: induzierte Vierergraphen der Typen O/D, P, P-Diagonale, H
    allowed = {(0, (0, 0, 0, 0)), (2, (1, 1, 1, 1)), (4, (2, 2, 2, 2)), (6, (3, 3, 3, 3))}
    pairs = list(combinations(range(5), 2))
    good = []
    for mask in range(1 << 10):
        E = [pairs[i] for i in range(10) if mask >> i & 1]
        types = set()
        for vs in combinations(range(5), 4):
            es = [e for e in E if e[0] in vs and e[1] in vs]
            types.add((len(es), tuple(sorted(sum(v in e for e in es) for v in vs))))
        if types <= allowed:
            good.append(len(E))
    ok("fuenf Spalten: Nabengraph leer oder vollstaendig", sorted(good) == [0, 10])
    print(f"  Graphen auf 5 Ecken, deren Vierergraphen alle leer, 2K2, C4 oder K4 sind: Kantenzahlen {sorted(good)}")
    print("  (N-W) am Zeugen, konservativ (y = x/2, D mit 6 q^2 Zweierflaechen, Term mit d weggelassen):")
    print("  q | I_h/B | Summe t^2/(q^2 B) | rechte Seite/(q^2 B) | verletzt | Nabenanteil bei t = q >=")
    for q in (64, 100, 400, 10 ** 4, 10 ** 6):
        n, J = q + 2, comb(q + 2, 2)
        r = isqrt(q)
        a = 3 + Fr(12, r)
        x = a / q ** 2
        y = x / 2
        z = x * r / ((n - (r + 3)) * q * q)
        # alles in Einheiten von B = q^2 Q
        Ih = J * q * (x * Fr(2, 3 * q) + z)
        Wdis = Fr(comb(n, 4), q * q) * (x * 2 * q * q + z * 3 * q ** 3)
        Wadj = Fr(comb(n, 4), q * q * (n - 3)) * (x * 4 * q + z * 12 * q ** 3)
        L2 = Fr(J, 6 * q * q) * 2 * (x * 2 * (q * q - q) + y * 6 * q * q)
        lhs = Ih + 2 * (Wdis + Wadj)
        rhs = 2 * n * Ih + 2 * J * (Ih - 1 + L2 / (q - 1))
        hub = (lhs - q * Ih) / J / Ih
        print(f"  {q} | {float(Ih):.4f} | {float(lhs) / q ** 2:.4f} | {float(rhs) / q ** 2:.4f} | {lhs > rhs} | {float(hub):.4f}")
        if q >= 400:
            ok("(N-W) am Zeugen verletzt", lhs > rhs)
            ok("Zeuge: Naben bei t = q tragen mehr als die Haelfte", hub > Fr(1, 2))


def main():
    part_a()
    part_b()
    part_c()
    print("Kontrollen:")
    for k in sorted(CHECKS):
        print(f"  {CHECKS[k]:>8} x {k}")
    print(f"Summe: {sum(CHECKS.values())} Einzelkontrollen, keine schlaegt fehl")


if __name__ == "__main__":
    main()
