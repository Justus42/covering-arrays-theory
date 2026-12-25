#!/usr/bin/env python3
"""Pruefer fuer Satz A, Satz B und den Bau E (Ebene plus Geraden) aus docs/fernziel/LEMMA_Z_LV_OPUS.md.

Satz A: Fuer jedes geradeneinfache blockierende S gilt 2L <= (q^3+q^2+2) d - 2(q-1) B, also L/(q^2 d) <= (q+1)/2,
        Gleichheit genau fuer lateinische Hyperwuerfel (|S| = q^(q+1)). Geprueft am Paritaetscode P (q = 4, 5, 7):
        kappa = (q+1)/2 exakt (Brueche), und an den Vergleichsmengen der Gegenlese (CA(4250;5,7,5), CA(362)-Zeuge).
Satz B: S in P  =>  H0 >= |P \\ S| = (q-1) B - d; allgemein H0 >= (q-1) B - d - (q^2+q-3) |S \\ P|.
        Geprueft an zufaelligen Stoerungen der Huellenmengen (Punkte ausserhalb von P hinzu, Abstand 1 erlaubt nicht:
        nur Loecher werden hinzugefuegt, damit S geradeneinfach bleibt).
Bau E:  u_1..u_{q+2} in F_q^3 paarweise verschieden; e ein Punkt von PG(2,q) ausserhalb der Richtungsmenge D,
        Ebene pi durch 0 mit e in ihrer Ferngeraden ell; W = pi cup (Gerade in Richtung e in jeder Parallelebene).
        Dann trifft W jede Gerade mit Richtung in D, |W| = q^2 + q(q-1), also c0 = q(q-1).
"""
from fractions import Fraction as Fr
from itertools import combinations, product
from pathlib import Path

import numpy as np

from hull_min import build_S0_lift, vec_add, vec_neg, vec_scale
from lv_core import analyse, fmt, from_rows, gfield, linear_form, params

ROOT = Path(__file__).resolve().parents[3]


def check_A(r, q):
    n, B, Q, J = params(q)
    lhs = 2 * r["L"]
    rhs = (q ** 3 + q ** 2 + 2) * r["d"] - 2 * (q - 1) * B
    assert lhs <= rhs, "Satz A verletzt"
    assert Fr(r["L"], q * q * r["d"]) <= Fr(q + 1, 2)
    return lhs == rhs


def bau_E(q):
    """Gibt (S0, W, U, D) des Baus E zurueck und prueft die Blockade in AG(3,q) direkt."""
    n, B, Q, J = params(q)
    add, mul = gfield(q)
    rng = np.random.default_rng(7 + q)
    pts = list(product(range(q), repeat=3))
    U = [pts[k] for k in rng.choice(len(pts), size=n, replace=False)]

    def norm(v):
        f = next(x for x in v if x != 0)
        finv = next(c for c in range(1, q) if mul[f, c] == 1)
        return vec_scale(finv, v, mul)

    D = {norm(vec_add(U[i], vec_neg(U[j], q, add), add)) for i, j in combinations(range(n), 2)}
    proj = sorted({norm(p) for p in pts if any(p)})
    e = next(p for p in proj if p not in D)          # Richtung ausserhalb D (|D| < q^2+q+1)
    f = next(p for p in proj if p != e)
    pi = {vec_add(vec_scale(a, e, mul), vec_scale(b, f, mul), add) for a in range(q) for b in range(q)}
    t = next(p for p in pts if p not in pi)          # pi + s t, s = 1..q-1: die uebrigen Parallelebenen
    W = set(pi)
    for s in range(1, q):
        base = vec_scale(s, t, mul)
        for a in range(q):                           # Gerade in Richtung e in der Ebene pi + s t
            W.add(vec_add(base, vec_scale(a, e, mul), add))
    W = sorted(W)
    assert len(W) == q * q + q * (q - 1)
    Wset = set(W)
    for v in D:
        for p in pts:
            assert any(vec_add(p, vec_scale(a, v, mul), add) in Wset for a in range(q)), "Bau E blockiert nicht"
    return build_S0_lift(q, U, W, add, mul)


def main():
    for q in (4, 5, 7):
        n, B, Q, J = params(q)
        add, mul = gfield(q)
        P = (linear_form(q, n, [1] * n, add, mul) == 0).astype(np.uint8)
        r = analyse(P, q)
        eq = check_A(r, q)
        assert eq and Fr(r["L"], q * q * r["d"]) == Fr(q + 1, 2)
        print(f"Satz A, Paritaetscode q={q}: {fmt(r)}  kappa = (q+1)/2 exakt, Gleichheit in Satz A")
        rE = analyse(bau_E(q), q)
        assert rE["geradeneinfach"] and rE["blocking"] and rE["d"] == q * (q - 1) * Q
        check_A(rE, q)
        assert rE["H0"] >= (q - 1) * B - rE["d"]
        print(f"Bau E q={q}: {fmt(rE)}  c0 = q(q-1) = {q * (q - 1)}; Satz B: H0 >= {(q - 1) * B - rE['d']}")
    # Vergleichsmengen der Gegenlese
    fz = ROOT / "scripts" / "fernziel"
    for name, q, path in (("CA(4250;5,7,5)", 5, ROOT / "results" / "phase7" / "CA_4250_5_7_5.txt"),
                          ("CA(362) Zeuge", 4, fz / "lemma_z_kd" / "hint" / "q4_N362_S.txt")):
        rows = [tuple(map(int, l.split())) for l in open(path) if l.strip()]
        r = analyse(from_rows(rows, q), q)
        check_A(r, q)
        print(f"Vergleich {name}: {fmt(r)}  Satz A erfuellt")
    # Satz B allgemein (braucht keine Blockade): zufaellige Teilmenge von P plus gierig hinzugefuegte Loecher ausserhalb P
    for q in (4, 5):
        n, B, Q, J = params(q)
        add, mul = gfield(q)
        P = (linear_form(q, n, [1] * n, add, mul) == 0).astype(np.uint8)
        rng = np.random.default_rng(11 + q)
        S = (P & (rng.random(P.shape) < 0.3)).astype(np.uint8)
        outside = np.argwhere(P == 0)
        checked = pos = 0
        added = 0
        for trial in range(20000):
            x = tuple(outside[rng.integers(len(outside))])
            if S[x]:
                continue
            free = all(S[tuple(x[:i]) + (slice(None),) + tuple(x[i + 1:])].sum() == 0 for i in range(n))
            if not free:
                continue
            S[x] = 1
            added += 1
            if added % 10 == 1:
                r = analyse(S, q, faces=False)
                assert r["geradeneinfach"]
                U = int((S & (1 - P)).sum())
                bound = (q - 1) * B - r["d"] - (q * q + q - 3) * U
                assert r["H0"] >= bound, "Satz B verletzt"
                checked += 1
                if bound > 0:
                    pos += 1
                    last = (U, r["H0"], bound)
        print(f"Satz B q={q}: {checked} Pruefpunkte erfuellt, davon {pos} mit positiver Schranke; "
              f"letzter solcher: |S \\ P|={last[0]}, H0={last[1]} >= {last[2]}")


if __name__ == "__main__":
    main()
