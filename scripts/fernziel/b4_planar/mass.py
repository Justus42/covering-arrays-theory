#!/usr/bin/env python3
"""B4, Gegenprobe der Tripelzahlen ueber eine Massenformel (unabhaengig von der Suche in b4.c).

Ein Tripel zu P ist eine Menge von drei Parallelklassen auf den 81 Zellen von P, die mit den drei Klassen
von P ein 6-Netz bilden. Zaehlt man die Paare (Spezies-Vertreter X, Punktbijektion phi: X -> Zellen, die drei
Klassen S von X auf die Klassen von P abbildet): Fuer festes X und S mit X|S ~ N(P) gibt es |G(P)| solche phi.
Ein Tripel T mit P u T ~ X wird von (X, S) genau |Stab_Aut(X)(S)| = |Aut(X)|/|O| mal getroffen, wenn S in der
Aut(X)-Bahn O liegt, die bei einem (jedem) Isomorphismus X -> P u T auf die Klassen von P geht; sonst nie.
Summe ueber S in O: jedes solche T genau |Aut(X)| mal, gegen |O| |G(P)| Paare. Also
    #Tripel(P) = sum_X sum_{Bahnen O von Aut(X) auf den Spaltentripeln mit X|S ~ P} |O| |G(P)| / |Aut(X)|,
vorausgesetzt, die 96 Vertreter sind vollstaendig fuer die 4-MOLS mit planarem Quadrat (das zeigt b4).
Stimmt die Summe mit der Zaehlung von b4 ueberein, so passen Suche und Vertreterliste zusammen.
Braucht dreadnaut (nauty 2.8.8) und ../mds_q9_t7.
"""
import gzip
import itertools
import json
import os
import re
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
sys.path.insert(0, os.path.join(HERE, '..', 'mds_q9_t7'))
from species import code_graph        # noqa: E402
from nautyutil import aut, canon_hash  # noqa: E402

q = 9
meta = json.load(open(os.path.join(HERE, 'input', 'planar.json')))
Ph = {}
for m in meta:
    P = [int(x) for x in open(os.path.join(HERE, 'input', f"P{m['i']}.txt")).readline().split()]
    Ph[canon_hash(*code_graph([(c // 9, c % 9, P[c]) for c in range(81)], 3, q))] = m['i']
assert len(Ph) == 11
G = {m['i']: m['aut'] for m in meta}

cls = [x for x in json.load(open(os.path.join(ROOT, 'data/mds_q9/classes.json'))) if x['id'].startswith('n06k2')]
total = {i: Fraction(0) for i in G}
contains = {}
for x in sorted(cls, key=lambda x: x['id']):
    X = [tuple(map(int, l.split())) for l in gzip.open(os.path.join(ROOT, 'data/mds_q9', x['file']), 'rt') if l.strip()]
    n, adj, cells = code_graph(X, 6, q)
    perms, grp = aut(n, adj, cells)
    a = int(round(float(grp)))
    colgens = [tuple(p[81 + 54 + j] - 135 for j in range(6)) for p in perms]
    # Bahnen der induzierten Gruppe auf den 3-Teilmengen der Spalten
    trip = list(itertools.combinations(range(6), 3))
    seen, orbs = set(), []
    for S in trip:
        if S in seen:
            continue
        O, todo = {S}, [S]
        while todo:
            T = todo.pop()
            for g in colgens:
                U = tuple(sorted(g[j] for j in T))
                if U not in O:
                    O.add(U)
                    todo.append(U)
        seen |= O
        orbs.append(sorted(O))
    for O in orbs:
        S = O[0]
        h = canon_hash(*code_graph([tuple(w[j] for j in S) for w in X], 3, q))
        if h in Ph:
            i = Ph[h]
            contains.setdefault(x['id'], set()).add(i)
            total[i] += Fraction(len(O) * G[i], a)
for i in sorted(total):
    v = total[i]
    print(f'P{i}: Massenformel {v}' + ('' if v.denominator == 1 else '  (nicht ganz!)'))
# Vergleich mit b4 (logs/P<i>.sym.txt)
ok = True
for i in sorted(total):
    t = open(os.path.join(HERE, 'logs', f'P{i}.sym.txt')).read()
    b = int(re.search(r'insgesamt .*: (\d+)', t).group(1))
    ok &= b == total[i]
print('Massenformel = Zaehlung b4 fuer alle 11 P:', 'ja' if ok else 'NEIN')
# je Spezies: planare Typen unter den 20 Quadraten = P, aus denen b4 die Spezies gefunden hat
found = {}
for i in G:
    t = open(os.path.join(HERE, 'logs', f'P{i}.sym.txt')).read()
    for x in re.search(r'Spezies:(.*)', t).group(1).split():
        found.setdefault('n06k2' + x, set()).add(i)
same = all(contains.get(x['id'], set()) == found.get(x['id'], set()) for x in cls)
print('je Spezies: enthaltene planare Typen = Fundorte in b4:', 'ja (96/96)' if same else 'NEIN',
      '; Spezies ohne planares Quadrat:', sum(1 for x in cls if not contains.get(x['id'])))
