#!/usr/bin/env python3
"""Pruefrechnung (Claude, 08.12.2026) zu R3_TQ_ITERATION_FABLE.md (F-1, Dreibein-Konto) und
R3_TQ_M3PLUS_KONSTANTE_CHATGPT.md (Auftrag F).

T1: Dreibein D_q (q ungerade 5..31): k, X, Z, T = 0, lochfrei, keine Geradenwiederholung, rho = 3(q+1)/(2q).
T2: Kontenlemma A1-A4 fuer das reine D_q-Konto (q = 11, 13, 17, 19), dazu a_* <= q^(q-2) (Codegroesse).
T3: konkrete Flaechentreue (N2) und F2 (N4) im vollen Wuerfel [5]^7 mit Zentren aus dem erweiterten
    Reed-Solomon-Code [6,3,4] ueber F_5 (plus Nullkoordinate): alle 3-Schnitte, alle 2-Flaechen, alle 4-Schnitte.
T4: Auftrag F: Leerwertkoeffizient F_3 (F1) aus den in der C-Abnahme geprueften Momenten, c_3-Entwicklung,
    C_min = 10 bei q = 75, 81; abgeschnittener S_2-Typ rho = 3 - 2p/q.
"""
import os
import sys
from collections import defaultdict
from fractions import Fraction as Fr
from itertools import combinations, product
from math import ceil, comb

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from r3r4_tq_m3_abnahme import stats  # noqa: E402
from r3r4_tq_a2b2_abnahme import mixed_account  # noqa: E402


def dreibein(q):
    h = (q - 1) // 2
    return ({(0, b, b) for b in range(1, h + 1)} | {(a, 0, a + h) for a in range(1, h + 1)}
            | {(a, a, 0) for a in range(h + 1, 2 * h + 1)})


def t1(out):
    allok = True
    for q in range(5, 33, 2):
        h = (q - 1) // 2
        st = stats(dreibein(q), q)
        k = st["k"]
        rho = (st["Z"] + Fr(3 * q, q + 2) * st["T"]) / (q * k)
        ok = (k == h - 1 and st["e"] == 0 and st["T"] == 0 and st["r"] == 0
              and st["X"] == 3 * h * (h - 1) and st["Z"] == 3 * k * (h + 1) and rho == Fr(3 * (q + 1), 2 * q))
        allok &= ok
    out.append(f"T1 Dreibein q = 5..31 ungerade: {'alle bestanden' if allok else 'FEHLER'} "
               f"(k = h-1, X = 3h(h-1), Z = 3k(h+1), T = 0, r_S = 0, rho = 3(q+1)/(2q))")
    return allok


def t2(out):
    allok = True
    for q in (11, 13, 17, 19):
        res, why = mixed_account(q, [(dreibein(q), 6)])
        if res is None:
            out.append(f"T2 q={q}: nicht zulaessig ({why})")
            continue
        o, t, bad, rbar, quo, dq = res
        k = (q - 3) // 2
        # a_* aus d: d = m * 6k, a_* = 6m
        n, B = q + 2, q ** q
        J = comb(n, 2)
        F = q * J * (1 - rbar / 3) + q + 1 - q * n
        m = ceil(Fr((q - 1) * B) / (F * 6 * k))
        a_star = 6 * m
        code = q ** (q - 2)
        ok = not bad and F == Fr(q ** 3 - 2 * q * q - 5 * q + 2, 4)
        allok &= ok if q >= 13 else True
        out.append(f"T2 q={q}: {o}/{t}{' FEHLER ' + str(bad) if bad else ''}; F = (q^3-2q^2-5q+2)/4: "
                   f"{F == Fr(q ** 3 - 2 * q * q - 5 * q + 2, 4)}; rho_bar={rbar}; Quote={float(quo):.4f}; "
                   f"d q^2/B = {float(dq):.3f}; a_*/Codegroesse = {float(Fr(a_star, code)):.3f} "
                   f"({'passt' if a_star <= code else 'ZU GROSS'})")
    return allok


def rs_code_q5():
    """erweiterter RS-Code [6,3,4] ueber F_5: Auswertung von a0 + a1 x + a2 x^2 an 0..4 plus a2, dann Nullkoordinate."""
    q = 5
    words = []
    for a0, a1, a2 in product(range(q), repeat=3):
        w = [(a0 + a1 * x + a2 * x * x) % q for x in range(q)] + [a2, 0]
        words.append(tuple(w))
    md = min(sum(1 for u, v in zip(w1, w2) if u != v) for w1, w2 in combinations(words, 2))
    return words, md


def t3(out):
    q, n = 5, 7
    centers, md = rs_code_q5()
    cset = set(centers)
    D = sorted(dreibein(q))
    face = defaultdict(set)        # (frei-Achsen, fixierte Werte) -> Menge der Kennzahlen
    cut_k = {}
    multi = 0
    for T in combinations(range(n), 3):
        rest = [i for i in range(n) if i not in T]
        # Zentren je Schnitt
        bycut = defaultdict(list)
        for c in centers:
            bycut[tuple(c[i] for i in rest)].append(c)
        for fix in product(range(q), repeat=n - 3):
            cs = bycut.get(fix, [])
            if len(cs) > 1:
                multi += 1
            if cs:
                c = cs[0]
                # lokale Achse j von D_q -> globale Achse T[j]; Werte so verschoben, dass schwere Ebene bei c liegt
                S = {tuple((p[j] + c[T[j]]) % q for j in range(3)) for p in D}
            else:
                S = {(a, a, a) for a in range(q)}
            cut_k[(T, fix)] = len(S) - q
            for j in range(3):
                u, v = [x for x in range(3) if x != j]
                for val in range(q):
                    pts = [p for p in S if p[j] == val]
                    key_fix = dict(zip(rest, fix))
                    key_fix[T[j]] = val
                    fk = (tuple(sorted((T[u], T[v]))), tuple(sorted(key_fix.items())))
                    a = len({p[u] for p in pts})
                    b = len({p[v] for p in pts})
                    if T[u] > T[v]:
                        a, b = b, a
                    face[fk].add((len(pts), a, b))
    inconsistent = sum(1 for v in face.values() if len(v) > 1)
    # F2 je 4-Schnitt: Summe k ueber jede der vier Zerlegungen gleich
    f2bad = 0
    for I in combinations(range(n), 4):
        rest = [i for i in range(n) if i not in I]
        for fix in product(range(q), repeat=n - 4):
            sums = set()
            for x in I:
                T = tuple(i for i in I if i != x)
                tot = 0
                for val in range(q):
                    fd = dict(zip(rest, fix))
                    fd[x] = val
                    rest3 = [i for i in range(n) if i not in T]
                    tot += cut_k[(T, tuple(fd[i] for i in rest3))]
                sums.add(tot)
            f2bad += len(sums) > 1
    out.append(f"T3 [5]^7, {len(centers)} Zentren (Mindestabstand {md}): Schnitte mit >1 Zentrum: {multi}; "
               f"2-Flaechen mit uneinheitlichen Kennzahlen: {inconsistent} von {len(face)}; "
               f"4-Schnitte mit F2-Verstoss: {f2bad}")
    return md >= 4 and multi == 0 and inconsistent == 0 and f2bad == 0


def t4(out):
    ok = []
    for q in (21, 27, 33, 75, 81):
        n, J = q + 2, comb(q + 2, 2)
        h = q - 1
        # Momente je Einheit d aus der C-Abnahme (dort exakt nachgerechnet)
        HOO = Fr(4 * q, 9) - 1 - Fr(1, q)
        HOA = 2 * (Fr(2, 3) - Fr(1, q))
        HAA = Fr(2)
        KN = Fr(2 * q, 9) - 1 - Fr(1, q)
        K1 = Fr(1, 3) - Fr(1, q)
        LO, LA = Fr(2, 3) - Fr(1, q), Fr(1)
        X = comb(h, 2) * HOO + 3 * h * HOA + 3 * HAA
        Z = q * J - X
        P1 = h * LO + 3 * LA
        G = comb(h - 1, 2) * (KN - 3 * K1) + 3 * comb(h, 2) * K1 + comb(2, 2) * 1
        F3 = q * J + q + 1 - (Z + G + q * P1)
        ok.append((q, F3 == Fr(q ** 3 - 7 * q * q + 13 * q + 9, 9) + Fr(2, q)))
    out.append("T4 F_3 (F1) aus C-Momenten: " + ", ".join(f"q={q}: {'ok' if v else 'FEHLER'}" for q, v in ok))
    for q in (75, 81):
        c3 = Fr(q * q * (q - 1)) / (Fr(q ** 3 - 7 * q * q + 13 * q + 9, 9) + Fr(2, q))
        out.append(f"T4 q={q}: c_3 = {float(c3):.4f}, C_min = {ceil(c3)}, Entwicklung 9+54/q+261/q^2 = "
                   f"{9 + 54 / q + 261 / q ** 2:.4f}")
    for q in (40, 80):
        p = 39 * q // 40
        S = ({(0, b, b) for b in range(1, p)} | {(a, 0, (a + 1) % p) for a in range(1, p)}
             | {(a, a, a) for a in range(p, q)})
        st = stats(S, q)
        rho = (st["Z"] + Fr(3 * q, q + 2) * st["T"]) / (q * st["k"])
        out.append(f"T4 abgeschnittenes S_2 q={q}: k={st['k']} (p-2={p - 2}), T={st['T']}, e={st['e']}, "
                   f"rho={rho} = 3-2p/q: {rho == 3 - Fr(2 * p, q)}")
    return all(v for _, v in ok)


if __name__ == "__main__":
    out = []
    r = [t1(out), t2(out), t3(out), t4(out)]
    out.append("GESAMT: " + ("alle bestanden" if all(r) else "FEHLER"))
    print("\n".join(out))
