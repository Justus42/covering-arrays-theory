#!/usr/bin/env python3
"""
collect_q7_curve.py -- Copies verified Pareto-best q=7 witnesses into <outdir>,
verifies every witness with verify_all_q7.py / check_q7, and prints:
  1. Best (max |R|, max M, max M/c_T) per c_T in [7, 28] (+ context c=5,6 and c>28).
  2. Global curve max_{7<=c<=28, D_RS>=D} M(T)/c_T vs D_RS.
  3. Direct comparison summary vs q=4 and q=5 from HELIUM_M_L1.md.

Usage: python3 collect_q7_curve.py <check_q7_bin> <out_witness_dir> <src_dir1> [src_dir2 ...]
"""
import glob
import os
import shutil
import subprocess
import sys


def main():
    check_bin = sys.argv[1]
    outdir = sys.argv[2]
    src_dirs = sys.argv[3:]
    os.makedirs(outdir, exist_ok=True)

    # Collect all candidate q7_*.txt files across src_dirs
    info = []
    for sd in src_dirs:
        for path in sorted(glob.glob(os.path.join(sd, "q7_*.txt"))):
            out = subprocess.check_output([check_bin, path], text=True).strip()
            # Parse: OK <path> q=7 |T|=... c=... |R|=... |E|=... holes=0 dmin>=2 M=... M/c=... D_RS=... D_swap_ub=... ub_M=...
            kv = {}
            for tok in out.split():
                if '=' in tok:
                    k, v = tok.split('=', 1)
                    kv[k] = v
            c = int(kv['c'])
            R = int(kv['|R|'])
            E = int(kv['|E|'])
            M = int(kv['M'])
            D = int(kv['D_RS'])
            Dsw = int(kv['D_swap_ub'])
            info.append((c, D, M, R, E, Dsw, path))

    # Keep per-c best in [7, 28], plus context c<7 and shadow-ball c>28
    best_by_c = {}
    ctx = []
    for rec in info:
        c, D, M, R, E, Dsw, path = rec
        bn = os.path.basename(path)
        if 7 <= c <= 28:
            cur = best_by_c.get(c)
            key = (M / c, M, D, -("cf_" in bn))
            if cur is None or key > (cur[2] / cur[0], cur[2], cur[1], -("cf_" in os.path.basename(cur[6]))):
                best_by_c[c] = rec
        elif c in (5, 6) and "cf_star_ctx" in bn:
            ctx.append(rec)
        elif c > 28 and ("shball_s5" in bn or "shball_s6" in bn or "shpure_s5" in bn):
            ctx.append(rec)

    # Also keep best shadow-ball witnesses & key closed-form witnesses explicitly
    keep = {}
    for c, rec in best_by_c.items():
        keep[os.path.basename(rec[6])] = rec
    for rec in info:
        bn = os.path.basename(rec[6])
        if bn.startswith("q7_cf_") and rec[0] in (5, 6, 10, 15, 25, 28):
            keep[bn] = rec
        if bn.startswith("q7_shball_s") or bn.startswith("q7_shpure_s4"):
            keep[bn] = rec

    for bn, rec in sorted(keep.items()):
        shutil.copy2(rec[6], os.path.join(outdir, bn))

    print(f"=== Best q=7 witnesses per c_T in [7, 28] (saved {len(keep)} witnesses to {outdir}) ===")
    print("  c | |R| | |E| | D_RS | D_sw |  M |   M/c   | ub_M/c  | witness")
    win = []
    for c in sorted(best_by_c):
        c, D, M, R, E, Dsw, path = best_by_c[c]
        win.append((D, M, c, os.path.basename(path)))
        print(f" {c:2d} | {R:3d} | {E:3d} | {D:4d} | {Dsw:4d} | {M:2d} | {M/c:7.5f} | {(c+D)/(2*c):7.5f} | {os.path.basename(path)}")

    print("\n=== Context witnesses (c < 7 or c > 28) ===")
    seen_ctx = set()
    for c, D, M, R, E, Dsw, path in sorted(ctx):
        bn = os.path.basename(path)
        if bn in seen_ctx:
            continue
        seen_ctx.add(bn)
        print(f" {c:2d} | {R:3d} | {E:3d} | {D:4d} | {Dsw:4d} | {M:2d} | {M/c:7.5f} | {(c+D)/(2*c):7.5f} | {bn}")

    # Global Pareto curve: max_{7<=c<=28, D_RS>=D} M/c
    print("\n=== Global curve max_{7<=c<=28, D_RS>=D} M/c vs D_RS ===")
    by_D = {}
    for D, M, c, bn in win:
        cur = by_D.get(D)
        if cur is None or M / c > cur[0]:
            by_D[D] = (M / c, M, c, bn)
    frontier = []
    best_r = -1.0
    for D in sorted(by_D, reverse=True):
        r, M, c, bn = by_D[D]
        if r > best_r + 1e-12:
            best_r = r
            frontier.append((D, r, M, c, bn))
    for D, r, M, c, bn in reversed(frontier):
        print(f"  D_RS >= {D:2d}: max M/c = {r:.5f} (M={M:2d}, c={c:2d}, D_RS={D:2d}, {bn})")


if __name__ == "__main__":
    main()
