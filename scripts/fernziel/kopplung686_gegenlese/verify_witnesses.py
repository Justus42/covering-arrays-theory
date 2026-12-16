#!/usr/bin/env python3
"""Independent direct cube recount of witnesses in [6]^3 (216 points, 18 planes, 108 lines).
Uses no projection formulas or weight decomposition.
"""

from collections import Counter
from itertools import product
import re
import sys


def recount_masks(masks, expected_k, expected_L=None):
    pts = {
        (x, y, z)
        for x, mask in enumerate(masks)
        for y, z in product(range(6), repeat=2)
        if (mask >> (6 * y + z)) & 1
    }
    assert len(pts) == 6 + expected_k, f"Expected {6+expected_k} points, got {len(pts)}"

    Z = 0
    r = 0
    for axis in range(3):
        a1, a2 = [c for c in range(3) if c != axis]
        for v in range(6):
            plane = [p for p in pts if p[axis] == v]
            assert len(plane) >= 1, f"Hole at axis={axis}, v={v}"
            na = len({p[a1] for p in plane})
            nb = len({p[a2] for p in plane})
            Z += 7 * len(plane) - 6 - na * nb
        for u, v in product(range(6), repeat=2):
            cnt = sum(1 for p in pts if p[a1] == u and p[a2] == v)
            if cnt > 1:
                r += cnt - 1

    V = Counter()
    for w in product(range(6), repeat=3):
        if w in pts:
            continue
        t = 0
        for axis in range(3):
            a1, a2 = [c for c in range(3) if c != axis]
            if any(p[a1] == w[a1] and p[a2] == w[a2] for p in pts):
                t += 1
        V[t] += 1

    T = V[3]
    L = 28 * Z + 63 * T - 48 * r
    if expected_L is not None:
        assert L == expected_L, f"L mismatch: {L} != {expected_L}"
    assert L - 168 * expected_k == 126 * expected_k - 1260 + 36 * r + 14 * V[1] + 21 * T
    assert V[0] + V[1] + V[2] + V[3] == 210 - expected_k
    return Z, r, T, V[1], V[2], V[0], L


def main():
    path = sys.argv[1] if len(sys.argv) > 1 else "scripts/fernziel/kopplung686_gegenlese/out_minima.txt"
    print(f"Recounting own witnesses from {path}:")
    for line in open(path, encoding="utf-8"):
        line = line.strip()
        if not line:
            continue
        k = int(re.search(r"k=(\d+)", line).group(1))
        m_min = int(re.search(r"min=(\d+)", line).group(1))
        hex_masks = line.split("witness ")[1].split()
        assert len(hex_masks) == 6
        masks = [int(h, 16) for h in hex_masks]
        Z, r, T, V1, V2, V0, L = recount_masks(masks, k, m_min)
        print(f"  k={k}: Z={Z} r={r} T={T} V1={V1} V2={V2} V0={V0} L={L} (OK)")

    # Recount Opus's witnesses from docs/fernziel/R3_TQ_KOPPLUNG_686_OPUS.md §4.3
    # Encoding in Opus §4.3: 12 hex digits = 6 bytes, byte y, bit z -> wait: let's check byte order!
    opus_witnesses = [
        (1, 336, 12, 0, 0, 93, "020100000000 000000000001 000000000004 000000000800 000000100000 000020000000"),
        (2, 504, 18, 0, 0, 84, "040201000000 000000000001 000000000008 000000000010 000000000100 000000200000"),
        (3, 567, 18, 0, 1, 66, "080402010000 000000000001 000000000100 000001000000 000010000000 000020000000"),
        (4, 672, 24, 0, 0, 54, "100804020100 000000000001 000000000002 000000000004 000000000008 000000000020"),
        (5, 875, 20, 0, 5, 40, "201008040201 000000000002 000000000004 000000000008 000000000010 000000000020"),
        (6, 1200, 39, 3, 4, 36, "300804020101 000000010000 000001000000 000100000000 010000000000 010000000000"),
        (7, 1469, 56, 6, 3, 28, "380402010101 000001000000 000100000000 010000000000 010000000000 010000000000"),
        (8, 1682, 71, 9, 2, 16, "3c0201010101 000100000000 010000000000 010000000000 010000000000 010000000000"),
        (9, 1839, 84, 12, 1, 0, "3e0101010101 010000000000 010000000000 010000000000 010000000000 010000000000"),
    ]
    print("Recounting Opus §4.3 witnesses (byte y, bit z):")
    for k, exp_L, exp_Z, exp_r, exp_T, exp_V1, s in opus_witnesses:
        masks = []
        for h in s.split():
            val = int(h, 16)
            m = 0
            for y in range(6):
                row = (val >> (8 * y)) & 0x3F
                m |= row << (6 * y)
            masks.append(m)
        Z, r, T, V1, V2, V0, L = recount_masks(masks, k, exp_L)
        assert (Z, r, T, V1) == (exp_Z, exp_r, exp_T, exp_V1), f"Mismatch at k={k}"
        print(f"  Opus k={k}: Z={Z} r={r} T={T} V1={V1} V2={V2} V0={V0} L={L} (OK)")

    # Corrected S_2(6): {(0,i+1,i) : i < 5} U {(x,0,z_x) : x = 1..5} with z_x in {0,1,2,3,5}
    s2 = {(0, i + 1, i) for i in range(5)} | {(1, 0, 0), (2, 0, 1), (3, 0, 2), (4, 0, 3), (5, 0, 5)}
    s2_masks = [0] * 6
    for x, y, z in s2:
        s2_masks[x] |= 1 << (6 * y + z)
    Z, r, T, V1, V2, V0, L = recount_masks(s2_masks, 4, 672)
    print(f"S2(6) corrected explicit: Z={Z} r={r} T={T} V1={V1} V2={V2} V0={V0} L={L} (OK)")


if __name__ == "__main__":
    main()
