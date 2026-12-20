"""Eigener Pruefer (Standardbibliothek): zaehlt fuer alle t-Spaltenmengen die gedeckten t-Tupel.
Aufruf: python3 pruef.py array.txt t k v [N]  -> Exit 0 genau dann, wenn CA(N;t,k,v)."""
import sys
from itertools import combinations

def main():
    fn, t, k, v = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
    rows = [l.split() for l in open(fn) if l.strip()]
    if len(sys.argv) > 5 and len(rows) != int(sys.argv[5]):
        print(f"FAIL: {len(rows)} Zeilen, erwartet {sys.argv[5]}"); return 1
    A = []
    for r in rows:
        if len(r) != k or any(not x.isdigit() or int(x) >= v for x in r):
            print("FAIL: Format"); return 1
        A.append([int(x) for x in r])
    missing = 0
    for S in combinations(range(k), t):
        seen = {tuple(r[j] for j in S) for r in A}
        missing += v ** t - len(seen)
    print(f"N={len(A)} t={t} k={k} v={v} fehlende Tupel={missing} -> {'PASS' if missing == 0 else 'FAIL'}")
    return 0 if missing == 0 else 1

sys.exit(main())
