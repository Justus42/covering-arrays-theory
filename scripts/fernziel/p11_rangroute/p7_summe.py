#!/usr/bin/env python3
"""Addiert die sechs Teile von p7_netze (L[1][1] = 0, 2, 3, 4, 5, 6) zu einem Histogramm."""
import sys
from collections import Counter

tot = Counter()
hist = Counter()
for name in sys.argv[1:]:
    for line in open(name):
        line = line.strip()
        if line.startswith(("4-Netz |", "5-Netz |")):
            kind, c, v, n = [t.strip() for t in line.split("|")]
            hist[(kind, int(c), int(v))] += int(n)
        elif ":" in line:
            key, val = line.rsplit(":", 1)
            tot[key] += int(val)
assert tot["reduzierte Quadrate"] == 16942080, tot       # bekannte Zahl reduzierter lateinischer Quadrate der Ordnung 7
for key in ("reduzierte Quadrate", "davon mit mindestens 7 Transversalen",
            "4-Netze (L reduziert, mit Vielfachheit)", "5-Netze (mit Vielfachheit)"):
    print(f"{key}: {tot[key]}")
print("Art | zyklische Tripel | v | Anzahl (mit Vielfachheit)")
for (kind, c, v), n in sorted(hist.items()):
    print(f"{kind} | {c} | {v} | {n}")
