#!/usr/bin/env python3
"""Summarize per-C3 branch node counts for PG(2,25) vs Hall(25).

Demonstrates why PG(2,25) has wipe_r0_1 = 100% at depths 9..13:
22 of 274 C3 branches lie in the F_25 subfield copy and carry all depth 9..24 nodes,
while the remaining 252 branches behave like Hall(25) (all terminating at depth 7).
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
C25 = os.path.join(HERE, "..", "staerke5_additiv", "c25.txt")


def run_class(add49_bin, mkpair, cid):
    p1 = subprocess.run([sys.executable, mkpair, "5", C25, str(cid), "25", "0"], capture_output=True, text=True, check=True)
    p2 = subprocess.run([add49_bin, "--progress", "--no-inst"], input=p1.stdout, capture_output=True, text=True, check=True)
    prev = 0
    rows = []
    for ln in p2.stderr.strip().splitlines():
        toks = dict(t.split("=") for t in ln.split() if "=" in t)
        n = int(toks["nodes"])
        d = n - prev
        prev = n
        maxd = int(toks["maxd"])
        rows.append((d, maxd, int(toks["sols"])))
    deltas = sorted(r[0] for r in rows)
    big = [r for r in rows if r[0] > 10000]
    small = [r for r in rows if r[0] <= 10000]
    print(f"q=25 class {cid}: total_branches={len(rows)} branches_gt_10k={len(big)} branches_le_10k={len(small)}")
    print(f"  gt_10k: min={min((r[0] for r in big), default=0)} max={max((r[0] for r in big), default=0)} sum={sum(r[0] for r in big)}")
    print(f"  le_10k: min={min((r[0] for r in small), default=0)} max={max((r[0] for r in small), default=0)} median={deltas[len(deltas)//2]} sum={sum(r[0] for r in small)}")


def main():
    add49_bin = sys.argv[1]
    mkpair = os.path.join(HERE, "mkpair49.py")
    run_class(add49_bin, mkpair, 83)
    run_class(add49_bin, mkpair, 7)


if __name__ == "__main__":
    main()
