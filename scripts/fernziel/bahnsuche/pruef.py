#!/usr/bin/env python3
"""Eigener Pruefer (unabhaengig von bahnsa.c): zaehlt fuer jede t-Spaltenmenge
die abgedeckten v^t Tupel. Exit 0 = Covering Array, Exit 1 = Luecke/Formatfehler.
Aufruf: python3 pruef.py <datei> <t> <k> <v>"""
import sys, itertools
import numpy as np

def main():
    path, t, k, v = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rows = []
    with open(path) as f:
        for ln, line in enumerate(f, 1):
            parts = line.split()
            if len(parts) != k or any(not p.isdigit() or int(p) >= v for p in parts):
                print(f"FORMATFEHLER Zeile {ln}"); return 1
            rows.append([int(p) for p in parts])
    A = np.array(rows, dtype=np.int64)
    N = A.shape[0]
    luecken = 0
    for S in itertools.combinations(range(k), t):
        code = np.zeros(N, dtype=np.int64)
        for c in S:
            code = code * v + A[:, c]
        gesehen = np.zeros(v ** t, dtype=bool)
        gesehen[code] = True
        fehl = int((~gesehen).sum())
        if fehl:
            luecken += fehl
            print(f"Spalten {S}: {fehl} Tupel fehlen")
    dupl = N - len({tuple(r) for r in rows})
    print(f"N={N} k={k} t={t} v={v} fehlende Tupel={luecken} doppelte Zeilen={dupl}")
    return 0 if luecken == 0 else 1

if __name__ == "__main__":
    sys.exit(main())
