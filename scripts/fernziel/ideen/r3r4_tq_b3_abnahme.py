#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026) zu R3_TQ_STABILITAET_CHATGPT.md (B3).

1. Allgemeine Zwischenungleichungen (ohne Schwellen) an lochfreien Zufallsmengen und q = 3 vollstaendig:
   S2a  W >= (3 - rho - 6/n) qk  (Identitaet W = (3-rho)qk - 6T/n),
   S3a  D <= 2(q+k) + H(H-1) fuer jede Schwelle L,
   S3b  P >= X - 3Lk,
   S4   Vielfachheit eines Projektionswerts <= m - a + 1.
2. Struktur von S_2 und S_3(q) fuer q = 16, 32, 64 (qualitativ, tau = 1/4): genau zwei starke Knoten in verschiedenen Klassen,
   Zahl der (2,2,2)-Flaechen in der dritten Klasse, 3T <= u qk.
3. Alle Zahlenungleichungen aus S1-S4, G0-G5 und C1/C2 exakt (Fractions), soweit sie Konstanten sind.
"""
import os
import random
import sys
from fractions import Fraction as Fr
from itertools import combinations, product

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r3r4_tq_m3_abnahme import stats, S2, fill_planes  # noqa: E402

AX = range(3)


def nodes(S, q):
    out = []  # (Klasse, Wert, a, b, m)
    for c in AX:
        u, v = [i for i in AX if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            out.append((c, val, len({p[u] for p in pts}), len({p[v] for p in pts}), len(pts), pts, u, v))
    return out


def generic_checks(S, q):
    st = stats(S, q)
    if st["e"] or st["k"] < 1:
        return []
    n, k, X, W, T = q + 2, st["k"], st["X"], st["W"], st["T"]
    bad = []
    rho = (st["Z"] + Fr(3 * q, n) * T) / (q * k)
    if W != (3 - rho) * q * k - Fr(6, n) * T:
        bad.append("S2a-Identitaet")
    nd = nodes(S, q)
    for L in range(1, q + 1):
        hi = [x for x in nd if min(x[2], x[3]) > L]
        H = len(hi)
        D = sum(x[2] + x[3] for x in hi)
        P = sum(x[2] * x[3] for x in hi)
        if D > 2 * (q + k) + H * (H - 1):
            bad.append("S3a")
        if P < X - 3 * L * k:
            bad.append("S3b")
    for c, val, a, b, m, pts, u, v in nd:
        for ax, deg in ((u, a), (v, b)):
            mult = max((sum(1 for p in pts if p[ax] == t) for t in range(q)), default=0)
            if m and mult > m - deg + 1:
                bad.append("S4-Vielfachheit")
    return bad


def S3(q):
    return {(0, b, b) for b in range(q)} | {(a, 0, a) for a in range(1, q)}


def structure(S, q, eps=Fr(0)):
    st = stats(S, q)
    k = st["k"]
    # Die Schwellen von S1 (u <= 1e-6) greifen erst bei astronomischem q; hier nur qualitativ mit tau = 1/4.
    u = float(eps) + 100 * q ** (-1 / 3)
    tau = 0.25
    nd = nodes(S, q)
    strong = [(c, val) for c, val, a, b, m, *_ in nd if min(a, b) >= (1 - tau) * q]
    classes = {c for c, _ in strong}
    third = [c for c in AX if c not in classes]
    two = sum(1 for c, val, a, b, m, *_ in nd if third and c == third[0] and (m, a, b) == (2, 2, 2))
    return dict(k=k, strong=len(strong), classes=len(classes), twos=two, T=st["T"],
                T_ok=3 * st["T"] <= u * q * k, rho=(st["Z"] + Fr(3 * q, q + 2) * st["T"]) / (q * k))


def constants():
    ok = []
    eps, delta, beta = Fr(1, 10 ** 11), Fr(1, 10 ** 4), Fr(1, 10 ** 4)
    c5, kap = beta / 100, beta / 1000
    a = kap * eps
    # S1-S4 mit u <= 1e-6 (schlechtester Fall u = 1e-6, tau = 1e-3)
    u = Fr(1, 10 ** 6)
    tau = Fr(1, 10 ** 3)
    ok.append(("S3: 4 - 10u - 32tau > 2", 4 - 10 * u - 32 * tau > 2))
    ok.append(("S3: 6(1-tau) > 4 + 6u", 6 * (1 - tau) > 4 + 6 * u))
    ok.append(("S3: 2(1-tau) > 1 + 2u (+ 2/q)", 2 * (1 - tau) > 1 + 2 * u + Fr(2, 10 ** 30)))
    ok.append(("S3: (1-tau)/(2-tau) <= (1-tau/2)/2", (1 - tau) / (2 - tau) <= (1 - tau / 2) / 2))
    ok.append(("S4a: 1 - 6tau - 10u >= 1 - 8tau", 1 - 6 * tau - 10 * u >= 1 - 8 * tau))
    ok.append(("S1: delta(eps) = 8 sqrt(2 eps) < delta fuer eps = 1e-11",
               64 * 2 * eps < delta ** 2))
    # G1/G2
    ok.append(("G1b", 1 - delta - 3 * beta * (1 + delta) / (1 - beta) >= 1 - delta - 4 * beta))
    ok.append(("G1c untere", (1 - beta) * (1 - delta) * (1 - delta - 4 * beta) / (1 + delta) >= Fr(99, 100)))
    ok.append(("G1c K-Schranken", (1 - delta) * (1 - delta - 4 * beta) >= Fr(99, 100)
               and (1 + delta) / (1 - beta) <= Fr(1001, 1000)))
    ok.append(("G2 g_ji", 1 - delta - 4 * (delta + 2 * beta) > Fr(99, 100)))
    ok.append(("G2 g_ij", 1 - delta - 2 * (delta + 2 * beta) > Fr(99, 100)))
    ok.append(("G2 g_i/3 > q/4", Fr(99, 300) > Fr(1, 4)))
    # G3/G4
    ok.append(("G3a: c5/beta = 1/100", c5 / beta == Fr(1, 100)))
    ok.append(("G3: 1 - 2/100 - c5 >= 0.97", 1 - Fr(2, 100) - c5 >= Fr(97, 100)))
    ok.append(("G3c", Fr(97, 100) * Fr(99, 100) ** 2 / (1 + delta) >= Fr(95, 100)))
    ok.append(("G3d", Fr(99, 100) * Fr(95, 100) / Fr(1001, 1000) >= Fr(93, 100)))
    ok.append(("G4 Vereinigung", 5 * Fr(7, 100) + 20 * Fr(1, 100) < 1))
    ok.append(("G5: C(n,3)C(n-3,2) = 10 C(n,5), n = 6..40",
               all(__import__("math").comb(n, 3) * __import__("math").comb(n - 3, 2)
                   == 10 * __import__("math").comb(n, 5) for n in range(6, 41))))
    ok.append(("G5: kappa = c5/10", kap == c5 / 10))
    # Schwellen und C1/C2 bei Q = 1e63
    Q = 10 ** 63
    ok.append(("S1-Schwelle (100/eps)^3 = 1e39 <= Q", (100 / eps) ** 3 <= Q))
    eq = Fr(33, 2) / Fr(10 ** 21) + Fr(8, Q)  # 16.5 q^{-1/3} + 8/q bei q = 1e63
    ok.append(("C1: e_q <= a/4", eq <= a / 4))
    ok.append(("C2: 13/Q <= a/24", Fr(13, Q) <= a / 24))
    q = Fr(Q)
    lhs = (3 + a) * (Fr(1, 3) - a / 8 + 3 / q)
    ok.append(("C2: (3+a)(1/3 - a/8 + 3/q) <= 1 - 1/q", lhs <= 1 - 1 / q))
    ok.append(("C2: Normierung (1+3/q+2/q^2)(1/3-a/8)+(q+1)/q^3 <= 1/3-a/8+3/q",
               (1 + 3 / q + 2 / q ** 2) * (Fr(1, 3) - a / 8) + (q + 1) / q ** 3 <= Fr(1, 3) - a / 8 + 3 / q))
    return ok, a


if __name__ == "__main__":
    rng = random.Random(20261208)
    out = []
    for q, trials in [(3, 1500), (4, 1500), (5, 600), (6, 250)]:
        cells = list(product(range(q), repeat=3))
        viol = {}
        for _ in range(trials):
            S = fill_planes(set(rng.sample(cells, rng.randint(q, 4 * q))), q, rng)
            for b in generic_checks(S, q):
                viol[b] = viol.get(b, 0) + 1
        out.append(f"1. q={q}: {trials} lochfreie Zufallsmengen, Verstoesse S2a/S3a/S3b/S4: {viol or 0}")
    cells, viol, cnt = list(product(range(3), repeat=3)), 0, 0
    for size in range(4, 7):
        for S in combinations(cells, size):
            if any(len({p[c] for p in S}) < 3 for c in AX):
                continue
            cnt += 1
            viol += bool(generic_checks(set(S), 3))
    out.append(f"1. q=3 vollstaendig k<=3: {cnt} Mengen, Verstoesse {viol}")
    for q in (16, 32, 64):
        for name, fn in (("S_2", S2), ("S_3(q)", S3)):
            r = structure(fn(q), q)
            out.append(f"2. q={q} {name}: rho={r['rho']}, k={r['k']}, starke Knoten {r['strong']} in "
                       f"{r['classes']} Klassen, (2,2,2)-Flaechen in dritter Klasse {r['twos']}, "
                       f"T={r['T']}, 3T<=uqk: {r['T_ok']}")
    ok, a = constants()
    bad = [nm for nm, v in ok if not v]
    out.append(f"3. Konstanten: {len(ok) - len(bad)}/{len(ok)} bestanden" + (f"; FEHLER {bad}" if bad else "")
               + f"; eta = a = {a}")
    print("\n".join(out))
