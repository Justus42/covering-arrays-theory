#!/usr/bin/env python3
"""summary.py DIR N : one line per rim case 0..N-1 from the status files in
DIR (collect.sh output): which run decided it (CaDiCaL + cake_lsr, or the
kissat fallback: drat-trim + cake_lsr), conflicts, CPU seconds; then totals
and 'ALL N RIM CASES VERIFIED UNSAT' if every case has such a run."""
import os
import re
import sys

d, N = sys.argv[1], int(sys.argv[2])


def read(path):
    if not os.path.exists(path):
        return None
    s = open(path).read()
    g = {k: re.search(k + r"=(\S+)", s) for k in
         ("result", "conflicts", "cpu", "drat_trim")}
    g = {k: (v.group(1) if v else None) for k, v in g.items()}
    g["verified"] = "check=VERIFIED UNSAT" in s and g["result"] == "UNSATISFIABLE"
    if g["drat_trim"] is not None:
        g["verified"] = g["verified"] and g["drat_trim"] == "VERIFIED"
    return g


ok = 0
cpu = {"cadical": 0.0, "kissat": 0.0, "cadical_open": 0.0}
print("# case | decided by | conflicts | cpu_s | earlier open runs")
for i in range(N):
    n = "skel9_rim%03d" % i
    c = read(os.path.join(d, n + ".status"))
    k = read(os.path.join(d, n + "_kissat.status"))
    by, extra = None, ""
    if c and c["verified"]:
        by, r = "cadical+cake_lsr", c
        cpu["cadical"] += float(c["cpu"])
    elif k and k["verified"]:
        by, r = "kissat+drat-trim+cake_lsr", k
        cpu["kissat"] += float(k["cpu"])
        cpu["cadical_open"] += float(c["cpu"]) if c and c["cpu"] not in (None, "?") else 0
        extra = ("CaDiCaL open after %s conflicts" % c["conflicts"] if c
                 else "kissat first (no CaDiCaL run)")
    if by:
        ok += 1
        print("%s | %s | %s | %s | %s" % (n, by, r["conflicts"], r["cpu"], extra))
    else:
        print("%s | OPEN | | |" % n)
print("# solver CPU hours: cadical (decided) %.2f, kissat (decided) %.2f, "
      "cadical runs out of time %.2f" % (cpu["cadical"] / 3600,
                                         cpu["kissat"] / 3600,
                                         cpu["cadical_open"] / 3600))
print("ALL %d RIM CASES VERIFIED UNSAT" % N if ok == N else
      "%d of %d rim cases verified UNSAT" % (ok, N))
sys.exit(0 if ok == N else 1)
