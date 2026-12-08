#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026): Scheinkonto R9 aus R3_TQ_3D_REICHWEITE_CHATGPT.md §4.3.

Baut die lokalen Profile S_0, S_1 explizit in [q]^3, zaehlt alle lokalen Groessen
(k, e, X_S, Z_S, T_S, Projektionen, Doppelgeraden, D_S-Histogramm, gerichtete
Paare) und aggregiert sie wie in (25) ueber alle Dreierorientierungen. Danach
werden (25)-(28), K4a, (18), (24), V_j >= 0 und die gerichteten
Marginalkonten exakt (Fractions) geprueft. Aufruf: python3 r3r4_tq_scheinkonto.py
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from math import comb, ceil, sqrt
import sys


def profile(q, kind):
    if kind == 0:
        return {(a, a, a) for a in range(q)}
    return {(0, b, b) for b in range(q)} | {(a, a, a) for a in range(1, q)}


def local_stats(S, q):
    """Alle lokalen Groessen eines 3-Schnitts; Achsen 0,1,2 = x,y,z."""
    st = {"k": len(S) - q, "e": 0, "X": 0, "Z": 0, "T": 0}
    # Ebenen: Klasse c = Ebenen c = const (freie Koordinaten die anderen zwei)
    st["face_types"] = {c: {} for c in range(3)}  # Typ -> Anzahl
    for c in range(3):
        u, v = [i for i in range(3) if i != c]
        for val in range(q):
            pts = [p for p in S if p[c] == val]
            m = len(pts)
            if m == 0:
                st["e"] += 1
                continue
            a = len({p[u] for p in pts})
            b = len({p[v] for p in pts})
            X_F = a * b - m
            delta = q * (m - 1) - X_F
            st["X"] += X_F
            st["Z"] += delta
            if m == 1:
                typ = "single"
            elif m == q and a == q and b == q:
                typ = "perm"
            elif m == 2 and (a == 1 or b == 1):
                # Zweierflaeche in Geradenlage; Richtung der Geraden = variierende Achse
                typ = ("zweier", u if b == 1 else v)
            else:
                typ = ("other", m, a, b)
            st["face_types"][c][typ] = st["face_types"][c].get(typ, 0) + 1
    # Projektionen und Doppelgeraden je Richtung i (Gerade in Richtung i)
    st["proj"], st["dbl"] = {}, {}
    for i in range(3):
        rest = [j for j in range(3) if j != i]
        lines = {}
        for p in S:
            key = tuple(p[j] for j in rest)
            lines[key] = lines.get(key, 0) + 1
        st["proj"][i] = len(lines)
        st["dbl"][i] = sum(1 for c in lines.values() if c == 2)
        assert all(c <= 2 for c in lines.values())
    # Aussenpunkte: D_S und gerichtete Achsmengen
    occ = {}
    for i in range(3):
        rest = [j for j in range(3) if j != i]
        occ[i] = {tuple(p[j] for j in rest) for p in S}
    st["Dhist"], st["dirset"] = {}, {}
    for w in product(range(q), repeat=3):
        if w in S:
            continue
        axes = tuple(i for i in range(3)
                     if tuple(w[j] for j in range(3) if j != i) in occ[i])
        st["Dhist"][len(axes)] = st["Dhist"].get(len(axes), 0) + 1
        st["dirset"][axes] = st["dirset"].get(axes, 0) + 1
    st["T"] = st["Dhist"].get(3, 0)
    return st


def relabel(S, perm_axis):
    """S_1 hat die volle Permutation in Klasse x; verschiebe sie auf Achse perm_axis."""
    order = [perm_axis] + [i for i in range(3) if i != perm_axis]
    out = set()
    for p in S:
        r = [0, 0, 0]
        for src, dst in enumerate(order):
            r[dst] = p[src]
        out.add(tuple(r))
    return out


def check(q, out):
    n, B = q + 2, q ** q
    J, Q, ks = comb(n, 2), q - 1, q - 1
    M = B // q
    F = Fr(q * J, 3) + q + 1 - Fr(2 * q * n, 3)
    ok = []
    ok.append(("F_q = (q^3-q^2+6)/6", F == Fr(q ** 3 - q ** 2 + 6, 6)))
    d = 3 * ks * ceil(Fr((q - 1) * B) / (3 * ks * F))
    a_star = d // ks
    h = F * d - (q - 1) * B
    ok.append(("a_* in 3Z, h_* ganz >= 0, a_* <= M",
               a_star % 3 == 0 and h.denominator == 1 and h >= 0 and a_star <= M))

    S0 = profile(q, 0)
    S1 = {ax: relabel(profile(q, 1), ax) for ax in range(3)}
    L0 = local_stats(S0, q)
    L1 = {ax: local_stats(S1[ax], q) for ax in range(3)}
    # lokale Werte (23)
    s = L1[0]
    ok.append(("(23) k=q-1,e=0,X=qk,Z=2qk,T=0, Projektionsueberschuss 2k",
               s["k"] == ks and s["e"] == 0 and s["X"] == q * ks and s["Z"] == 2 * q * ks
               and s["T"] == 0 and sum(s["proj"].values()) - 3 * q == 2 * ks))
    ok.append(("S_0: k=e=X=Z=T=0", all(L0[x] == 0 for x in "keXZT")))
    ok.append(("D_S <= 2 in S_0, S_1", max(L0["Dhist"]) <= 2
               and all(max(L1[a]["Dhist"]) <= 2 for a in range(3))))
    # R3 (9) lokal an S_1 (T~ = 0, e = 0)
    sq = Fr(q - 1, q)
    rq = sq / 12 * (3 + sq + Fr(sqrt(float((3 + sq) ** 2 + 24))))
    ok.append(("R3 (9) an S_1", s["Z"] >= 3 * (sq - rq) * q * ks))

    # Aggregat je Dreierorientierung: a_*/3 aktive Schnitte je Permutationsachse
    def agg(key):
        return {ax: L1[ax][key] for ax in range(3)}, L0[key]
    per = a_star // 3
    sum_k = per * sum(L1[a]["k"] for a in range(3)) + (M - a_star) * L0["k"]
    ok.append(("Sum_S k = d je Orientierung", sum_k == d))
    # Flaechentypen je Flaechenorientierung (Klasse c = Ebenen c = const)
    face_ok, face_rep = True, {}
    for c in range(3):
        tot = {}
        for ax in range(3):
            for typ, cnt in L1[ax]["face_types"][c].items():
                tot[typ] = tot.get(typ, 0) + per * cnt
        for typ, cnt in L0["face_types"][c].items():
            tot[typ] = tot.get(typ, 0) + (M - a_star) * cnt
        u, v = [i for i in range(3) if i != c]
        want = {"perm": Fr(d, 3 * ks), ("zweier", u): Fr(d, 3), ("zweier", v): Fr(d, 3),
                "single": B - Fr(d, 3 * ks) - Fr(2 * d, 3)}
        face_rep[c] = tot
        face_ok &= tot == want
    ok.append(("Flaechentypen je Orientierung: d/(3k) perm, je d/3 Zweier pro Geradenrichtung, Rest single",
               face_ok))
    # Projektionen und Doppelgeraden je Richtung
    proj_ok = all(per * sum(L1[a]["proj"][i] for a in range(3)) + (M - a_star) * L0["proj"][i]
                  == B + Fr(2 * d, 3) for i in range(3))
    dbl_ok = all(per * sum(L1[a]["dbl"][i] for a in range(3)) == Fr(d, 3) for i in range(3))
    ok.append(("|pi_i| = B + 2d/3 je Richtung (aus Schnitten)", proj_ok))
    ok.append(("d/3 Doppelgeraden je Richtung", dbl_ok))
    # gerichtete Achspaare je Orientierung
    pair_ok, dir1 = True, {}
    for pair in combinations(range(3), 2):
        cnt = per * sum(L1[a]["dirset"].get(pair, 0) for a in range(3)) \
            + (M - a_star) * L0["dirset"].get(pair, 0)
        pair_ok &= cnt == Fr(q * d, 3)
    for i in range(3):
        dir1[i] = per * sum(L1[a]["dirset"].get((i,), 0) for a in range(3)) \
            + (M - a_star) * L0["dirset"].get((i,), 0)
    ok.append(("gerichtetes Paar je Orientierung = qd/3 = X/J", pair_ok))

    # globale Konten (26), (27)
    N = B + d
    X, Z, P1 = Fr(q * J * d, 3), Fr(2 * q * J * d, 3), Fr(2 * n * d, 3)
    ok.append(("Z = q(Jd+E) - X", Z == q * J * d - X))
    V = q ** n - N
    V0, V2 = h, X
    V1 = V - h - X
    ok.append(("V_1 >= 0", V1 >= 0))
    ok.append(("K4a exakt mit H_0 = h_*, G = 0",
               (q * J + q + 1) * d == (q - 1) * B + V0 + q * P1 + Z + 0))
    sumD = V1 + 2 * V2
    ok.append(("Sum D = q Sum|pi_i| - nN", sumD == q * n * (B + Fr(2 * d, 3)) - n * N))
    # Einzelrichtungen: Aussenpunkte mit genau Richtung i, global
    V1i = q * (B + Fr(2 * d, 3)) - N - (n - 1) * Fr(q * d, 3)
    ok.append(("V_1 je Richtung gleich und >= 0, n*V_1^(i) = V_1", V1i >= 0 and n * V1i == V1))
    # lokal sichtbares D_S=1 in Richtung i (Dreierorientierung) gegen global
    # global: Punkte mit D=1 (dir i) + D=2 mit Paar {i,j}, j ausserhalb der Dreiergruppe
    loc1_ok = all(dir1[i] == V1i + (n - 3) * Fr(q * d, 3) for i in range(3))
    ok.append(("lokal D_S=1 je Richtung = Einschraenkung von (27)", loc1_ok))
    # Momente (28)
    trip = comb(n, 3)
    loc0 = per * sum(sum(L1[a]["Dhist"].values()) for a in range(3)) \
        + (M - a_star) * sum(L0["Dhist"].values())
    m1 = per * sum(sum(j * c for j, c in L1[a]["Dhist"].items()) for a in range(3)) \
        + (M - a_star) * sum(j * c for j, c in L0["Dhist"].items())
    m2 = per * sum(L1[a]["Dhist"].get(2, 0) for a in range(3)) + (M - a_star) * L0["Dhist"].get(2, 0)
    ok.append(("(28) Zeile 1", trip * loc0 == comb(n, 3) * V))
    ok.append(("(28) Zeile 2", trip * m1 == comb(n - 1, 2) * (V1 + 2 * V2)))
    ok.append(("(28) Zeile 3", trip * m2 == q * X))
    ok.append(("(18) Z >= A_q(nd - P_1)", Z >= Fr((q + 1) ** 2, 2) * (n * d - P1)))
    ratio = (Z + q * P1) / (q * J * d)
    ok.append(("(24) Quote = 2/3 + 4/(3(q+1))", ratio == Fr(2, 3) + Fr(4, 3 * (q + 1))))

    out.append(f"q={q}: d={d}, h_*={h}, X={X}, V_1={V1}, a_*/M={Fr(a_star, M)}, "
               f"d*q^2/B={float(Fr(d * q * q, B)):.4f}, Quote={float(ratio):.4f}")
    bad = [name for name, v in ok if not v]
    out.append(f"  {len(ok) - len(bad)}/{len(ok)} Pruefungen bestanden" + (f"; FEHLER: {bad}" if bad else ""))
    return not bad


if __name__ == "__main__":
    out, allok = [], True
    for q in range(3, 9):
        allok &= check(q, out)
    out.append("GESAMT: " + ("alle bestanden" if allok else "FEHLER"))
    print("\n".join(out))
    sys.exit(0 if allok else 1)
