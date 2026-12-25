#!/usr/bin/env python3
"""
Deterministic closed-form constructions for q = 5:
  1. S-derangement sder_k (k = 2, 3, 4, 5):
       c = 5k, |R| = 5k, |A| = 10k, M = 10k = 2c, D = 15k = 3c, M/c = 2.000.
  2. Zero-cost cascade cascade_c20 (sder_4 + line shift x3=3, x4=1->2):
       c = 20, |R| = 25, |A| = 45, M = 45, D = 70, M/c = 2.250.
  3. Reference witnesses from GEGENLESE_REF_DOT.md (bridge_2, bridge_3, bridge_4,
     chain_1, glue_2, glue_1) for comparison in the report.

Usage: python3 build_constructions.py <outdir>
"""
import os
import sys

def base_oa5():
    s = set()
    for a in range(5):
        for b in range(5):
            for c in range(5):
                u = (a + b + c) % 5
                v = (b + 2 * c) % 5
                x3 = (v - 4 * u) % 5
                x4 = (-u - x3) % 5
                s.add((a, b, c, x3, x4))
    return s

def write_layer(path, words):
    with open(path, "w") as f:
        for w in sorted(words):
            f.write(" ".join(map(str, w)) + "\n")

def make_s_derang(C0, k_sym):
    R = {w for w in C0 if w[4] == 0 and w[3] < k_sym}
    Ain = {(w[0], w[1], w[2], (w[3] + 1) % k_sym, 0) for w in R}
    Aout = {(w[0], w[1], w[2], w[3], 1) for w in R}
    return (C0 - R) | Ain | Aout

def make_cascade_c20(C0):
    T = make_s_derang(C0, 4)
    R1 = {w for w in C0 if w[3] == 3 and w[4] == 1}
    A2 = {(w[0], w[1], w[2], 3, 2) for w in R1}
    return (T - R1) | A2

def main():
    outdir = sys.argv[1] if len(sys.argv) > 1 else "."
    os.makedirs(outdir, exist_ok=True)
    C0 = base_oa5()
    for k in [2, 3, 4]:
        T = make_s_derang(C0, k)
        write_layer(os.path.join(outdir, f"q5_sder_c{5*k:02d}_D{15*k:03d}_M{10*k:02d}.txt"), T)
    Tc = make_cascade_c20(C0)
    write_layer(os.path.join(outdir, "q5_cascade_c20_D070_M45.txt"), Tc)
    # Also save sder_5 (c=25, context)
    T5 = make_s_derang(C0, 5)
    write_layer(os.path.join(outdir, "q5_sder_ctx_c25_D075_M50.txt"), T5)
    print("Wrote closed-form q=5 witnesses to", outdir)

if __name__ == "__main__":
    main()
