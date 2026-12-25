#!/usr/bin/env python3
"""Auffuellen in der Huelle: S = S0 cup (P cap Y_1) cup ... fuer Teilwuerfel Y (k feste Spalten, m = n - k freie).

S0 aus zertifikate/hull_q{q}.json (Erzeuger U, W des Lifts; gefunden mit hull_min.py, siehe Bericht).
Jede Teilmenge von P ist geradeneinfach; S blockiert, weil S0 blockiert.
Gemessen: c = d/Q, L/B, kappa = L/(q^2 d), H0, Lambda3, max m_F, sowie die Schranken
  Satz B:  H0 >= |P \\ S| = (q-1) B - d               (S in P)
  Satz C:  L >= (q-1) B - d + Summe_Y (q-1) q^(m-1) h(m)  (Y disjunkt, alle in P aufgefuellt).
Ausgabe: out/fill_q{q}.csv und stdout.
"""
import csv
import json
import sys
from pathlib import Path

import numpy as np

from hull_min import build_S0_lift
from lv_core import analyse, gfield, h, linear_form, params

OUT = Path(__file__).resolve().parent / "out"
ZERT = Path(__file__).resolve().parent / "zertifikate"


def load_S0(q, add, mul):
    res = json.loads((ZERT / f"hull_q{q}.json").read_text())
    S = build_S0_lift(q, [tuple(u) for u in res["U"]], [tuple(w) for w in res["W"]], add, mul)
    if "full" in res and len(res["full"]["rows"]) < int(S.sum()):
        S = np.zeros_like(S)
        for r in res["full"]["rows"]:
            S[tuple(r)] = 1
    return S


def main():
    q = int(sys.argv[1])
    n, B, Q, J = params(q)
    add, mul = gfield(q)
    P = (linear_form(q, n, [1] * n, add, mul) == 0).astype(np.uint8)
    S0 = load_S0(q, add, mul)
    assert not (S0 & (1 - P)).any()
    plans = [("S0", [])]
    # einzelne Teilwuerfel: k feste Spalten 0..k-1, Werte 0
    for k in range(n - 2, 1, -1):
        plans.append((f"Y(k={k})", [(k, (0,) * k)]))
    # mehrere Teilwuerfel mit k = 3 bzw. k = 2 (verschiedene Werte der festen Spalten)
    for cnt in (2, q, q * q):
        plans.append((f"{cnt}xY(k=3)", [(3, (a // q, a % q, 0)) for a in range(cnt)]))
    for cnt in (2, q):
        plans.append((f"{cnt}xY(k=2)", [(2, (a, 0)) for a in range(cnt)]))
    plans.append(("P (voll)", None))
    rows = []
    for name, cubes in plans:
        if cubes is None:
            S = P.copy()
            bound_fill = 0
        else:
            S = S0.copy()
            bound_fill = 0
            for k, vals in cubes:
                sl = tuple(vals) + (slice(None),) * (n - k)
                S[sl] |= P[sl]
                bound_fill += (q - 1) * q ** (n - k - 1) * h(n - k)
        r = analyse(S, q)
        assert r["geradeneinfach"] and r["blocking"]
        holes_P = int((P & (1 - S)).sum())
        assert r["H0"] >= holes_P == (q - 1) * B - r["d"]
        bound = (q - 1) * B - r["d"] + bound_fill
        assert r["L"] >= bound
        row = dict(q=q, plan=name, size=r["size"], d=r["d"], c=f"{r['c']:.4f}", L=r["L"], H0=r["H0"],
                   Lam3=r["Lam3"], max_m=r["max_m"], L_over_B=f"{r['L_over_B']:.4f}", kappa=f"{r['kappa']:.4f}",
                   schranke_C=bound, kappa_schranke=f"{bound / (q * q * r['d']):.4f}")
        rows.append(row)
        if q == 4 and name in ("Y(k=3)", "Y(k=2)", "2xY(k=2)"):
            tag = name.replace("(", "").replace(")", "").replace("=", "")
            (OUT / f"fill_q4_{tag}.txt").write_text("".join(" ".join(map(str, x)) + "\n" for x in np.argwhere(S)))
        print(" ".join(f"{k}={v}" for k, v in row.items()), flush=True)
    with open(OUT / f"fill_q{q}.csv", "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)


if __name__ == "__main__":
    main()
