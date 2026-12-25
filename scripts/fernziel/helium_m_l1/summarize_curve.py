#!/usr/bin/env python3
"""
Summarize all verified witnesses into:
  1. Per-c Pareto tables (D, max_M, M/c, (c+D)/(2c)).
  2. Global curve max_{q <= c <= 4q, L1_D >= D} M(T)/c_T vs D for q=4 and q=5.
  3. Exact comparison between q=4 and q=5.
"""
import glob
import os
import subprocess
import sys
from collections import defaultdict

def main():
    wdir = sys.argv[1]
    check_bin = sys.argv[2]
    data = {4: defaultdict(dict), 5: defaultdict(dict)}
    # data[q][c][D] = (M, filename)
    files = sorted(glob.glob(os.path.join(wdir, "*.txt")))
    for path in files:
        bn = os.path.basename(path)
        if bn.startswith("q4_") or bn.startswith("S_q4_"):
            q = 4
        elif bn.startswith("q5_"):
            q = 5
        else:
            continue
        out = subprocess.check_output([check_bin, str(q), path], text=True).strip()
        n = int(out.split("|T|=")[1].split()[0])
        c = int(out.split(" c=")[1].split()[0])
        M = int(out.split(" M=")[1].split()[0])
        D = int(out.split(" L1_D=")[1].split()[0])
        if D not in data[q][c] or M > data[q][c][D][0]:
            data[q][c][D] = (M, bn)

    for q, cmin, cmax in [(4, 4, 16), (5, 5, 20)]:
        print(f"================ q={q} (window {cmin} <= c <= {cmax}) ================")
        all_pts = []
        for c in sorted(data[q].keys()):
            pts = sorted(data[q][c].items())
            best_M = max(v[0] for _, v in pts)
            best_D = max(d for d, _ in pts)
            best_pair = max(pts, key=lambda kv: (kv[1][0], kv[0]))
            tag = " [in window]" if cmin <= c <= cmax else " [context]"
            print(f"  c={c:2d} (|T|={q**(q-2)+c:3d}){tag:12s}: max_D={best_D:3d}, max_M={best_M:2d} (at D={best_pair[0]:3d}), max M/c={best_M/c:.5f}, ceiling={((q**(q-2)+c)//2)/c:.5f}")
            if cmin <= c <= cmax:
                for d, (m, bn) in pts:
                    all_pts.append((d, m / c, m, c, bn))
        print(f"\nGlobal curve max M(T)/c_T under L1_D >= D ({cmin} <= c <= {cmax}):")
        all_pts.sort(key=lambda x: x[0])
        ds = sorted({x[0] for x in all_pts})
        prev_val = None
        for Dreq in ds:
            best = max((x for x in all_pts if x[0] >= Dreq), key=lambda x: (x[1], x[0]))
            if prev_val is None or abs(best[1] - prev_val) > 1e-12 or Dreq == ds[-1]:
                print(f"  D >= {Dreq:3d}: max M/c = {best[1]:.5f} (M={best[2]:2d}, c={best[3]:2d}, D={best[0]:3d}, file={best[4]})")
                prev_val = best[1]
        print()

if __name__ == "__main__":
    main()
