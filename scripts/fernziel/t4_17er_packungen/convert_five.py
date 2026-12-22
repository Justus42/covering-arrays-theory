"""Wandelt Astras q11.txt (Tripelfarben in Maskenreihenfolge, five.cpp) in
220 Objektfarben (Reihenfolge common.hpp: 55 Paare lexikographisch, dann 165
Tripel lexikographisch). Paarfarbe = fehlende Farbe (Paargleichung)."""
import sys
from itertools import combinations
n = 11
masks = [m for m in range(1 << n) if bin(m).count("1") == 3]
pairs = list(combinations(range(n), 2))
triples = list(combinations(range(n), 3))
for line in sys.stdin:
    s = line.strip()
    c = {}
    for m, ch in zip(masks, s):
        c[tuple(i for i in range(n) if m >> i & 1)] = int(ch)
    out = []
    for a, b in pairs:
        seen = {c[tuple(sorted((a, b, z)))] for z in range(n) if z not in (a, b)}
        assert len(seen) == 9
        out.append(45 - sum(seen))
    out += [c[t] for t in triples]
    print(" ".join(map(str, out)))
