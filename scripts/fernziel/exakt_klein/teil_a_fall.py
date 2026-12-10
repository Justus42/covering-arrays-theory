#!/usr/bin/env python3
"""EXAKT-KLEIN Teil A: einen offenen Teilfall von M3-Q3-M42 (m_3(3), M = 42) neu loesen.

Kodierung unveraendert aus scripts/p9exakt/prove_cubes_q3_m42.py (Basis-CNF, Split) und
scripts/p9exakt/prove_partb_rest.py (Stab_0(324) auf Spalte u = 5). Nur Zeitgrenze anders.
Ablauf: CNF schreiben (SHA-256), CaDiCaL --seed=1 -t T mit DRAT-Datei, bei UNSAT drat-trim,
SHA-256 des Beweises, eine CSV-Zeile auf stdout bzw. an --csv anhaengen. Beweis wird nach der
Pruefung geloescht (nur SHA-256 und Groesse bleiben), ausser --keep.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import os
import subprocess
import sys
import time
from pathlib import Path

HERE = os.path.dirname(os.path.abspath(__file__))
P9 = os.path.join(HERE, "..", "..", "p9exakt")
sys.path.insert(0, os.path.join(HERE, "..", ".."))
sys.path.insert(0, P9)
from phase9_m3_lift import FieldOps, check_m3  # noqa: E402
from m3_exakt import build_covering_specs  # noqa: E402
from prove_cubes_q3_m42 import (  # noqa: E402
    build_base_cube_cnf, build_split_extra, cube_triples, format_triple, load_cubes,
)
from prove_partb_rest import build_split_with_stab324  # noqa: E402

FIELDS = ["cube_idx", "step_idx", "total_steps", "case_label", "encoding", "cnf_sha256",
          "cnf_vars", "cnf_clauses", "status", "cadical_rc", "drat_trim_rc", "drat_trim_line",
          "drat_sha256", "drat_bytes", "solve_sec", "drat_sec", "timeout_sec"]


def sha256(path: str) -> tuple[str, int]:
    h = hashlib.sha256()
    n = 0
    with open(path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 22), b""):
            h.update(chunk)
            n += len(chunk)
    return h.hexdigest(), n


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument("cube", type=int)
    ap.add_argument("sub", type=int)
    ap.add_argument("--encoding", choices=["stab324", "base"], default="stab324")
    ap.add_argument("--cubes-file", required=True)
    ap.add_argument("--workdir", required=True)
    ap.add_argument("--timeout", type=int, default=900)
    ap.add_argument("--cadical", required=True)
    ap.add_argument("--drat-trim", required=True)
    ap.add_argument("--csv", default=None)
    ap.add_argument("--keep", action="store_true")
    ap.add_argument("--sat-out", default=None)
    a = ap.parse_args()

    cubes = load_cubes(a.cubes_file)
    c = cubes[a.cube]
    triples = cube_triples(c)
    pt = triples[a.sub]
    specs = build_covering_specs(FieldOps(3), mode="full-bg3")
    base_nvars, base_lines, x, y1 = build_base_cube_cnf(c, specs)
    if a.encoding == "stab324":
        nv, extra = build_split_with_stab324(base_nvars, a.cube, c, x, y1, pt)
        label = format_triple(pt) + "+Stab324"
    else:
        nv, extra = build_split_extra(base_nvars, c, x, y1, pt)
        label = format_triple(pt)
    os.makedirs(a.workdir, exist_ok=True)
    tag = f"c{a.cube}_s{a.sub}_{a.encoding}"
    cnf_p = os.path.join(a.workdir, tag + ".cnf")
    drat_p = os.path.join(a.workdir, tag + ".drat")
    ncl = len(base_lines) + len(extra)
    with open(cnf_p, "w", encoding="utf-8") as fh:
        fh.write(f"p cnf {nv} {ncl}\n")
        fh.writelines(base_lines)
        for cl in extra:
            fh.write(" ".join(str(v) for v in cl) + " 0\n")
    cnf_sha, _ = sha256(cnf_p)

    row = dict(cube_idx=a.cube, step_idx=a.sub, total_steps=len(triples), case_label=label,
               encoding=a.encoding, cnf_sha256=cnf_sha, cnf_vars=nv, cnf_clauses=ncl,
               status="UNKNOWN", cadical_rc="", drat_trim_rc=-1, drat_trim_line="",
               drat_sha256="", drat_bytes=0, solve_sec="", drat_sec="0.000", timeout_sec=a.timeout)
    t0 = time.time()
    proc = subprocess.run([a.cadical, "--seed=1", "-t", str(a.timeout), cnf_p, drat_p],
                          capture_output=True, text=True)
    row["solve_sec"] = f"{time.time() - t0:.3f}"
    row["cadical_rc"] = proc.returncode
    if proc.returncode == 20:
        row["drat_sha256"], row["drat_bytes"] = sha256(drat_p)
        t1 = time.time()
        d = subprocess.run([a.drat_trim, cnf_p, drat_p], capture_output=True, text=True)
        row["drat_sec"] = f"{time.time() - t1:.3f}"
        row["drat_trim_rc"] = d.returncode
        lines = [ln for ln in d.stdout.splitlines() if ln.startswith("s ")]
        row["drat_trim_line"] = lines[-1] if lines else "no s-line"
        ok = d.returncode == 0 and "s VERIFIED" in d.stdout
        row["status"] = "UNSAT_DRAT_VERIFIED" if ok else "DRAT_FAIL"
    elif proc.returncode == 10:
        tv = {int(t) for ln in proc.stdout.splitlines() if ln.startswith("v ")
              for t in ln[2:].split() if int(t) > 0}
        sol = sorted(tup for tup, var in x.items() if var in tv)
        chk = check_m3(sol, FieldOps(3), mode="full-bg3")["total"]
        row["status"] = "SAT"
        row["drat_trim_line"] = f"SAT len={len(sol)} check_m3={chk}"
        out = a.sat_out or os.path.join(a.workdir, tag + "_SAT.txt")
        Path(out).write_text("\n".join(" ".join(str(z) for z in r) for r in sol) + "\n")
    else:
        row["drat_trim_line"] = f"cadical_rc={proc.returncode}"
    if not a.keep:
        for p in (drat_p,):
            if os.path.exists(p):
                os.remove(p)
    if a.csv:
        new = not os.path.exists(a.csv)
        with open(a.csv, "a", encoding="utf-8", newline="") as fh:
            w = csv.DictWriter(fh, fieldnames=FIELDS, lineterminator="\n")
            if new:
                w.writeheader()
            w.writerow(row)
    print(",".join(str(row[f]) for f in FIELDS), flush=True)


if __name__ == "__main__":
    main()
