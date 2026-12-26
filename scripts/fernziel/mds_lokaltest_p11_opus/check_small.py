#!/usr/bin/env python3
"""Dekodiert und prueft Zeugen der Teilmodelle V(p) und A(p) unabhaengig von den
Klauseln (nur Variablenreihenfolge der Kodierer wird benutzt).

  check_small.py V p [hole] < kissat_ausgabe
  check_small.py A p        < kissat_ausgabe
Exit 0 genau dann, wenn der Zeuge alle Bedingungen erfuellt.
"""
import itertools, sys
from collections import Counter

kind, p = sys.argv[1], int(sys.argv[2])
hole = 'hole' in sys.argv[3:]
q = p - 1
true = set()
for line in sys.stdin:
    if line.startswith('v'):
        true |= {int(x) for x in line.split()[1:] if int(x) > 0}
bad = Counter()
lo, hi = (p - 3) // 2, (p - 1) // 2
if kind == 'V':
    E = list(itertools.combinations(range(q), 2))
    pts = {}
    var = 1
    for e in range(len(E)):
        for s in range(q):
            for t in range(q):
                for c in range(q):
                    if var in true:
                        pts.setdefault(e, []).append((s, t, c))
                    var += 1
    for e in range(len(E)):
        P = pts.get(e, [])
        if len(P) != q or any(len({x[k] for x in P}) != q for k in range(3)):
            bad['T'] += 1
    allp = [x for e in pts for x in pts[e]]
    if len(set(allp)) != len(allp):
        bad['D'] += 1
    owner = {x: e for e in pts for x in pts[e]}
    for x, y in itertools.combinations(allp, 2):
        if sum(x[k] == y[k] for k in range(3)) == 2 and set(E[owner[x]]) & set(E[owner[y]]):
            bad['A'] += 1
    for k in range(3):
        cnt = Counter(tuple(x[m] for m in range(3) if m != k) for x in allp)
        for u in range(q):
            for v in range(q):
                if cnt[(u, v)] not in (lo, hi):
                    bad['G'] += 1
    if hole:
        for w in range(q):
            Pw = [x for x in allp if w in E[owner[x]]]
            st = {(x[0], x[1]) for x in Pw}
            sc = {(x[0], x[2]) for x in Pw}
            tc = {(x[1], x[2]) for x in Pw}
            for s, t, c in itertools.product(range(q), repeat=3):
                if (s, t) not in st and (s, c) not in sc and (t, c) not in tc:
                    bad['H'] += 1
elif kind == 'A':
    N = p + 1
    RS = list(itertools.combinations(range(N), 4))
    word = {}
    var = 1
    for R in RS:
        for x in R:
            vals = [g for g in range(q) if var + g in true]
            if len(vals) != 1:
                bad['eins'] += 1
            word[(R, x)] = vals[0] if vals else -1
            var += q
    for R1, R2 in itertools.combinations(RS, 2):
        I = set(R1) & set(R2)
        if sum(word[(R1, x)] == word[(R2, x)] for x in I) >= 2:
            bad['P'] += 1
    for x in range(N):
        for y in range(N):
            if x == y:
                continue
            cnt = Counter(word[(R, x)] for R in RS if x in R and y in R)
            for g in range(q):
                if cnt[g] not in (lo, hi):
                    bad['G'] += 1
print(' '.join(f'{k} {v}' for k, v in sorted(bad.items())) or 'alle Bedingungen erfuellt')
sys.exit(1 if bad else 0)
