#!/usr/bin/env python3
"""Ergaenzungen von Spurcodes zu blockierenden Mengen (Mengenueberdeckung mit CP-SAT).

Nicht Teil von run_all.sh: die Laufzeitgrenze ist eine Wanduhrgrenze, der Loeser
arbeitet mit mehreren Threads, das Ergebnis ist deshalb nicht bytegleich
wiederholbar. Die gefundenen Ergaenzungen liegen in witness/ und werden von
check.py (Teil C) ohne Loeser geprueft. Untere Schranken des Loesers stehen nur
in solve_log.txt und sind nicht unabhaengig geprueft.

Aufruf: python3 solve.py [Wanduhrgrenze je Fall in Sekunden, Vorgabe 400]
Braucht: numpy, ortools.
"""
import sys
import time
from itertools import combinations
from pathlib import Path

import numpy as np
from ortools.sat.python import cp_model

sys.dont_write_bytecode = True
from check import sub_ids, trace_family

HERE = Path(__file__).resolve().parent
CASES = [
    ("q3_Q4", 3, 4, [1, 2, 3], [0, 1, 2, 3, "inf"]),
    ("q3_Q5", 3, 5, [0, 1, 2], [0, 1, 2, 3, 4]),
    ("q3_Q7", 3, 7, [1, 2, 4], [0, 1, 2, 3, 4]),
    ("q4_Q5", 4, 5, [1, 2, 3, 4], [0, 1, 2, 3, 4, "inf"]),
    ("q4_Q7", 4, 7, [0, 1, 2, 3], [0, 1, 2, 3, 4, 5]),
]


def completion(q, W, fid, inK, simple, wall, workers=4):
    """min |R|, sodass K u R jede Flaeche trifft. simple: R in den Loechern von K, R ohne Abstand 1."""
    n = q + 2
    pw = [q**(n - 1 - i) for i in range(n)]
    Kidx = np.flatnonzero(inK)
    cand = ~inK
    if simple:
        near = np.zeros(len(W), dtype=bool)
        for i in range(n):
            base = Kidx - W[Kidx, i] * pw[i]
            for a in range(q):
                near[base + a * pw[i]] = True
        cand &= ~near
    cidx = [int(p) for p in np.flatnonzero(cand)]
    m = cp_model.CpModel()
    x = {p: m.NewBoolVar(f"x{p}") for p in cidx}
    for ids in fid.values():
        occ = np.bincount(ids[inK], minlength=q**(n - 2))
        buckets = {}
        for p in cidx:
            buckets.setdefault(int(ids[p]), []).append(p)
        for F in np.flatnonzero(occ == 0):
            lst = buckets.get(int(F), [])
            if not lst:
                return None
            m.AddBoolOr([x[p] for p in lst])
    if simple:
        for i in range(n):
            lines = {}
            for p in cidx:
                lines.setdefault(p - int(W[p, i]) * pw[i], []).append(p)
            for lst in lines.values():
                if len(lst) > 1:
                    m.AddAtMostOne([x[p] for p in lst])
    m.Minimize(sum(x.values()))
    s = cp_model.CpSolver()
    s.parameters.num_workers = workers
    s.parameters.max_time_in_seconds = wall
    s.parameters.random_seed = 1
    st = s.Solve(m)
    if st not in (cp_model.OPTIMAL, cp_model.FEASIBLE):
        return None
    return s.StatusName(st), int(np.ceil(s.BestObjectiveBound() - 1e-6)), [p for p in cidx if s.Value(x[p])], len(cidx)


def main():
    wall = float(sys.argv[1]) if len(sys.argv) > 1 else 400.0
    wdir = HERE / "witness"
    wdir.mkdir(exist_ok=True)
    log = []
    for stem, q, Qf, alph, cols in CASES:
        n = q + 2
        W, syn = trace_family(q, Qf, alph, cols)
        fid = {dr: sub_ids(W, q, dr) for dr in combinations(range(n), 2)}
        sizes = np.bincount(syn, minlength=Qf * Qf)
        inK = syn == int(np.argmax(sizes))
        fmt = lambda rows: "".join(" ".join(map(str, W[p])) + "\n" for p in rows)
        (wdir / f"{stem}_K.txt").write_text(fmt(np.flatnonzero(inK)))
        for simple in (True, False):
            t = time.time()
            res = completion(q, W, fid, inK, simple, wall if q > 3 else min(wall, 20.0))
            tag = "einfach" if simple else "beliebig"
            if res is None:
                log.append(f"{stem} {tag}: keine Loesung")
                continue
            status, lb, R, ncand = res
            (wdir / f"{stem}_R_{tag}.txt").write_text(fmt(R))
            log.append(f"{stem} {tag}: |K|={int(inK.sum())} Kandidaten={ncand} Status={status} "
                       f"|R|>={lb} |R|<={len(R)} N<={int(inK.sum()) + len(R)} Zeit={time.time() - t:.0f}s")
            print(log[-1], flush=True)
    (HERE / "solve_log.txt").write_text("\n".join(log) + "\n")


if __name__ == "__main__":
    main()
