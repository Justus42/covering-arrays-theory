#!/usr/bin/env python3
"""Sum the per-module Lean times of a `lake build` log of mds-q9 by chain step (K4, K5, K6).

Usage: part_times.py local/localbuild.log. Lake prints `Built <module> (<time>)` per module; with
4 parallel jobs these are wall times per module under contention (the basis of the ratios in
the report, like the "local" times of Nachtrag 195/196).
"""
import collections, re, sys

K4 = {"Cert.K4", "Radius.K42"}
K5 = {"Cert.K5", "Radius.K53"}
K6 = {"Cert.K6", "Cert.K62", "Radius.K64a", "Radius.K64b"}
agg = collections.defaultdict(float)
for line in open(sys.argv[1], encoding="utf-8"):
    m = re.search(r"Built (MdsQ9\.[A-Za-z0-9_.]+) \(([0-9.]+)(m?s)\)", line)
    if not m:
        continue
    mod, v, u = m.group(1), float(m.group(2)), m.group(3)
    v *= 0.001 if u == "ms" else 1
    key = ".".join(mod.split(".")[1:3])
    if key in K4 or mod in ("MdsQ9.Chain.Reps7Ok", "MdsQ9.Chain.T4"):
        g = "K4"
    elif key in K5 or mod in ("MdsQ9.Chain.Reps6Ok", "MdsQ9.Chain.T5"):
        g = "K5"
    elif key in K6 or mod in ("MdsQ9.Chain.Reps5Ok", "MdsQ9.Chain.Reps46Ok", "MdsQ9.Chain.T6"):
        g = "K6"
    elif key == "Radius.K75":
        g = "K7.5 (not in the entry)"
    else:
        g = "rest (reduction, checkers)"
    agg[g] += v
for g in sorted(agg):
    print(f"{g:28} {agg[g]:8.0f} s")
print(f"{'total':28} {sum(agg.values()):8.0f} s")
