#!/usr/bin/env python3
"""Unabhaengige Stichprobe (Gegenlese): hall9, V=0, A=0, B=2.
Eigene Aufzaehlung (einfaches Backtracking ueber Punktmengen, kein boegen.c / gegenprobe.py)."""
import os, sys, itertools, time
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.dont_write_bytecode = True
import ebenen

geraden, q = ebenen.ebene('hall9')
n = len(geraden)
assert q == 9 and n == 91 and all(len(g) == 10 for g in geraden)
# eigener Axiomtest: je zwei Punkte auf genau einer Geraden
line = {}
for L, g in enumerate(geraden):
    for x, y in itertools.combinations(g, 2):
        assert (x, y) not in line
        line[(x, y)] = L; line[(y, x)] = L
assert len(line) == n * (n - 1)
gs = [frozenset(g) for g in geraden]
V, A, B = 0, 0, 2
assert V in gs[A] and V in gs[B]
sicht = [L for L in range(n) if V in gs[L] and L not in (A, B)]
assert len(sicht) == q - 1
sichtpkt = [[p for p in geraden[L] if p != V] for L in sicht]
gen = {p: i for i, ps in enumerate(sichtpkt) for p in ps}

def ist_bogen_der_form(b):
    pts = set(b)
    if len(pts) != q - 1: return False
    if sorted(gen.get(p, -1) for p in b) != list(range(q - 1)): return False   # je ein Punkt je sichtbarer Geraden
    full = pts | {V}
    return all(len(g & full) <= 2 for g in gs)                                 # q-Bogen mit V

def klasse(b):
    res = []
    for nm, Z in (('a', A), ('b', B)):
        for R in geraden[Z]:
            if R == V: continue
            ls = [line[(R, p)] for p in b]
            if len(set(ls)) == len(ls): res.append((nm, R))
    return res

tau = (9, 88, 86)
zeugen = [(9, 52, 53, 38, 88, 43, 86, 17), (9, 11, 55, 26, 88, 21, 86, 37), (9, 68, 12, 59, 88, 56, 86, 66)]
print('sichtbare Geraden:', sicht)
print('tau auf sichtbaren Geraden:', [gen.get(p) for p in tau], 'kollinear:', any(set(tau) <= g for g in gs))
for b in zeugen:
    print(b, 'Bogen der Form:', ist_bogen_der_form(b), 'Ergaenzungspunkte:', klasse(b))
for x, y in itertools.combinations(zeugen, 2):
    print('Schnitt:', sorted(set(x) & set(y)), 'genau tau:', set(x) & set(y) == set(tau))

# eigene Vollaufzaehlung: Geraden der Reihe nach, verbotene Punkte als Menge
t0 = time.time()
boegen = []
def rek(i, gew, verboten):
    if i == q - 1:
        boegen.append(tuple(gew)); return
    for p in sichtpkt[i]:
        if p in verboten: continue
        neu = set(verboten)
        for r in gew:
            neu |= gs[line[(p, r)]]
        gew.append(p); rek(i + 1, gew, neu); gew.pop()
rek(0, [], set())
print('Boegen der Form in Lage (0,0,2):', len(boegen))
assert all(ist_bogen_der_form(b) for b in boegen)
bs = set(boegen)
print('Zeugen in der Liste:', all(tuple(z) in bs for z in zeugen))
kl = {b: klasse(b) for b in boegen}
from collections import Counter
print('Klassen:', Counter(''.join(sorted(set(k for k, _ in v))) or 'v' for v in kl.values()), 'max Zahl Erg.punkte', max(len(v) for v in kl.values()))
# tau-Statistik
durch = {}
for b in boegen:
    for t in itertools.combinations(b, 3):
        durch.setdefault(frozenset(t), []).append(b)
ntau = 56 * (729 - 81)
hz = Counter(len(v) for v in durch.values()); hz[0] = ntau - len(durch)
print('tau nach Bogenzahl:', sorted(hz.items()))
def genau(lst):
    best = 1
    for r in range(2, len(lst) + 1):
        found = False
        for s in itertools.combinations(lst, r):
            if all(len(set(x) & set(y)) == 3 for x, y in itertools.combinations(s, 2)):
                found = True; break
        if not found: break
        best = r
    return best
hg = Counter(genau(v) for v in durch.values()); hg[0] = ntau - len(durch)
print('tau nach "genau":', sorted(hg.items()))
# Paare ohne Bogen
pc = Counter()
for b in boegen:
    for p in itertools.combinations(b, 2): pc[frozenset(p)] += 1
npaare = 28 * 81
print('Punktpaare ohne Bogen:', npaare - len(pc), 'von', npaare)
print('Boegen durch tau:', len(durch[frozenset(tau)]), 'genau:', genau(durch[frozenset(tau)]))
# Dreier nach Klassen
mus = Counter()
for t, lst in durch.items():
    for s in itertools.combinations(lst, 3):
        if all(len(set(x) & set(y)) == 3 for x, y in itertools.combinations(s, 2)):
            mus[''.join(sorted((kl[x][0][0] if kl[x] else 'v') for x in s))] += 1
print('Dreier nach Klassen:', sorted(mus.items()))
