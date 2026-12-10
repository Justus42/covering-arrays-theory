#!/usr/bin/env python3
"""zusammenfassen.py - collect STAGE lines of nopt logs into one CSV per (run, N).
Usage: zusammenfassen.py out.csv run1.log [run2.log ...]
Columns: run,N,status,stages,seconds,iters,best_unc (best_unc 0 if N reached)."""
import sys, os
rows = {}
for p in sys.argv[2:]:
    run = os.path.basename(p).rsplit(".", 1)[0]
    for l in open(p):
        if not l.startswith("STAGE"): continue
        _, n, st, it, sec, bu = l.split()
        key = (run, int(n)); r = rows.setdefault(key, {"ok": False, "stages": 0, "sec": 0.0, "it": 0, "best": 10 ** 9})
        r["stages"] += 1; r["sec"] += float(sec); r["it"] += int(it); r["best"] = min(r["best"], int(bu))
        if st == "OK": r["ok"] = True; r["best"] = 0
with open(sys.argv[1], "w") as f:
    f.write("run,N,status,stages,seconds,iters,best_unc\n")
    for (run, n), r in sorted(rows.items(), key=lambda x: (x[0][0], -x[0][1])):
        f.write("%s,%d,%s,%d,%.1f,%d,%d\n" % (run, n, "OK" if r["ok"] else "FAIL", r["stages"], r["sec"], r["it"], r["best"]))
