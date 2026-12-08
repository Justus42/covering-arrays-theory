#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026) zu R3_TQ_M3_ABSCHLUSS_CHATGPT.md (A2) und
R3_TQ_FLAECHENTREU_CHATGPT.md (B2). Nutzt stats() aus r3r4_tq_m3_abnahme.py.

A2-1: L1, L2, L3, L4 (jede Schwelle L) an Zufallsmengen und q = 3 vollstaendig (k <= 3).
A2-2: L5 numerisch fuer q = 6..60, alle k (k >= 3q ueber L2).
A2-3: endliche Schranke b'_q (L8) fuer q = 3..7 exakt, dazu Verlauf fuer grosse q.
A2-4: allgemeines Scheinkonto (A1-A4) mit sechs Achsenvertauschungen, auch T > 0 und r_S > 0.
B2-1: F1, F2 an echten lochfreien Mengen (q = 3, n = 5; q = 4, n = 6).
B2-2: Produktlemma vollstaendig fuer s = 2 (q = 3, 4).
B2-3: Rollenzahlen der drei Scheinkonten gegen F4/F6; F5-Schwelle.
"""
import os
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import ceil, comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r3r4_tq_m3_abnahme import stats, S0, S2, Sstar, fill_planes  # noqa: E402

AX = range(3)


def degrees(S, q):
    out = []
    for c in AX:
        u, v = [i for i in AX if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            out.append((len({p[u] for p in pts}), len({p[v] for p in pts}), len(pts)))
    return out


def check_L(S, q):
    st = stats(S, q)
    if st["e"]:
        return []
    k, X, W = st["k"], st["X"], st["W"]
    bad = []
    if not X <= 3 * k * (k + 1):
        bad.append("L1")
    if not 2 * W <= 3 * q * (q + k):
        bad.append("L2")
    h = min(q, k + 1)
    deg = degrees(S, q)
    for L in range(1, q + 1):
        H = sum(1 for a, b, m in deg if min(a, b) > L)
        H0 = min(3 * q, (3 * k) // L) if k > 0 else 0
        if H > H0:
            bad.append("L3")
        if not 2 * X <= 6 * L * k + 2 * h * (q + k) + h * H0 * (H0 - 1):
            bad.append("L4")
    return bad


def u_bound(q, k, Lset=None):
    h = min(q, k + 1)
    w = min(Fr(3 * k * (k + 1)), Fr(3 * q * (q + k), 2))
    for L in (Lset or range(1, q + 1)):
        H = min(3 * q, (3 * k) // L)
        w = min(w, 3 * L * k + h * (q + k) + Fr(h * H * (H - 1), 2))
    return w


def bprime(q, kmax=None, Lset=None):
    best = None
    for k in range(1, (kmax or q ** 3 - q) + 1):
        val = max(Fr(q * q - 1, 2 * q * q), Fr(q, q + 2) * (3 - u_bound(q, k, Lset) / (q * k)))
        if best is None or val < best[0]:
            best = (val, k)
    return best


def perm_set(S, pi):
    return {tuple(p[pi[i]] for i in AX) for p in S}


def mixed_account(q, profs):
    """profs: Liste (S, b), b durch 6 teilbar. Rechnet A1-A4 exakt nach."""
    n, B = q + 2, q ** q
    J, M = comb(n, 2), B // q
    st0 = stats(S0(q), q)
    blocks = [(b, [stats(perm_set(S, pi), q) for pi in permutations(AX)]) for S, b in profs]
    D0 = sum(b * sts[0]["k"] for b, sts in blocks)
    a0 = sum(b for b, _ in blocks)
    z = sum(b * sts[0]["Z"] for b, sts in blocks)
    t = sum(b * sts[0]["T"] for b, sts in blocks)
    l = sum(b * (sum(sts[0]["proj"]) - 3 * q) for b, sts in blocks)
    rbar = Fr(z, q * D0) + Fr(3 * t, n * D0)
    F = q * J * (1 - rbar / 3) + q + 1 - Fr(q * n * l, 3 * D0)
    if F <= 0:
        return None, "F <= 0"
    m = ceil(Fr((q - 1) * B) / (F * D0))
    d, a = m * D0, m * a0
    if a > M:
        return None, f"a_* = {a} > M = {M}"
    N = B + d

    def agg(fn):
        return sum(Fr(m * b, 6) * sum(fn(s) for s in sts) for b, sts in blocks) + (M - a) * fn(st0)

    ok = []
    ok.append(("Sum k = d", agg(lambda s: s["k"]) == d))
    tri = comb(n, 3)
    X = agg(lambda s: s["X"]) * Fr(tri, q)
    Z = agg(lambda s: s["Z"]) * Fr(tri, q)
    U3 = agg(lambda s: s["T"]) * tri
    proj = [agg(lambda s, i=i: s["proj"][i] - q) for i in AX]
    ok.append(("Projektionsueberschuss je Richtung gleich", len(set(proj)) == 1))
    P1 = n * proj[0]
    cnt = {mask: agg(lambda s, mk=mask: s["dirs"].get(mk, 0))
           for r in range(4) for mask in combinations(AX, r)}
    A = [sum(c for mk, c in cnt.items() if i in mk) for i in AX]
    H = [sum(c for mk, c in cnt.items() if set(pr) <= set(mk)) for pr in combinations(AX, 2)]
    K = cnt[(0, 1, 2)]
    ok.append(("Einzel- und Paarmomente symmetrisch", len(set(A)) == 1 and len(set(H)) == 1))
    V = {n: K, 2: J * (H[0] - K), 1: n * (A[0] - (n - 1) * (H[0] - K) - K)}
    V[0] = q ** n - N - sum(V.values())
    ok.append(("V_j ganz >= 0", all(Fr(v).denominator == 1 and v >= 0 for v in V.values())))
    G = comb(n - 1, 2) * V[n]
    ok.append(("Momente 1-3", sum(D * v for D, v in V.items()) == q * (n * B + P1) - n * N
               and sum(comb(D, 2) * v for D, v in V.items()) == X
               and sum(comb(D, 3) * v for D, v in V.items()) == U3))
    ok.append(("K4a", (q * J + q + 1) * d == (q - 1) * B + V[0] + q * P1 + Z + G))
    ok.append(("V_0 = Fd - (q-1)B", V[0] == F * d - (q - 1) * B))
    mask_ok = True
    for mk, c in cnt.items():
        r = len(mk)
        exp = sum(Fr(v * comb(n - 3, D - r), comb(n, D)) for D, v in V.items() if 0 <= D - r <= n - 3)
        mask_ok &= c == exp
    ok.append(("8 gerichtete Achsmengen", mask_ok))
    ok.append(("A4: Quote = rho_bar/3 + P_1/(Jd)",
               (Z + G + q * P1) / (q * J * d) == rbar / 3 + Fr(P1, J * d)))
    bad = [nm for nm, v in ok if not v]
    return (len(ok) - len(bad), len(ok), bad, rbar, (Z + G + q * P1) / (q * J * d), Fr(d * q * q, B)), None


def S3(q):
    return {(0, b, b) for b in range(q)} | {(a, 0, a) for a in range(1, q)}


def Rep(q):
    return {(a, a, a) for a in range(q)} | {(0, 0, 1)}


def real_set_F1F2(q, n, rng, trials):
    """Zufaellige lochfreie Mengen A in [q]^n (Komplement einer duennen Menge); F1, F2 je 4-Schnitt."""
    viol, used = 0, 0
    cells = list(product(range(q), repeat=n))
    for _ in range(trials):
        A = set(cells) - set(rng.sample(cells, rng.randint(len(cells) // 3, 2 * len(cells) // 3)))
        # Loecher stopfen: jede 2-Flaeche treffen
        for fr in combinations(range(n), 2):
            rest = [i for i in range(n) if i not in fr]
            for fix in product(range(q), repeat=n - 2):
                pts = []
                for a, b in product(range(q), repeat=2):
                    p = [0] * n
                    p[fr[0]], p[fr[1]] = a, b
                    for i, v in zip(rest, fix):
                        p[i] = v
                    pts.append(tuple(p))
                if not any(p in A for p in pts):
                    A.add(rng.choice(pts))
        used += 1
        for I in combinations(range(n), 4):
            rest = [i for i in range(n) if i not in I]
            for fix in product(range(q), repeat=n - 4):
                def pt(vals):
                    p = [0] * n
                    for i, v in zip(I, vals):
                        p[i] = v
                    for i, v in zip(rest, fix):
                        p[i] = v
                    return tuple(p)
                W = {v for v in product(range(q), repeat=4) if pt(v) in A}
                kS = {(i, u): sum(1 for v in W if v[i] == u) - q for i in range(4) for u in range(q)}
                for i, j in combinations(range(4), 2):
                    mF = {(u, v): sum(1 for w in W if w[i] == u and w[j] == v) for u in range(q) for v in range(q)}
                    # F2
                    if not (sum(kS[(i, u)] for u in range(q)) == sum(x - 1 for x in mF.values())
                            == sum(kS[(j, v)] for v in range(q))):
                        viol += 1
                    # F1 (beide Richtungen)
                    for (a_, b_, key) in ((i, j, lambda u, v: (u, v)), (j, i, lambda u, v: (v, u))):
                        act_b = sum(1 for v in range(q) if kS[(b_, v)] > 0)
                        for u in range(q):
                            if kS[(a_, u)] > 0:
                                hj = sum(1 for v in range(q) if mF[key(u, v)] > 1)
                                if not 1 <= hj <= act_b:
                                    viol += 1
    return used, viol


def product_lemma(q, r):
    """[q]^2: jede Gerade trifft U in 0 oder >= r Punkten  =>  |U| = 0 oder >= r^2."""
    cells = list(product(range(q), repeat=2))
    mn = None
    for mask in range(1, 1 << (q * q)):
        U = [cells[i] for i in range(q * q) if mask >> i & 1]
        if len(U) >= r * r:
            continue
        bad = False
        for ax in range(2):
            for val in range(q):
                c = sum(1 for p in U if p[ax] == val)
                if 0 < c < r:
                    bad = True
                    break
            if bad:
                break
        if not bad:
            mn = len(U) if mn is None else min(mn, len(U))
    return mn  # None = kein Gegenbeispiel


if __name__ == "__main__":
    rng = random.Random(20261208)
    out = []
    # A2-1
    for q, trials in [(3, 2000), (4, 2000), (5, 1000), (6, 400)]:
        cells = list(product(range(q), repeat=3))
        viol, cnt0 = {}, 0
        for _ in range(trials):
            S = fill_planes(set(rng.sample(cells, rng.randint(q, 4 * q))), q, rng)
            cnt0 += 1
            for b in check_L(S, q):
                viol[b] = viol.get(b, 0) + 1
        out.append(f"A2-1 q={q}: {cnt0} lochfreie Zufallsmengen, Verstoesse L1-L4 (alle L): {viol or 0}")
    q, cells, viol, cnt = 3, list(product(range(3), repeat=3)), 0, 0
    for size in range(4, 7):
        for S in combinations(cells, size):
            if any(len({p[c] for p in S}) < q for c in AX):
                continue
            cnt += 1
            viol += bool(check_L(set(S), q))
    out.append(f"A2-1 q=3 vollstaendig k<=3: {cnt} Mengen, Verstoesse {viol}")
    for name, fn in [("S_2", S2), ("S_3(q)", S3), ("Muster (6)", Sstar), ("Rep", Rep)]:
        out.append(f"A2-1 {name}: Verstoesse q=3..8: "
                   f"{sum(bool(check_L(fn(q), q)) for q in range(3, 9))}; rho = "
                   + ", ".join(str((stats(fn(q), q)['Z'] + Fr(3 * q, q + 2) * stats(fn(q), q)['T'])
                                   / (q * stats(fn(q), q)['k'])) for q in range(3, 9)))
    # A2-2
    worst = None
    for q in range(6, 61):
        L = ceil(q ** (2 / 3) - 1e-12)
        while L ** 3 < q * q:
            L += 1
        for k in range(1, 3 * q):
            u = u_bound(q, k, [L])
            val = float(u / (q * k)) - (2 + 16.5 * q ** (-1 / 3) + 6 / q)
            if worst is None or val > worst[0]:
                worst = (val, q, k)
    out.append(f"A2-2 L5 (q=6..60, k<3q, L=ceil(q^(2/3))): groesster Wert u/(qk) - Schranke = {worst[0]:.4f} "
               f"bei q={worst[1]}, k={worst[2]} (<= 0 heisst L5 gilt); k >= 3q: L2 gibt <= 2")
    # A2-3
    for q in range(3, 8):
        b, k = bprime(q)
        out.append(f"A2-3 q={q}: b'_q = {b} (bei k={k}), M2-Wert {Fr(q*q-1, 2*q*q)}")
    for q in [10, 20, 50, 100, 200, 500, 1000]:
        Lset = sorted({max(1, int(q ** e)) for e in [x / 20 for x in range(0, 21)]} | {ceil(q ** (2 / 3))})
        b, k = bprime(q, kmax=3 * q, Lset=Lset)
        out.append(f"A2-3 q={q}: b'_q (k<3q, L grob) ~ {float(b):.4f} bei k={k}; q/(q+2) = {q/(q+2):.4f}")
    # A2-4
    for q in range(4, 9):
        for name, profs in [("rein S_2", [(S2(q), 6)]), ("rein S_3(q)", [(S3(q), 6)]),
                            ("rein Rep", [(Rep(q), 6)]),
                            ("Rep + S_2 gemischt", [(Rep(q), 6 * q * (q - 2)), (S2(q), 72 * 1)])]:
            res, why = mixed_account(q, profs)
            if res is None:
                out.append(f"A2-4 q={q} {name}: nicht zulaessig ({why})")
            else:
                o, t, bad, rbar, quo, dq = res
                out.append(f"A2-4 q={q} {name}: {o}/{t}{' FEHLER ' + str(bad) if bad else ''}; "
                           f"rho_bar={rbar}, Quote={quo}, dq^2/B={float(dq):.3f}")
    # B2-1
    for q, n, tr in [(3, 5, 6), (4, 6, 1)]:
        used, viol = real_set_F1F2(q, n, rng, tr)
        out.append(f"B2-1 q={q}, n={n}: {used} lochfreie Mengen, alle 4-Schnitte: Verstoesse F1/F2 {viol}")
    # B2-2
    for q, r in [(3, 2), (4, 2), (4, 3)]:
        mn = product_lemma(q, r)
        out.append(f"B2-2 Produktlemma s=2, q={q}, r={r}: "
                   + ("kein Gegenbeispiel" if mn is None else f"GEGENBEISPIEL Groesse {mn}"))
    # B2-3
    for q in range(4, 9):
        n, B = q + 2, q ** q
        J = comb(n, 2)
        F2 = Fr(2 * q * J, 3) + q + 1 - q * n
        d2 = 3 * (q - 2) * ceil(Fr((q - 1) * B) / (3 * (q - 2) * F2))
        F1 = Fr(q ** 3 - q * q + 6, 6)
        d1 = 3 * (q - 1) * ceil(Fr((q - 1) * B) / (3 * (q - 1) * F1))
        F6 = Fr(q ** 3 - 2 * q * q + 5 * q + 14, 6)
        d6 = 6 * (q - 1) * ceil(Fr((q - 1) * B) / (6 * (q - 1) * F6))
        out.append(f"B2-3 q={q}: S_2-Konto je Rolle {d2 // (q - 2) // 3} vs F4 {(q - 2) ** (q - 1)}; "
                   f"R9 je L-Rolle {2 * (d1 // (q - 1)) // 3} vs F6 {(q - 1) ** (q - 1)}; "
                   f"Muster-(6)-Konto je L-Rolle {2 * (d6 // (q - 1)) // 3} vs F6 {(q - 1) ** (q - 1)}")
    thr = min(q for q in range(5, 100) if 10 * (1 - (1 - Fr(2, q)) ** 2) < 1)
    out.append(f"B2-3 F5: kleinstes q mit 10(1-(1-2/q)^2) < 1: {thr}")
    print("\n".join(out))
