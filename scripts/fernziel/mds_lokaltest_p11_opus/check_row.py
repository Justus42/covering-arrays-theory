#!/usr/bin/env python3
"""Dekodiert eine Kissat-Loesung von enc_row.py und prueft sie als Zeile (p = 11):
zehn Zellen, paar-disjunkt, jede Ecke Grad 4 oder 5, dazu die erzwungene
Symmetrie (SYM=5: x -> x+2 mod 10, Farbe c -> c+2; SYM=2: Involution).
Gibt das Zellgroessenprofil aus.  Exit 0 genau bei gueltiger Zeile.
"""
import itertools, os, sys
from collections import Counter

TR = list(itertools.combinations(range(11), 3))
true = set()
for line in sys.stdin:
    if line.startswith('v'):
        true |= {int(x) for x in line.split()[1:] if int(x) > 0}
col = {}
for n, T in enumerate(TR):
    cs = [c for c in range(10) if n * 10 + c + 1 in true]
    if len(cs) != 1:
        sys.exit('keine eindeutige Farbe')
    col[T] = cs[0]
bad = 0
for c in range(10):
    cell = [T for T in TR if col[T] == c]
    pairs = [pr for T in cell for pr in itertools.combinations(T, 2)]
    if len(pairs) != len(set(pairs)):
        bad += 1
    deg = Counter(x for T in cell for x in T)
    if any(deg[x] not in (4, 5) for x in range(11)):
        bad += 1
sym = os.environ.get('SYM', '5')
if sym == '5':
    sig, tau = (lambda x: x if x == 10 else (x + 2) % 10), (lambda c: (c + 2) % 10)
else:
    sig, tau = (lambda x: x if x == 10 else x ^ 1), (lambda c: c if c < 2 else c ^ 1)
for T in TR:
    if col[tuple(sorted(sig(x) for x in T))] != tau(col[T]):
        bad += 1
sizes = Counter(Counter(col.values()).values())
print('Profil (n17,n16,n15) =', (sizes[17], sizes[16], sizes[15]), 'Verletzungen', bad)
sys.exit(1 if bad else 0)
