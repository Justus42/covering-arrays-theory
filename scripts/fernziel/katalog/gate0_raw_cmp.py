#!/usr/bin/env python3
"""Gate 0: Summe der Bahnlaengen je (k, rho) aus dem Katalog q = 4 gegen die Rohzaehlung raw_q4.
Aufruf: gate0_raw_cmp.py klassen_q4.txt raw_dateien..."""
import sys
from fractions import Fraction as Fr
from collections import Counter
cat = Counter()
for l in open(sys.argv[1]):
    if l.startswith('K '):
        d = dict(t.split('=', 1) for t in l.split()[1:] if '=' in t)
        cat[int(d['k']), Fr(d['rho'])] += int(d['bahn'])
raw = Counter()
for f in sys.argv[2:]:
    for l in open(f):
        if not l.startswith('raw'):
            continue
        k = int(l.split('k=')[1].split()[0])
        D = 24 * k
        for tok in l.split(':', 2)[2].split():
            N, c = tok.split(':')
            raw[k, Fr(int(N), D)] += int(c)
ks = sorted({k for k, _ in raw})
bad = 0
for k in ks:
    a = {r: c for (kk, r), c in cat.items() if kk == k}
    b = {r: c for (kk, r), c in raw.items() if kk == k}
    ok = a == b
    bad += not ok
    print(f"k={k}: Katalog {sum(a.values())} markierte Mengen, roh {sum(b.values())}, je rho gleich: {ok}")
print(f"GATE0 roh-vs-katalog: {'BESTANDEN' if not bad else 'FEHLER'} (k = {ks})")
