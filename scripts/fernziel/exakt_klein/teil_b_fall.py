#!/usr/bin/env python3
"""EXAKT-KLEIN Teil B: einen Fall (N, k, v, V0, V1) der Kodierung ca2_sat.py loesen.

CaDiCaL --seed=1 -t T mit DRAT, bei UNSAT drat-trim; bei SAT Array (kanonisches Format) schreiben.
Eine CSV-Zeile: N,k,v,V0,V1,cnf_sha256,vars,clauses,status,cadical_rc,drat_trim_rc,
drat_trim_line,drat_sha256,drat_bytes,solve_sec,drat_sec,timeout_sec
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import os
import subprocess
import sys
import time

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ca2_sat import build  # noqa: E402

FIELDS = ["N", "k", "v", "V0", "V1", "encoding", "cnf_sha256", "vars", "clauses", "status", "cadical_rc",
          "drat_trim_rc", "drat_trim_line", "drat_sha256", "drat_bytes", "solve_sec", "drat_sec",
          "timeout_sec"]


def sha256(p: str) -> tuple[str, int]:
    h = hashlib.sha256()
    n = 0
    with open(p, "rb") as fh:
        for ch in iter(lambda: fh.read(1 << 22), b""):
            h.update(ch)
            n += len(ch)
    return h.hexdigest(), n


def main() -> None:
    ap = argparse.ArgumentParser()
    ap.add_argument("N", type=int)
    ap.add_argument("k", type=int)
    ap.add_argument("v", type=int)
    ap.add_argument("V0")
    ap.add_argument("V1")
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--timeout", type=int, default=600)
    ap.add_argument("--cadical", required=True)
    ap.add_argument("--drat-trim", required=True)
    ap.add_argument("--csv", default=None)
    ap.add_argument("--implied", action="store_true", help="v2-Kodierung (implizierte Blockklauseln)")
    a = ap.parse_args()
    V0 = tuple(int(t) for t in a.V0.split("-"))
    V1 = tuple(int(t) for t in a.V1.split("-"))
    f, x = build(a.N, a.k, a.v, V0, V1, implied=a.implied)
    os.makedirs(a.workdir, exist_ok=True)
    tag = f"N{a.N}_k{a.k}_v{a.v}_{a.V0}_{a.V1}" + ("_v2" if a.implied else "")
    cnf = os.path.join(a.workdir, tag + ".cnf")
    drat = os.path.join(a.workdir, tag + ".drat")
    f.write(cnf)
    row = dict(N=a.N, k=a.k, v=a.v, V0=a.V0, V1=a.V1, encoding="v2" if a.implied else "v1", cnf_sha256=sha256(cnf)[0], vars=f.n,
               clauses=len(f.cl), status="UNKNOWN", cadical_rc="", drat_trim_rc=-1,
               drat_trim_line="", drat_sha256="", drat_bytes=0, solve_sec="", drat_sec="0.000",
               timeout_sec=a.timeout)
    t0 = time.time()
    p = subprocess.run([a.cadical, "--seed=1", "-t", str(a.timeout), cnf, drat],
                       capture_output=True, text=True)
    row["solve_sec"] = f"{time.time() - t0:.3f}"
    row["cadical_rc"] = p.returncode
    if p.returncode == 20:
        row["drat_sha256"], row["drat_bytes"] = sha256(drat)
        t1 = time.time()
        d = subprocess.run([a.drat_trim, cnf, drat], capture_output=True, text=True)
        row["drat_sec"] = f"{time.time() - t1:.3f}"
        row["drat_trim_rc"] = d.returncode
        s = [ln for ln in d.stdout.splitlines() if ln.startswith("s ")]
        row["drat_trim_line"] = s[-1] if s else "no s-line"
        row["status"] = "UNSAT_DRAT_VERIFIED" if (d.returncode == 0 and "s VERIFIED" in d.stdout) else "DRAT_FAIL"
    elif p.returncode == 10:
        tv = {int(t) for ln in p.stdout.splitlines() if ln.startswith("v ")
              for t in ln[2:].split() if int(t) > 0}
        A = []
        for r in range(a.N):
            A.append([next(s for s in range(a.v) if x[r][c][s] in tv) for c in range(a.k)])
        out = os.path.join(a.workdir, f"CA_{a.N}_2_{a.k}_{a.v}__{a.V0}_{a.V1}_{row['encoding']}.txt")
        with open(out, "w", encoding="utf-8") as fh:
            for rr in A:
                fh.write(" ".join(map(str, rr)) + "\n")
        row["status"] = "SAT"
        row["drat_trim_line"] = "SAT " + os.path.basename(out)
    else:
        row["drat_trim_line"] = f"cadical_rc={p.returncode}"
    if os.path.exists(drat):
        os.remove(drat)
    if a.csv:
        new = not os.path.exists(a.csv)
        with open(a.csv, "a", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
            if new:
                w.writeheader()
            w.writerow(row)
    print(",".join(str(row[k]) for k in FIELDS), flush=True)


if __name__ == "__main__":
    main()
