#!/usr/bin/env python3
"""Merge chunk union files produced by stage23_sym_gemini into one stage23_unions.txt."""
import glob
import os
import sys

def main():
    if len(sys.argv) < 3:
        print("Usage: merge_unions.py <chunk_dir> <out_file>")
        sys.exit(1)
    chunk_dir, out_file = sys.argv[1], sys.argv[2]
    files = sorted(glob.glob(os.path.join(chunk_dir, "*.txt")))
    assert files, f"No chunk files in {chunk_dir}"
    blocks = []
    tot_lx = 0
    by_sp = {}
    for path in files:
        with open(path, "r") as f:
            head = f.readline().split()
            n_u, lx = int(head[0]), int(head[1])
            tot_lx += lx
            for _ in range(n_u):
                hdr = f.readline().rstrip("\n")
                parts = hdr.split()
                assert parts[0] == "UNION"
                sp_idx, lbl, w, rows = int(parts[1]), parts[2], int(parts[3]), int(parts[4])
                assert rows == 648
                lines = [f.readline() for _ in range(rows)]
                blocks.append((sp_idx, hdr + "\n", lines))
                by_sp[sp_idx] = by_sp.get(sp_idx, 0) + w
    blocks.sort(key=lambda x: x[0])
    with open(out_file, "w") as out:
        out.write(f"{len(blocks)} {tot_lx}\n")
        for _, hdr, lines in blocks:
            out.write(hdr)
            out.writelines(lines)
    print(f"Merged {len(files)} files -> {out_file}: {len(blocks)} raw unions, weighted sum L_X = {tot_lx}")
    for sp_idx in sorted(by_sp):
        print(f"  sp={sp_idx:2d}: L_X = {by_sp[sp_idx]}")

if __name__ == "__main__":
    main()
