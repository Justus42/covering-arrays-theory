#!/usr/bin/env python3
"""Unabhaengiger Pruefer fuer ein lokales Modell um das Paar (a,b), p = 11.

Eingabe (stdin): 1650 Zeilen 'i j k s t c_i c_j c_k' (i<j<k aus 0..p-1,
Symbole 0..p-2; p aus Umgebungsvariable P, Vorgabe 11).  Geprueft wird direkt auf den Woertern, ohne SAT-Variablen:
  W1  je Tripel zehn Woerter, jede der fuenf Koordinaten eine Permutation;
  W2  Traeger mit Schnitt 4: hoechstens eine Uebereinstimmung;
  W3  Traeger mit Schnitt 3: nicht alle drei gleich;
  G1  Gradbedingung Paar (a,b): jede Zelle (s,t) hat an jeder Ecke Grad 4/5;
  G2  Paar (a,i), Ecke b: #Woerter mit i in T, a=s, i=c ist 4 oder 5;
  G3  Paar (b,i), Ecke a: dasselbe mit b=t.
  H   (Option --hole) Lochbedingung: kein Lochdreieck in einer Vierermenge.
Mit Option --dot wird nur Dots Modell geprueft (W2 ohne (i,j), ohne W3, G2, G3).
Ausgabe: je Bedingung Anzahl Verletzungen; Exit 0 genau bei 0 Verletzungen.
"""
import itertools, os, sys
from collections import Counter

dot_only = '--dot' in sys.argv
p = int(os.environ.get('P', '11'))
Q = p - 1
NP = int(os.environ.get('NPTS', p))
LO, HI = (p - 3) // 2, (p - 1) // 2
DEGS = tuple(range(int(os.environ['LOFORCE']), HI + 1)) if 'LOFORCE' in os.environ else (LO, HI)
words = []
for line in sys.stdin:
    v = list(map(int, line.split()))
    if not v:
        continue
    i, j, k, s, t, ci, cj, ck = v
    assert 0 <= i < j < k < NP and all(0 <= x < Q for x in v[3:])
    words.append({'a': s, 'b': t, i: ci, j: cj, k: ck})
bad = Counter()
supp = lambda w: frozenset(w)
by = {}
for w in words:
    by.setdefault(supp(w), []).append(w)
if len(by) != len(list(itertools.combinations(range(NP), 3))) or any(len(v) != Q for v in by.values()):
    bad['W1'] += 1
for S, ws in by.items():
    for x in S:
        if sorted(w[x] for w in ws) != list(range(Q)):
            bad['W1'] += 1
for w1, w2 in itertools.combinations(words, 2):
    S1, S2 = supp(w1), supp(w2)
    I = S1 & S2
    if len(I) == 5:
        continue
    agree = [x for x in I if w1[x] == w2[x]]
    if len(I) == 4:
        if dot_only and 'a' not in agree and 'b' not in agree:
            continue  # Dots Modell kennt die Kopplung (i,j) nicht
        if len(agree) > 1:
            bad['W2'] += 1
    elif len(I) == 3 and not dot_only:
        if len(agree) == 3:
            bad['W3'] += 1
deg = Counter()
for w in words:
    for x in w:
        if x in ('a', 'b'):
            continue
        deg[('ab', w['a'], w['b'], x)] += 1
        deg[('ai', x, w['a'], w[x])] += 1
        deg[('bi', x, w['b'], w[x])] += 1
for s in range(Q):
    for t in range(Q):
        for x in range(NP):
            if deg[('ab', s, t, x)] not in DEGS:
                bad['G1'] += 1
            if not dot_only:
                if deg[('ai', x, s, t)] not in DEGS:
                    bad['G2'] += 1
                if deg[('bi', x, s, t)] not in DEGS:
                    bad['G3'] += 1
# H: Lochbedingung je Vierermenge Q = {a,b,i,j} (nur mit --hole)
if '--hole' in sys.argv:
    for i, j in itertools.combinations(range(NP), 2):
        qw = [w for w in words if i in w and j in w]
        crd = ['a', 'b', i, j]
        seen = {(x, y): {(w[x], w[y]) for w in qw} for x in crd for y in crd if x != y}
        for x, y, z in itertools.combinations(crd, 3):
            for u in range(Q):
                for v in range(Q):
                    for r in range(Q):
                        if (u, v) not in seen[(x, y)] and (u, r) not in seen[(x, z)] and (v, r) not in seen[(y, z)]:
                            bad['H'] += 1
for key in ('W1', 'W2', 'W3', 'G1', 'G2', 'G3', 'H'):
    print(key, bad[key])
sys.exit(1 if sum(bad.values()) else 0)
