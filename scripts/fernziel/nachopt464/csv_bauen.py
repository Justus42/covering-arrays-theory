#!/usr/bin/env python3
"""csv_bauen.py - build docs/fernziel/messung/nachopt_464.csv from the run logs in a directory.
Usage: csv_bauen.py logdir out.csv"""
import sys, os, glob, re
d, out = sys.argv[1], sys.argv[2]
rows = []
start = {"b1c0": "328 Spalte 0", "b1c1": "328 Spalte 1", "b1c2": "328 Spalte 2", "b1c3": "328 Spalte 3",
         "b2n10": "328 Spalte 2", "b3w327": "328 Spalte 0", "b4w327": "328 Spalte 3",
         "b2k340": "340 CKRS", "b3w340": "340 CKRS", "b4w340": "340 CKRS", "pk200": "200 (4,14,3) PR #214"}
for p in sorted(glob.glob(os.path.join(d, "*.log"))):
    run = os.path.basename(p)[:-4]
    if run.startswith("cp_"):
        st = {"INFEASIBLE": 0, "UNKNOWN": 0, "FEASIBLE": 0, "OPTIMAL": 0}; sec = 0.0; n = None; w = None
        for l in open(p):
            m = re.match(r"window \d+ free=(\d+) need=\d+ unc=\d+ status=(\w+) ([\d.]+)s", l)
            if m: w = m.group(1); st[m.group(2)] += 1; sec += float(m.group(3))
            m = re.match(r"(TIMEOUT|OK) N=(\d+)(?: best_unc=(\d+))?", l)
            if m: n = m.group(2); res = m.group(1); bu = m.group(3) or "0"
        if n is None: continue
        src = "340 CKRS" if "k340" in run else ("328 Spalte 1" if "c1" in run else "328 Spalte 0")
        rows.append([run, src, "CP-SAT-Fenster", "w=%s; INFEASIBLE %d, UNKNOWN %d, FEASIBLE %d" % (w, st["INFEASIBLE"], st["UNKNOWN"], st["FEASIBLE"] + st["OPTIMAL"]), n, "FAIL" if res == "TIMEOUT" else "OK", str(sum(st.values())), "%.1f" % sec, "", bu])
        continue
    err = p[:-4] + ".err"
    par = open(err).readline().strip() if os.path.exists(err) else ""
    m = re.search(r"seed=(\d+) tenure=(\d+)(?: noise=(\S+))?(?: weight=(\d))? stage_iters=(\d+)", par)
    verf = "Tabu"
    if m and m.group(3) and float(m.group(3)) > 0: verf = "Tabu+Rauschen"
    if m and m.group(4) == "1": verf = "Tabu+Gewichte"
    para = "seed=%s tenure=%s noise=%s stage_iters=%s" % (m.group(1), m.group(2), m.group(3) or "0", m.group(5)) if m else ""
    agg = {}
    for l in open(p):
        if not l.startswith("STAGE"): continue
        _, n, s, it, sec, bu = l.split()
        a = agg.setdefault(n, [False, 0, 0.0, 0, 10 ** 9]); a[1] += 1; a[2] += float(sec); a[3] += int(it); a[4] = min(a[4], int(bu))
        if s == "OK": a[0] = True; a[4] = 0
    for n, a in sorted(agg.items(), key=lambda x: -int(x[0])):
        rows.append([run, start.get(run, ""), verf, para, n, "OK" if a[0] else "FAIL", str(a[1]), "%.1f" % a[2], str(a[3]), str(a[4])])
with open(out, "w") as f:
    f.write("lauf,ausgang,verfahren,parameter,N,status,stufen,sekunden,iterationen,bestes_unc\n")
    for r in rows: f.write(",".join('"%s"' % x if "," in x else x for x in r) + "\n")
print(len(rows), "rows")
