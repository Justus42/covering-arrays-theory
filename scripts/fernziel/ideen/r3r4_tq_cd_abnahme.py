#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026) zu R3_TQ_ITERATION_CHATGPT.md (C) und
R3_TQ_KONSTANTE_OPT_CHATGPT.md (D). Eigene Implementierung nach dem Text, nicht der beigelegte Code.

C1: Profil P (q = 9, 15, 21, 27): k = q^2, jede Ebene (q+1, 2r, 2r), Gradfolge r+1/r-1/r je Achse, T_P, rho(P).
C2: P_1(s) fuer alle s, Profil 2.2 fuer alle s, P_3: k, T, Lochfreiheit, Geradenlaengen <= 2 und
    Flaechenkennzahlen (mit Achsenzuordnung) gegen die Flaechentabelle aus §3.
C3: Gesamtkonto fuer q = 21, 27, 33: Momente je Dreierorientierungstyp aus den lokalen Profilen
    (gleiche Werte in allen Typen?), Richtungsmengenkonto nach §4.2, alle 8 gerichteten Masken je Typ,
    Ganzzahligkeit, Nichtnegativitaet, K4a, Z >= (q+1)^2 R/2, rho-Mittel und globale Quote.
D1: Ungleichung D1 (beide Parameterwahlen) an Zufallsmengen und Zeugen; D3-Schranke an Zeugen q >= 24.
D2: Paarungsaufzaehlung (243 Tupel), Kette D5-D7 bei den gewaehlten Parametern, eta/Q-Margen,
    Obergrenze der Kette, erste Verbesserung von M6 (q = 1215) mit ganzzahliger Schranke.
"""
import os
import random
import sys
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations, permutations, product
from math import comb, isqrt

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r3r4_tq_m3_abnahme import stats, fill_planes  # noqa: E402

AX = range(3)


# ---------- C: Profile ----------
def profP(q):
    D = [u for u in range(q) if u % 3]
    U = [u for u in range(q) if u % 3 == 1] + [2]
    L = {(u, 2 * u % q) for u in D} | {(u, (2 * u + 3) % q) for u in U}
    assert len(L) == q + 1
    return {(x, (x + u) % q, (x + v) % q) for x in range(q) for u, v in L}


def fval(q, x):
    r = q // 3
    return 2 if x < r + 1 else (0 if x < 2 * r + 1 else 1)


def plane_graph(S, c, val):
    u, v = [i for i in AX if i != c]
    return {(p[u], p[v]) for p in S if p[c] == val}


def profP1(q, s):
    """lokale Achsen (z, x, y); Sonderachse z, Anker 0."""
    H0 = plane_graph(profP(q), 0, 0)  # Ebenengraph von P (x-Ebene 0), Kanten (y,z) als (links, rechts)
    deg = [Counter(e[i] for e in H0) for i in range(2)]
    maps = []
    for i in range(2):
        mp = {}
        for g in range(3):
            src = [x for x in range(q) if deg[i][x] == g]
            dst = [x for x in range(q) if fval(q, (s + x) % q) == g]
            assert len(src) == len(dst), (q, g, len(src), len(dst))
            mp.update(zip(src, dst))
        maps.append(mp)
    H = {(maps[0][a], maps[1][b]) for a, b in H0}
    A0 = [x for x in range(q) if fval(q, (s + x) % q) == 0]
    A1 = [x for x in range(q) if fval(q, (s + x) % q) == 1]
    E = {(x, A0[(i + j) % len(A0)]) for i, x in enumerate(A0) for j in (0, 1)}
    for sh in range(len(A1)):
        K = {(x, A1[(i + sh) % len(A1)]) for i, x in enumerate(A1)}
        if not K & H:
            break
    else:
        raise AssertionError("kein Matching")
    E |= K
    assert len(E) == q - 1 and not E & H
    return {(0, a, b) for a, b in H} | {(i, a, b) for i, (a, b) in enumerate(sorted(E), 1)}


def prof2(q, s, t=0):
    """lokale Achsen (z1, z2, x)."""
    b, c = [x for x in range(q) if x != t][:2]
    if fval(q, s) == 2:
        rest = [x for x in range(q) if x not in (t, b)]
        return {(0, 0, t), (0, 0, b), (1, 1, t)} | {(i, i, x) for i, x in zip(range(2, q), rest)}
    rest = [x for x in range(q) if x not in (t, b, c)]
    return {(0, 0, t), (0, 1, b), (1, 0, c), (2, 2, t)} | {(i, i, x) for i, x in zip(range(3, q), rest)}


def profP3(q):
    return {(0, 0, 1), (0, 1, 0), (1, 0, 0)} | {(i, i, i) for i in range(2, q)}


def S0(q):
    return {(a, a, a) for a in range(q)}


def faces(S, q):
    """dict (Klasse c, Wert) -> (m, a, b) mit a, b in Achsenreihenfolge der beiden freien Achsen."""
    out = {}
    for c in AX:
        u, v = [i for i in AX if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            out[(c, val)] = (len(pts), len({p[u] for p in pts}), len({p[v] for p in pts}))
    return out


def max_line(S):
    return max(max(Counter(tuple(p[j] for j in AX if j != i) for p in S).values()) for i in AX)


def deg_profile(S, c, val, q):
    G = plane_graph(S, c, val)
    out = []
    for i in range(2):
        cnt = Counter(e[i] for e in G)
        out.append(Counter(cnt.get(x, 0) for x in range(q)))
    return out


def check_C_local(q, out):
    r = q // 3
    ok = []
    P = profP(q)
    st = stats(P, q)
    fP = faces(P, q)
    ok.append(("P: k = q^2, e = 0", st["k"] == q * q and st["e"] == 0))
    ok.append(("P: alle Ebenen (q+1, 2r, 2r)", all(v == (q + 1, 2 * r, 2 * r) for v in fP.values())))
    want = Counter({2: r + 1, 1: r - 1, 0: r})
    ok.append(("P: Gradfolge je Ebene und Achse r+1/r-1/r",
               all(dp == want for c in AX for val in range(q) for dp in deg_profile(P, c, val, q))))
    ok.append(("P: T = 2q^3/9 - q^2 - q", st["T"] == 2 * q ** 3 // 9 - q * q - q))
    ok.append(("P: Geraden <= 2", max_line(P) <= 2))
    rhoP = (st["Z"] + Fr(3 * q, q + 2) * st["T"]) / (q * st["k"])
    # P_1(s)
    p1ok = True
    for s in range(q):
        S = profP1(q, s)
        st1, f1 = stats(S, q), faces(S, q)
        p1ok &= st1["k"] == q and st1["e"] == 0 and st1["T"] == r - 1 and max_line(S) <= 2
        p1ok &= f1[(0, 0)] == (q + 1, 2 * r, 2 * r)
        p1ok &= all(f1[(0, z)] == (1, 1, 1) for z in range(1, q))
        for c in (1, 2):  # gewoehnliche Ebene: freie Achsen (Sonder z, andere gewoehnliche)
            for u in range(q):
                p1ok &= f1[(c, u)] == (2, 1 if fval(q, (s + u) % q) == 2 else 2, 2)
    ok.append(("P_1(s), alle s: k = q, T = r-1, Kennzahlen = Tabelle, Geraden <= 2", p1ok))
    p2ok = True
    for s in range(q):
        S = prof2(q, s)
        st2, f2 = stats(S, q), faces(S, q)
        sp = 1 if fval(q, s) == 2 else 2
        p2ok &= st2["k"] == 1 and st2["e"] == 0 and st2["T"] == 0 and max_line(S) <= 2
        p2ok &= f2[(0, 0)] == (2, sp, 2) and f2[(1, 0)] == (2, sp, 2) and f2[(2, 0)] == (2, 2, 2)
        p2ok &= all(f2[k] == (1, 1, 1) for k in f2 if k not in ((0, 0), (1, 0), (2, 0)))
    ok.append(("Profil 2.2, alle s: k = 1, T = 0, Kennzahlen = Tabelle", p2ok))
    S3_ = profP3(q)
    st3, f3 = stats(S3_, q), faces(S3_, q)
    ok.append(("P_3: k = 1, T = 1, Anker (2,2,2), sonst Singletons",
               st3["k"] == 1 and st3["T"] == 1 and st3["e"] == 0
               and all(f3[(c, 0)] == (2, 2, 2) for c in AX)
               and all(f3[k] == (1, 1, 1) for k in f3 if k[1] != 0)))
    bad = [nm for nm, v in ok if not v]
    out.append(f"C-lokal q={q}: {len(ok) - len(bad)}/{len(ok)}" + (f" FEHLER {bad}" if bad else "")
               + f"; rho(P) = {float(rhoP):.4f}")
    return not bad


def agg_dirs(profiles, perms):
    """Summe der gerichteten Masken ueber Profile, symmetrisiert ueber erlaubte Achsenvertauschungen."""
    tot = Counter()
    for S, w in profiles:
        st = stats(S, len(next(iter(S))) and max(max(p) for p in S) + 1)
        for pi in perms:
            for mask, cnt in st["dirs"].items():
                tot[tuple(sorted(pi[i] for i in mask))] += Fr(w * cnt, len(perms))
    return tot


def check_C_account(q, C, out):
    n, B, h = q + 2, q ** q, q - 1
    d = C * q ** (q - 2)
    N, M = B + d, q ** (q - 1)
    O = list(range(h))
    A = list(range(h, n))
    st0 = stats(S0(q), q)
    # Typen: (Profile mit Gewicht je aktivem Schnitt, Zahl aktiver Schnitte, Achsenvertauschungen, globale Achsen)
    allp = list(permutations(AX))
    P1s = [(profP1(q, s), Fr(1, q)) for s in range(q)]
    P2s = [(prof2(q, s), Fr(1, q)) for s in range(q)]
    types = {
        "OOO": ([(profP(q), 1)], d // q ** 2, allp, (O[0], O[1], O[2])),
        "OOA": (P1s, d // q, [(0, 1, 2), (0, 2, 1)], (A[0], O[0], O[1])),
        "OAA": (P2s, d, [(0, 1, 2), (1, 0, 2)], (A[0], A[1], O[0])),
        "AAA": ([(profP3(q), 1)], d, allp, (A[0], A[1], A[2])),
    }
    ok = []
    loc = {}
    mom = {}
    for name, (profs, act, perms, gl) in types.items():
        # lokale Masken: aktive Schnitte + inaktive S_0
        tot = Counter()
        sumk, sumZ, sumT, sumproj = 0, 0, 0, Counter()
        for S, w in profs:
            st = stats(S, q)
            sumk += w * act * st["k"]
            sumZ += w * act * st["Z"]
            sumT += w * act * st["T"]
            for pi in perms:
                for mask, cnt in st["dirs"].items():
                    tot[frozenset(gl[pi[i]] for i in mask)] += Fr(w * act * cnt, len(perms))
                for i in AX:
                    sumproj[gl[pi[i]]] += Fr(w * act * (st["proj"][i] - q), len(perms))
        for mask, cnt in st0["dirs"].items():
            tot[frozenset(gl[i] for i in mask)] += (M - act) * cnt
        loc[name] = tot
        ok.append((f"{name}: Sum k = d", sumk == d))
        mom[name] = dict(Z=sumZ, T=sumT, proj=sumproj, gl=gl)
        # Momente (inklusiv)
        for i in gl:
            mom[name][("A", i)] = sum(c for mk, c in tot.items() if i in mk)
        for i, j in combinations(gl, 2):
            mom[name][("H", frozenset((i, j)))] = sum(c for mk, c in tot.items() if {i, j} <= mk)
        mom[name]["K"] = tot[frozenset(gl)]
    # Konsistenz der Momente ueber Typen
    LO = {mom[t]["proj"][O[0]] for t in ("OOO", "OOA", "OAA")}
    LA = {mom[t]["proj"][A[0]] for t in ("OOA", "OAA", "AAA")}
    ok.append(("Geradenueberschuss L_O gleich in OOO/OOA/OAA", len(LO) == 1))
    ok.append(("Geradenueberschuss L_A gleich in OOA/OAA/AAA", len(LA) == 1))
    L_O, L_A = LO.pop(), LA.pop()
    ok.append(("L_O = d(2/3 - 1/q), L_A = d", L_O == d * (Fr(2, 3) - Fr(1, q)) and L_A == d))
    HOO = {mom["OOO"][("H", frozenset((O[0], O[1])))], mom["OOA"][("H", frozenset((O[0], O[1])))]}
    HOA = {mom["OOA"][("H", frozenset((A[0], O[0])))], mom["OAA"][("H", frozenset((A[0], O[0])))]}
    HAA = {mom["OAA"][("H", frozenset((A[0], A[1])))], mom["AAA"][("H", frozenset((A[0], A[1])))]}
    ok.append(("Paarmomente OO/OA/AA typuebergreifend gleich", len(HOO) == len(HOA) == len(HAA) == 1))
    H_OO, H_OA, H_AA = HOO.pop(), HOA.pop(), HAA.pop()
    K_N, K_1, K_OAA, K_3 = mom["OOO"]["K"], mom["OOA"]["K"], mom["OAA"]["K"], mom["AAA"]["K"]
    ok.append(("K_OAA = 0", K_OAA == 0))
    ok.append(("Momente = Formeln (C1)", H_OO == d * (Fr(4 * q, 9) - 1 - Fr(1, q)) and H_OA == 2 * d * (Fr(2, 3) - Fr(1, q))
               and H_AA == 2 * d and K_N == d * (Fr(2 * q, 9) - 1 - Fr(1, q)) and K_1 == d * (Fr(1, 3) - Fr(1, q))
               and K_3 == d))
    Ai = {i: q * (B + (L_O if i in O else L_A)) - N for i in range(n)}
    ok.append(("Einzelmomente = q(B+L_i) - N",
               all(mom[t][("A", i)] == Ai[i] for t in mom for i in mom[t]["gl"])))
    # Richtungsmengenkonto §4.2
    v = {}
    v[frozenset(O)] = K_N - 3 * K_1
    for a in A:
        v[frozenset(O + [a])] = K_1
    v[frozenset(A)] = K_3
    for i, j in combinations(range(n), 2):
        Hij = H_OO if j < h else (H_OA if i < h else H_AA)
        v[frozenset((i, j))] = Hij - sum(x for D_, x in v.items() if len(D_) >= 3 and {i, j} <= D_)
    for i in range(n):
        v[frozenset((i,))] = Ai[i] - sum(x for D_, x in v.items() if len(D_) >= 2 and i in D_)
    V = q ** n - N
    v[frozenset()] = V - sum(v.values())
    ok.append(("v ganz und >= 0", all(Fr(x).denominator == 1 and x >= 0 for x in v.values())))
    mask_ok = True
    for name, tot in loc.items():
        I = set(types[name][3])
        exp = Counter()
        for D_, x in v.items():
            exp[frozenset(D_ & I)] += x
        mask_ok &= all(exp[mk] == tot.get(mk, 0) for mk in set(exp) | set(tot))
    ok.append(("alle 8 gerichteten Masken je Typ = Einschraenkung des Kontos", mask_ok))
    # globale Konten
    X = comb(h, 2) * H_OO + h * 3 * H_OA + 3 * H_AA
    J = comb(n, 2)
    Z = q * J * d - X
    P1 = h * L_O + 3 * L_A
    R = n * d - P1
    G = sum(comb(len(D_) - 1, 2) * x for D_, x in v.items() if len(D_) >= 3)
    ok.append(("K4a", (q * J + q + 1) * d == (q - 1) * B + v[frozenset()] + Z + G + q * P1))
    ok.append(("Z >= (q+1)^2 R/2", 2 * Z >= (q + 1) ** 2 * R))
    # Sum_S Z_S = qZ ueber alle Orientierungen
    cnts = {"OOO": comb(h, 3), "OOA": comb(h, 2) * 3, "OAA": h * 3, "AAA": 1}
    ok.append(("Sum_S Z_S = qZ", sum(cnts[t] * mom[t]["Z"] for t in cnts) == q * Z))
    U3 = sum(cnts[t] * mom[t]["T"] for t in cnts)
    rho_bar = (q * Z + Fr(3 * q, n) * U3) / (q * comb(n, 3) * d)
    quote = Fr(Z + G + q * P1, q * J * d)
    bad = [nm for nm, x in ok if not x]
    out.append(f"C-Konto q={q}, C={C}: {len(ok) - len(bad)}/{len(ok)}" + (f" FEHLER {bad}" if bad else "")
               + f"; rho_bar = {float(rho_bar):.4f}; (Z+G+qP_1)/(qJd) = {float(quote):.4f}; "
               f"v_leer/(qB) = {float(Fr(v[frozenset()], q * B)):.4f}")
    return not bad


# ---------- D ----------
def rootceil(x):
    x = Fr(x)
    z = isqrt(-(-x.numerator // x.denominator))
    return z if z * z >= x else z + 1


def nodes(S, q):
    out = []
    for c in AX:
        u, v = [i for i in AX if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            out.append(((c, val), len(pts), len({p[u] for p in pts}), len({p[v] for p in pts})))
    return out


def check_D1(S, q):
    st = stats(S, q)
    if st["e"] or st["k"] < 1:
        return []
    k, X = st["k"], st["X"]
    nd = nodes(S, q)
    edges = set()
    for p in S:
        for i, j in combinations(AX, 2):
            edges.add(((i, p[i]), (j, p[j])))
    bad = []
    h0 = min(q, k + 1)
    for H, alpha, lam in [(h0, Fr(1, 4), Fr(1)), (q, Fr(3, 4), Fr(1, 2))]:
        c = (1 - alpha) / (2 * (1 + alpha))
        L0 = rootceil(Fr(k) / (lam * c))
        for L in {L0, L0 + 1, max(q, L0)}:
            high = {v for v, m, a, b in nd if min(a, b) > L}
            strong = {v for v, m, a, b in nd if v in high and min(a, b) >= alpha * H}
            weak = high - strong
            Ess = sum(1 for e in edges if e[0] in strong and e[1] in strong)
            Fs = sum(Fr(H, 2) * (a + b) - a * b for v, m, a, b in nd if v in strong)
            Dw = sum(a + b for v, m, a, b in nd if v in weak)
            if X > 3 * L * k + H * (q + k) + H * Ess - Fs - (1 - lam) * c * H * Dw:
                bad.append("D1")
            Rc = [sum(1 for v in strong if v[0] == i) for i in AX]
            if Ess > sum(Rc[i] * Rc[j] for i, j in combinations(AX, 2)):
                bad.append("D2")
    return bad


def S2(q):
    return {(0, b, b) for b in range(1, q)} | {(a, 0, (a + 1) % q) for a in range(1, q)}


def S3(q):
    return {(0, b, b) for b in range(q)} | {(a, 0, a) for a in range(1, q)}


def Sstar(q):
    return {(0, b, b) for b in range(q)} | {(a, a, (a + 1) % q) for a in range(1, q)}


def S1(q):
    return {(0, b, b) for b in range(q)} | {(a, a, a) for a in range(1, q)}


def K2(q):
    return {(a, b, (-a - b) % q) for a, b in product(range(q), repeat=2)}


def check_D(out, rng):
    # D1 an Zufallsmengen
    for q, trials in [(3, 600), (4, 600), (5, 300), (6, 150)]:
        cells = list(product(range(q), repeat=3))
        viol = Counter()
        for _ in range(trials):
            S = fill_planes(set(rng.sample(cells, rng.randint(q, 4 * q))), q, rng)
            for b in check_D1(S, q):
                viol[b] += 1
        out.append(f"D1/D2 q={q}: {trials} Zufallsmengen, Verstoesse {dict(viol) or 0}")
    eg = lambda q: Fr(10, isqrt(q)) + Fr(250, q)
    for q in (16, 24, 32, 48):
        res = []
        for nm, fn in (("S1", S1), ("S2", S2), ("S3", S3), ("(6)", Sstar), ("K2", K2)):
            S = fn(q)
            bad = check_D1(S, q)
            st = stats(S, q)
            rho = (st["Z"] + Fr(3 * q, q + 2) * st["T"]) / (q * st["k"])
            d3 = (q < 24) or rho >= 1 - eg(q)
            res.append(f"{nm}:{'ok' if not bad and d3 else 'FEHLER'}")
        out.append(f"D1/D3 Zeugen q={q}: " + ", ".join(res))
    # Paarungsaufzaehlung
    I = range(5)
    Pm = []
    for i in I:
        x, y, z, w = [j for j in I if j != i]
        Pm.append([{x: y, y: x, z: w, w: z}, {x: z, z: x, y: w, w: y}, {x: w, w: x, y: z, z: y}])
    cnt = Counter(sum(p[i][j] != p[j][i] for i, j in combinations(I, 2)) for p in product(*Pm))
    out.append(f"D7 Paarungstupel: {sum(cnt.values())}, Verteilung {sorted(cnt.items())}, Minimum {min(cnt)}")
    # Kette bei den gewaehlten Parametern
    u, beta, t = Fr(1, 625), Fr(71, 10000), Fr(121, 2000)
    eps = u - Fr(1, 10 ** 6)
    ell, r, dL, dH = 1 - u, 1 + 2 * u, 8 * u, 5 * u
    Bq = r / (1 - beta)
    A = ell * (1 - dL - 3 * beta * Bq)
    Cc = beta * Bq + dH
    d1 = 1 - dL - 3 * Bq * Cc / A
    d2 = 1 - dL - Cc / d1
    p = min(d1, d2)
    lhs = p * A * A / (Bq * r) * (1 - Fr(2, 5) * t) * (1 - (Fr(4, 5) + beta / 10) * t)
    a = beta * t * eps / 10
    out.append(f"D5-D7: A={float(A):.6f}, B={float(Bq):.6f}, p={float(p):.6f}, d1,d2>1/2: {d1 > Fr(1,2) and d2 > Fr(1,2)}, "
               f"D7-Marge > 0: {lhs > Fr(4, 5)}, a = {a} = {float(a):.4e}")
    Qs = (21 * 10 ** 6) ** 2
    out.append(f"Q_s-Bedingung 20/sqrt(Q_s)+300/Q_s <= u - eps: {Fr(20, isqrt(Qs)) + Fr(300, Qs) <= u - eps}")
    for eta, Q in [(Fr(8, 10 ** 8), 64 * 10 ** 16), (Fr(1, 10 ** 7), 25 * 10 ** 18)]:
        e = eg(Q)
        margin = 1 - Fr(1, Q) - (3 + eta) * (Fr(1, 3) - (a - e) / 6 + Fr(3, Q))
        out.append(f"D9 eta={float(eta):.0e}, Q={Q:.1e}: a > e(Q): {a > e}, Marge >= 0: {margin >= 0}")
    amax = Fr(1, 100) * Fr(37, 1000) * Fr(1, 4) / 10
    out.append(f"Kettengrenze: 3a/(2-a) bei a_max = {float(3 * amax / (2 - amax)):.3e} < 1.4e-5: "
               f"{3 * amax / (2 - amax) < Fr(14, 10 ** 6)}; 0.889^2 < 4/5: {Fr(889, 1000) ** 2 < Fr(4, 5)}")
    # erste Verbesserung von M6
    b0 = lambda q: (1 - Fr(1, q * q)) / 2
    first = next(q for q in range(24, 5000) if 1 - eg(q) > b0(q))

    def bound(q, b):
        J = (q + 2) * (q + 1) // 2
        G = (1 - Fr(2 * q, (q + 1) ** 2)) * b / 3 + Fr(2, q + 1)
        x = Fr((q - 1) * q ** q) / (q * J * (1 - G) + q + 1)
        return -(-x.numerator // x.denominator)
    imp = bound(first, 1 - eg(first)) > bound(first, b0(first))
    out.append(f"D8: erstes q mit 1 - e^(q) > b0(q): {first}; ganzzahlige Schranke dort strikt besser: {imp}")


if __name__ == "__main__":
    rng = random.Random(20261208)
    out = []
    allok = True
    for q in (9, 15, 21, 27):
        allok &= check_C_local(q, out)
    for q in (21, 27, 33):
        allok &= check_C_account(q, 20, out)
    out.append("C GESAMT: " + ("alle bestanden" if allok else "FEHLER"))
    check_D(out, rng)
    print("\n".join(out))
