#!/usr/bin/env python3
"""CP-SAT zu docs/fernziel/LEMMA_Z_KD_OPUS.md, Abschnitt 5: Wie weit kann der Ueberschuss
in K-armen Wuerfeln sitzen?

Modell (q, N0, K0): S, K Teilmengen von [q]^(q+2) mit
  |S| <= N0, |K| >= K0, K in S,
  jede 2-Flaeche trifft S (blockierend), jede Gerade hat hoechstens ein Wort von S,
  jede 2-Flaeche hat hoechstens ein Wort von K (Mindestabstand 3).
Ziel: max bzw. min  Summe_c u(c) k(c),  u(c) = q - |K n c|, k(c) = |S n c| - q, c alle Dreierschnitte.
Ausgewertet wird mit den tatsaechlichen |S|, |K| der Loesung: das Verhaeltnis
(Summe u k / Summe k) / Mittel u misst die Korrelation von Defekt und Ueberschuss.

Aufruf: python3 solve.py q N0 K0 {max|min} Sekunden [hint_S hint_K]
        python3 solve.py q 0 K0 cube<t> Sekunden   (nur Code: gibt es einen Abstand-3-Code mit K0
        Woertern und einem Wuerfel mit Defekt >= t? Wegen der Symmetrie wird der Wuerfel festgelegt.)
Schreibt Zeugen nach witness/ (nur bei Status OPTIMAL oder FEASIBLE) und eine Zeile nach stdout.
Nicht Teil von run_all.sh; check.py prueft die Zeugen.
"""
import sys
from itertools import combinations, product
from math import comb
from pathlib import Path

from ortools.sat.python import cp_model

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent


def load(path):
    return sorted({tuple(map(int, ln.split())) for ln in Path(path).read_text().splitlines() if ln.strip()})


def drop(r, idx):
    return tuple(v for c, v in enumerate(r) if c not in idx)


def main():
    q, N0, K0 = map(int, sys.argv[1:4])
    sense, secs = sys.argv[4], float(sys.argv[5])
    hint = sys.argv[6:8]
    n = q + 2
    B = q**q
    d = N0 - B
    pts = list(product(range(q), repeat=n))
    if sense.startswith("cube"):
        t = int(sense[4:])
        m = cp_model.CpModel()
        k = {p: m.NewBoolVar("") for p in pts}
        m.Add(sum(k.values()) == K0)
        for dr in combinations(range(n), 2):
            groups = {}
            for p in pts:
                groups.setdefault(drop(p, dr), []).append(p)
            for F in groups.values():
                m.AddAtMostOne([k[p] for p in F])
        m.Add(sum(k[p] for p in pts if all(x == 0 for x in p[3:])) <= q - t)
        sol = cp_model.CpSolver()
        sol.parameters.max_time_in_seconds = secs
        sol.parameters.num_workers = 4
        sol.parameters.random_seed = 20261224
        st = sol.Solve(m)
        print(f"q{q}_K{K0}_Wuerfeldefekt>={t}: {sol.StatusName(st)} Zeit={sol.WallTime():.1f}s", flush=True)
        return
    m = cp_model.CpModel()
    s = {p: m.NewBoolVar("") for p in pts}
    k = {p: m.NewBoolVar("") for p in pts}
    for p in pts:
        m.AddImplication(k[p], s[p])
    m.Add(sum(s.values()) <= N0)
    m.Add(sum(k.values()) >= K0)
    for dr in combinations(range(n), 2):
        groups = {}
        for p in pts:
            groups.setdefault(drop(p, dr), []).append(p)
        for F in groups.values():
            m.AddBoolOr([s[p] for p in F])
            m.AddAtMostOne([k[p] for p in F])
    for i in range(n):
        groups = {}
        for p in pts:
            groups.setdefault(drop(p, (i,)), []).append(p)
        for L in groups.values():
            m.AddAtMostOne([s[p] for p in L])
    prods = []
    for T in combinations(range(n), 3):
        groups = {}
        for p in pts:
            groups.setdefault(drop(p, T), []).append(p)
        for c in groups.values():
            u = m.NewIntVar(0, q, "")
            kc = m.NewIntVar(0, q * q - q, "")
            m.Add(u == q - sum(k[p] for p in c))
            m.Add(kc == sum(s[p] for p in c) - q)
            pr = m.NewIntVar(0, q * (q * q - q), "")
            m.AddMultiplicationEquality(pr, [u, kc])
            prods.append(pr)
    obj = sum(prods)
    if sense == "max":
        m.Maximize(obj)
    else:
        m.Minimize(obj)
    if hint:
        HS, HK = set(load(hint[0])), set(load(hint[1]))
        for p in pts:
            m.AddHint(s[p], p in HS)
            m.AddHint(k[p], p in HK)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = secs
    sol.parameters.num_workers = 4
    sol.parameters.random_seed = 20261224
    st = sol.Solve(m)
    name = sol.StatusName(st)
    tag = f"q{q}_N{N0}_K{K0}_{sense}"
    if st in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        val = int(sol.ObjectiveValue())
        bnd = sol.BestObjectiveBound()
        S = [p for p in pts if sol.Value(s[p])]
        K = [p for p in pts if sol.Value(k[p])]
        sum_k = comb(n, 3) * (len(S) - B)
        mean_u = q * (B - len(K)) / B
        (HERE / "witness").mkdir(exist_ok=True)
        (HERE / "witness" / f"{tag}_S.txt").write_text("".join(" ".join(map(str, p)) + "\n" for p in S))
        (HERE / "witness" / f"{tag}_K.txt").write_text("".join(" ".join(map(str, p)) + "\n" for p in K))
        ratio = val / sum_k / mean_u if sum_k else float("nan")
        print(f"{tag}: {name} |S|={len(S)} |K|={len(K)} Summe uk={val} Schranke={bnd:.0f} Summe k={sum_k} Mittel u={mean_u:.3f} "
              f"gewichtet={val / sum_k:.3f} Verhaeltnis={ratio:.3f} Zeit={sol.WallTime():.1f}s", flush=True)
    else:
        print(f"{tag}: {name} Zeit={sol.WallTime():.1f}s", flush=True)


if __name__ == "__main__":
    main()
