#!/usr/bin/env python3
"""Sternrelaxation einer schweren K-freien Flaeche (CP-SAT). Nicht Teil von run_all.sh; erzeugt witness/.

Gegenstand: eine Flaeche F0 der Richtung {1,2} mit den m Zeilen (s,s), s < m (alle aus R), und ihre q Wuerfel
c_l = F0 x [q]_l, l = 0..q-1. Ebene 0 jedes Wuerfels ist F0. Unbekannt sind die Zeilen der Wuerfel ausserhalb
von F0, je mit Marke K oder R. Verlangt wird alles, was ein geradeneinfaches blockierendes S = K u R mit
konfliktfreiem K (P_KR = 0, wie im Muldenprofil) innerhalb dieses Sterns erfuellen muss:

  (a) jede Ebene jedes Wuerfels enthaelt eine Zeile (Deckung), jede Gerade hoechstens eine;
  (b) jeder Wuerfel hat Ueberschuss k = m - 1, also genau q - 1 Zeilen ausserhalb von F0;
  (c) K ist ein Code: hoechstens ein Wort je Ebene, hoechstens eine K-Landung je Zelle von F0;
  (d) K ist konfliktfrei: in den drei Ebenen eines K-Worts liegt keine weitere Zeile, auf seiner Landezelle
      landet keine weitere Zeile, und die Landezelle liegt ausserhalb der Kreuze von F0;
  (e) verlustfrei auf F0: jede Zelle ausserhalb von S hat hoechstens zwei Nachbarn in S.

Modus "opus": zusaetzlich ist jede Zelle ausserhalb der Kreuze ein Nichtloch (Loecher von F0 = Kreuze,
wie im Muldenprofil aus LEMMA_Z_KD_OPUS.md §4). Nach Folgerung L3 unerfuellbar fuer m^2 != q.
Modus "tief": maximiere die Zahl der K-Woerter um F0. Nach Folgerung L3 hoechstens (q-m)^2 - |m^2 - q|;
die Suche endet, sobald diese bewiesene Schranke erreicht ist (Status dann FEASIBLE).
"""
import sys
import time
from pathlib import Path

from ortools.sat.python import cp_model

HERE = Path(__file__).resolve().parent
SEED = 20261224


def build(q, m, mode):
    M = cp_model.CpModel()
    L = range(q)
    A = range(q)
    Z = range(1, q)
    xK = {(l, a, b, z): M.NewBoolVar(f"K{l}_{a}_{b}_{z}") for l in L for a in A for b in A for z in Z}
    xR = {(l, a, b, z): M.NewBoolVar(f"R{l}_{a}_{b}_{z}") for l in L for a in A for b in A for z in Z}
    for key in xK:
        M.Add(xK[key] + xR[key] <= 1)
    x = {key: xK[key] + xR[key] for key in xK}
    big = q * q
    for l in L:
        # (b)
        M.Add(sum(x[l, a, b, z] for a in A for b in A for z in Z) == q - 1)
        # (a) Ebenen x_l = z, x_1 = a, x_2 = b; (c), (d) je Ebene
        for z in Z:
            pl = [(l, a, b, z) for a in A for b in A]
            M.Add(sum(x[k] for k in pl) >= 1)
            nK = sum(xK[k] for k in pl)
            M.Add(nK <= 1)
            M.Add(sum(x[k] for k in pl) <= 1 + big * (1 - nK))
        for a in A:
            pl = [(l, a, b, z) for b in A for z in Z]
            own = 1 if a < m else 0
            M.Add(own + sum(x[k] for k in pl) >= 1)
            nK = sum(xK[k] for k in pl)
            M.Add(nK <= 1)
            M.Add(own + sum(x[k] for k in pl) <= 1 + big * (1 - nK))
        for b in A:
            pl = [(l, a, b, z) for a in A for z in Z]
            own = 1 if b < m else 0
            M.Add(own + sum(x[k] for k in pl) >= 1)
            nK = sum(xK[k] for k in pl)
            M.Add(nK <= 1)
            M.Add(own + sum(x[k] for k in pl) <= 1 + big * (1 - nK))
        # (a) Geraden
        for a in A:
            for b in A:
                cap = 0 if (a == b and a < m) else 1
                M.Add(sum(x[l, a, b, z] for z in Z) <= cap)
        for b in A:
            for z in Z:
                M.Add(sum(x[l, a, b, z] for a in A) <= 1)
        for a in A:
            for z in Z:
                M.Add(sum(x[l, a, b, z] for b in A) <= 1)
    nKcell = {}
    for a in A:
        for b in A:
            if a == b and a < m:
                continue
            land = [(l, a, b, z) for l in L for z in Z]
            iota = (1 if a < m else 0) + (1 if b < m else 0)
            nK = sum(xK[k] for k in land)
            nKcell[a, b] = nK
            M.Add(nK <= 1)                                             # (c)
            M.Add(iota + sum(x[k] for k in land) <= 2)                 # (e)
            if iota > 0:
                M.Add(nK == 0)                                         # (d) Landezelle ausserhalb der Kreuze
            else:
                M.Add(sum(x[k] for k in land) <= 1 + big * (1 - nK))   # (d)
                if mode == "opus":
                    M.Add(nK == 1)
    total_K = sum(xK.values())
    if mode == "tief":
        M.Maximize(total_K)
    return M, xK, xR


class Halt(cp_model.CpSolverSolutionCallback):
    def __init__(self, bound):
        super().__init__()
        self.bound = bound

    def on_solution_callback(self):
        if self.ObjectiveValue() >= self.bound:
            self.StopSearch()


def solve(q, m, mode, limit):
    M, xK, xR = build(q, m, mode)
    S = cp_model.CpSolver()
    S.parameters.max_time_in_seconds = limit
    S.parameters.num_workers = 4
    S.parameters.random_seed = SEED
    t0 = time.time()
    st = S.Solve(M, Halt((q - m) ** 2 - abs(m * m - q))) if mode == "tief" else S.Solve(M)
    dt = time.time() - t0
    name = S.StatusName(st)
    rows = []
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        for key, v in xK.items():
            if S.Value(v):
                rows.append(key + ("K",))
        for key, v in xR.items():
            if S.Value(v):
                rows.append(key + ("R",))
        rows.sort()
    return name, dt, rows, (S.ObjectiveValue() if mode == "tief" and rows else None)


def main():
    limit = float(sys.argv[1]) if len(sys.argv) > 1 else 300.0
    (HERE / "witness").mkdir(exist_ok=True)
    cases = []
    for q in (5, 7, 9, 11):
        for m in range(2, (q + 1) // 2 + 1):
            cases.append((q, m))
    print(f"Sternrelaxation, CP-SAT, Zeitlimit {limit:.0f} s je Fall, vier Threads, Seed {SEED}")
    for q, m in cases:
        for mode in ("opus", "tief"):
            name, dt, rows, obj = solve(q, m, mode, limit)
            nK = sum(1 for r in rows if r[4] == "K")
            bound = (q - m) ** 2 - abs(m * m - q)
            pred = (f"Schranke (q-m)^2-|m^2-q| = {bound}" if mode == "tief" else
                    ("m^2 = q: keine Aussage" if m * m == q else "m^2 != q: unerfuellbar (Folgerung L3)"))
            print(f"q={q} m={m} {mode}: {name} {dt:.1f}s K-Woerter={nK if rows else '-'} | {pred}", flush=True)
            if rows:
                f = HERE / "witness" / f"stern_q{q}_m{m}_{mode}.txt"
                f.write_text("".join(f"{l} {a} {b} {z} {mk}\n" for l, a, b, z, mk in rows))


if __name__ == "__main__":
    main()
