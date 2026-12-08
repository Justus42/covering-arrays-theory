#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026) zu R3_TQ_M3_KONSTANTE_CHATGPT.md (A) und
R3_TQ_GERADEN_CHATGPT.md (B).

Teil 1: lokale Ungleichungen M1, M2a, M2, G3 an Zufallsmengen (q = 3, 4, 5).
Teil 2: lokales Minimum rho_q = min (Z_S + (3q/n) T_S)/(qk) bei e = 0:
        q = 3 vollstaendig fuer k <= KMAX3, q = 4, 5 per Zufallsabstieg.
Teil 3: Zeugen S_2 (A) und Muster (6) = S_* (B): lokale Werte.
Teil 4: beide Scheinkonten exakt, gerichtet (alle 8 Achsmengen je Dreierorientierung).
Teil 5: endliche Formel M6 (A) gegen R7.
Aufruf: python3 r3r4_tq_m3_abnahme.py [KMAX3]
"""
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, product
from math import ceil, comb, sqrt

AX = range(3)


def stats(S, q):
    S = set(S)
    k = len(S) - q
    es, X, Z = [0, 0, 0], 0, 0
    for c in AX:
        u, v = [i for i in AX if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            m = len(pts)
            if not m:
                es[c] += 1
                continue
            xf = len({p[u] for p in pts}) * len({p[v] for p in pts}) - m
            X += xf
            Z += q * (m - 1) - xf
    occ = [{tuple(p[j] for j in AX if j != i) for p in S} for i in AX]
    dirs = {}
    for w in product(range(q), repeat=3):
        if w in S:
            continue
        m = tuple(i for i in AX if tuple(w[j] for j in AX if j != i) in occ[i])
        dirs[m] = dirs.get(m, 0) + 1
    T = dirs.get((0, 1, 2), 0)
    r = sum(len(S) - len(o) for o in occ)
    return dict(k=k, e=sum(es), emax=max(es), X=X, Z=Z, T=T, W=X - 3 * T, r=r,
                proj=[len(o) for o in occ], dirs=dirs, size=len(S))


def ratio(st, q):
    return (st["Z"] + Fr(3 * q, q + 2) * st["T"]) / (q * st["k"])


def check_local(st, q):
    """M1, M2a, M2, G3; gibt Liste der verletzten Namen zurueck."""
    Q, n = q - 1, q + 2
    C = Fr(q + 1, q - 1)
    h = min(Q, st["k"] + st["emax"])
    bad = []
    if not st["W"] <= h * st["size"] + C * st["Z"]:
        bad.append("M1")
    if not st["Z"] >= (q + 1) * st["r"]:
        bad.append("G3")
    if st["e"] == 0:
        k = st["k"]
        if not (1 + C) * st["Z"] + 3 * st["T"] >= 3 * q * k - min(Q, k) * (q + k):
            bad.append("M2a")
        if k >= 1 and not ratio(st, q) >= Fr(q * q - 1, 2 * q * q):
            bad.append("M2")
    return bad


def fill_planes(S, q, rng):
    S = set(S)
    for c in AX:
        for val in range(q):
            if not any(p[c] == val for p in S):
                p = [rng.randrange(q) for _ in AX]
                p[c] = val
                S.add(tuple(p))
    return S


def part1(out, rng):
    for q, trials in [(3, 3000), (4, 3000), (5, 1500)]:
        cells = list(product(range(q), repeat=3))
        viol, cnt, cnt0 = {}, 0, 0
        for t in range(trials):
            S = set(rng.sample(cells, rng.randint(q, 3 * q)))
            if t % 2:
                S = fill_planes(S, q, rng)
            st = stats(S, q)
            cnt += 1
            cnt0 += st["e"] == 0
            for b in check_local(st, q):
                viol[b] = viol.get(b, 0) + 1
        out.append(f"Teil 1, q={q}: {cnt} Zufallsmengen ({cnt0} mit e=0), Verstoesse {viol or 0}")


def part2(out, rng, kmax3):
    q = 3
    cells = list(product(range(q), repeat=3))
    best = {}
    viol = 0
    for size in range(q + 1, q + kmax3 + 1):
        for S in combinations(cells, size):
            if any(len({p[c] for p in S}) < q for c in AX):
                continue
            st = stats(S, q)
            viol += bool(check_local(st, q))
            rt = ratio(st, q)
            if st["k"] not in best or rt < best[st["k"]][0]:
                best[st["k"]] = (rt, st["T"], st["r"], sorted(S))
    out.append(f"Teil 2, q=3 vollstaendig (e=0, k<= {kmax3}): Verstoesse M1/M2/G3 {viol}")
    for k, (rt, T, r, S) in sorted(best.items()):
        out.append(f"  k={k}: min Quote {rt} = {float(rt):.4f} (T={T}, r_S={r}); Zeuge {S}")
    for q, restarts, steps in [(4, 30, 2500), (5, 12, 2500)]:
        cells = list(product(range(q), repeat=3))
        glob = None
        for _ in range(restarts):
            S = fill_planes(rng.sample(cells, rng.randint(q, 2 * q)), q, rng)
            st = stats(S, q)
            while st["k"] < 1:
                S.add(rng.choice(cells))
                st = stats(S, q)
            cur = ratio(st, q)
            temp = 0.3
            for _ in range(steps):
                S2 = set(S)
                c = rng.choice(cells)
                S2 ^= {c}
                st2 = stats(S2, q)
                if st2["e"] or st2["k"] < 1:
                    continue
                r2 = ratio(st2, q)
                if r2 <= cur or rng.random() < pow(2.718, -float(r2 - cur) / temp):
                    S, st, cur = S2, st2, r2
                temp *= 0.998
                if glob is None or cur < glob[0]:
                    glob = (cur, st["k"], st["T"], st["r"], sorted(S))
        out.append(f"Teil 2, q={q} Zufallsabstieg ({restarts}x{steps}): min Quote {glob[0]} = "
                   f"{float(glob[0]):.4f} bei k={glob[1]}, T={glob[2]}, r_S={glob[3]}")


def rot(S, s):
    return {tuple(p[(i - s) % 3] for i in AX) for p in S}


def S2(q):
    return {(0, b, b) for b in range(1, q)} | {(a, 0, (a + 1) % q) for a in range(1, q)}


def Sstar(q):
    return {(0, b, b) for b in range(q)} | {(a, a, (a + 1) % q) for a in range(1, q)}


def S0(q):
    return {(a, a, a) for a in range(q)}


def account(q, base, kind, out):
    """Scheinkonto: je Dreierorientierung a_*/3 aktive Schnitte je Rotation, Rest S_0."""
    n, B = q + 2, q ** q
    J, M = comb(n, 2), B // q
    st0 = stats(S0(q), q)
    sts = [stats(rot(base, s), q) for s in AX]
    ks = sts[0]["k"]
    ok = []
    if kind == "A":
        Fq = Fr(2 * q * J, 3) + q + 1 - q * n
        d = 3 * ks * ceil(Fr((q - 1) * B) / (3 * ks * Fq))
    else:
        Fq = Fr(q ** 3 - 2 * q * q + 5 * q + 14, 6)
        d = 6 * ks * ceil(Fr((q - 1) * B) / (6 * ks * Fq))
    a = d // ks
    h = Fq * d - (q - 1) * B
    ok.append(("a_* in 3Z, a_* <= M, h_* ganz >= 0",
               a % 3 == 0 and a <= M and h.denominator == 1 and h >= 0))
    ok.append(("lokal: e=0, r_S=0, Projektionen injektiv",
               all(s["e"] == 0 and s["r"] == 0 for s in sts)))
    N = B + d
    tot = lambda key: Fr(a, 3) * sum(s[key] for s in sts) + (M - a) * st0[key]
    ok.append(("Sum_S k = d", tot("k") == d))
    X = tot("X") * Fr(comb(n, 3), q)   # Sum_S X_S = qX
    Z = tot("Z") * Fr(comb(n, 3), q)
    U3 = tot("T") * comb(n, 3)
    P1 = n * d  # r_S = 0 in jedem Schnitt
    if kind == "A":
        ok.append(("M26: X = 2qJd/3, Z = qJd/3, U_3 = 0",
                   X == Fr(2 * q * J * d, 3) and Z == Fr(q * J * d, 3) and U3 == 0))
        V = {0: h, 2: X}
    else:
        ok.append(("G6: X = (q+4)Jd/3, Z = (2q-4)Jd/3, U_3 = C(n,3)d",
                   X == Fr((q + 4) * J * d, 3) and Z == Fr((2 * q - 4) * J * d, 3)
                   and U3 == comb(n, 3) * d))
        V = {0: h, 2: X - J * d, n: d}
    Vtot = q ** n - N
    V[1] = Vtot - sum(V.values())
    ok.append(("V_j ganz >= 0", all(Fr(v).denominator == 1 and v >= 0 for v in V.values())))
    G = sum(comb(D - 1, 2) * v for D, v in V.items() if D >= 1)
    ok.append(("Momente: Sum C(D,2)V = X, Sum C(D,3)V = U_3",
               sum(comb(D, 2) * v for D, v in V.items()) == X
               and sum(comb(D, 3) * v for D, v in V.items()) == U3))
    ok.append(("Sum D V_D = q Sum|pi_i| - nN", sum(D * v for D, v in V.items()) == q * n * N - n * N))
    ok.append(("K4a exakt", (q * J + q + 1) * d == (q - 1) * B + h + q * P1 + Z + G))
    # gerichtete Achsmengen: lokal aggregiert gegen gleichmaessige globale Verteilung
    dir_ok = True
    for r in range(4):
        for mask in combinations(AX, r):
            loc = Fr(a, 3) * sum(s["dirs"].get(mask, 0) for s in sts) + (M - a) * st0["dirs"].get(mask, 0)
            exp = sum(Fr(v * comb(n - 3, D - r), comb(n, D)) for D, v in V.items() if 0 <= D - r <= n - 3)
            dir_ok &= loc == exp
    ok.append(("alle 8 gerichteten Achsmengen je Orientierung = Einschraenkung des globalen Kontos", dir_ok))
    per_set_int = all((Fr(v) / comb(n, D)).denominator == 1 for D, v in V.items())
    ok.append(("Haeufigkeit je globaler Richtungsmenge ganzzahlig", per_set_int))
    quote = (Z + G + q * P1) / (q * J * d)
    if kind == "A":
        ok.append(("M29: Quote = 1/3 + 2/(q+1)", quote == Fr(1, 3) + Fr(2, q + 1)))
    else:
        ok.append(("G14: Quote = 2/3 - 4/(3q) + 1/(q+2) + 2/(q+1)",
                   quote == Fr(2, 3) - Fr(4, 3 * q) + Fr(1, q + 2) + Fr(2, q + 1)))
    bad = [nm for nm, v in ok if not v]
    out.append(f"  {kind} q={q}: d={d}, a_*={a}, M={M}, H_0={h}, V={dict(sorted(V.items()))}, "
               f"Quote={quote}, dq^2/B={float(Fr(d * q * q, B)):.4f}: "
               f"{len(ok) - len(bad)}/{len(ok)}" + (f" FEHLER {bad}" if bad else ""))
    return not bad


def part5(out):
    for q in range(3, 8):
        n, B = q + 2, q ** q
        J = comb(n, 2)
        s = Fr(q - 1, q)
        theta = 1 - Fr(2 * q, (q + 1) ** 2)
        g_new = Fr(q * q - 1, 6 * q * q)
        G_new = theta * g_new + Fr(2, q + 1)
        d_new = ceil(Fr((q - 1) * B) / (q * J * (1 - G_new) + q + 1))
        rq = s / 12 * (3 + s + sqrt(float((3 + s) ** 2 + 24)))
        g_old = float(s) - rq
        G_old = float(theta) * g_old + 2 / (q + 1)
        d_old = ceil((q - 1) * B / (q * J * (1 - G_old) + q + 1))
        out.append(f"Teil 5, q={q}: R7 d >= {d_old}; M6 d >= {d_new} (Gamma = {G_new}); CAN >= {B + d_new}")


if __name__ == "__main__":
    kmax3 = int(sys.argv[1]) if len(sys.argv) > 1 else 4
    rng = random.Random(20261208)
    out = []
    part1(out, rng)
    part2(out, rng, kmax3)
    for q in range(3, 9):
        a, b = stats(S2(q), q), stats(Sstar(q), q)
        ks = q - 2
        okA = (a["k"] == ks and a["e"] == 0 and a["X"] == 2 * q * ks and a["Z"] == q * ks
               and a["T"] == 0 and a["r"] == 0 and max(len(m) for m in a["dirs"]) <= 2)
        okB = (b["k"] == q - 1 and b["e"] == 0 and b["r"] == 0 and b["X"] == (q + 4) * (q - 1)
               and b["Z"] == (2 * q - 4) * (q - 1) and b["T"] == q - 1 and b["W"] == (q + 1) * (q - 1))
        out.append(f"Teil 3, q={q}: S_2 (M3a/b) {'ok' if okA else 'FEHLER'}, Quote {ratio(a, q)}; "
                   f"Muster (6) (G4) {'ok' if okB else 'FEHLER'}, Quote {ratio(b, q)}")
    allok = True
    out.append("Teil 4: Scheinkonten")
    for q in range(3, 9):
        allok &= account(q, S2(q), "A", out)
        allok &= account(q, Sstar(q), "B", out)
    part5(out)
    out.append("GESAMT Teil 4: " + ("alle bestanden" if allok else "FEHLER"))
    print("\n".join(out))
