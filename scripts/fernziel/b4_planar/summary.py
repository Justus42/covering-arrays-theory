#!/usr/bin/env python3
"""B4: Tabelle aus logs/ (Laeufe sym, sym2, nosym je P) und Querkontrollen.
Kontrollen: Partnerzahl Z3^2 = 12 445 836 (EW §3); Tripelzahl sym (hochgerechnet) = nosym; Spezies sym = sym2;
Vereinigung = 96; maximal/nicht maximal = 22/74."""
import json
import os
import re

HERE = os.path.dirname(os.path.abspath(__file__))
meta = json.load(open(os.path.join(HERE, 'input', 'planar.json')))
cls = {x['id']: x for x in json.load(open(os.path.join(HERE, '..', '..', '..', 'data/mds_q9/classes.json')))}


def parse(fn):
    if not os.path.exists(fn):
        return None
    t = open(fn).read()
    g = lambda pat, f=int: (lambda m: f(m.group(1)) if m else None)(re.search(pat, t))
    return {
        'T': g(r'Transversalen: (\d+)'), 'M': g(r'Partner: (\d+)'), 'Mnodes': g(r'Partner: \d+ \(Knoten (\d+)'),
        'orb': g(r'Bahnen der Partner unter G\(P\): (\d+)'), 'nA': g(r'A durchlaufen: (\d+)'),
        'BC': g(r'zusammen (\d+)'), 'trip': g(r'insgesamt .*: (\d+)'),
        'rec': g(r'\(je \{B,C\} einmal\): (\d+)'),
        'sp': set(re.search(r'Spezies:(.*)', t).group(1).split()) if 'Spezies:' in t else None,
        'time': g(r'gesamt ([\d.]+) s', float), 'stab': g(r'davon Bahnvertreter (\d+)'),
    }


rows, union, ok = [], set(), True
print(f"{'P':4s} {'|G|':>6s} {'Transv.':>7s} {'Partner':>9s} {'Bahnen':>6s} {'Tripel':>7s} {'Spez.':>5s} "
      f"{'Knoten ohne Sym.':>17s} {'Knoten sym':>12s} {'Knoten sym2':>12s} {'t nosym':>8s} {'t sym':>7s} {'t sym2':>7s}")
for m in meta:
    i = m['i']
    s = parse(f'{HERE}/logs/P{i}.sym.txt')
    s2 = parse(f'{HERE}/logs/P{i}.sym2.txt')
    n = parse(f'{HERE}/logs/P{i}.nosym.txt')
    if s['sp'] != s2['sp']:
        ok = False
        print(f'FEHLER P{i}: Spezies sym != sym2')
    if n and n['trip'] != s['trip']:
        ok = False
        print(f'FEHLER P{i}: Tripel sym {s["trip"]} != nosym {n["trip"]}')
    union |= s['sp']
    kn = f"{n['Mnodes'] + n['BC']:,}" if n else 'n. gel.'
    print(f"P{i:<3d} {m['aut']:6d} {s['T']:7d} {s['M']:9d} {s['orb']:6d} {s['trip']:7d} {len(s['sp']):5d} "
          f"{kn:>17s} {s['Mnodes'] + s['BC']:12,d} {s2['Mnodes'] + s2['BC']:12,d} "
          f"{(n['time'] if n else float('nan')):8.1f} {s['time']:7.1f} {s2['time']:7.1f}")
    if m['z3z3']:
        print(f"     Z3^2: Partner {s['M']} (EW §3: 12445836) -> {'OK' if s['M'] == 12445836 else 'FEHLER'}")
        ok &= s['M'] == 12445836
ids = {f'n06k2{x}' for x in union}
mx = sum(cls[r]['table_name'].startswith('EWmax4') for r in ids)
print(f"Vereinigung der Spezies ueber alle 11 P: {len(ids)} (Vorhersage 96); maximal {mx}, nicht maximal {len(ids) - mx}")
reps = open(f'{HERE}/logs/reps.txt').read()
ok &= len(ids) == 96 and mx == 22 and 'maximal 22, nicht maximal 74' in reps
# Maximalitaet aus b4 (7. Klasse vorhanden?) gegen Herkunft (EWmax4 = maximal)
for line in reps.splitlines()[:-1]:
    rid, st = line.split()
    if (st == 'maximal') != cls[rid]['table_name'].startswith('EWmax4'):
        ok = False
        print('FEHLER Maximalitaet', rid)
# Abdeckung: welche P liefern welche Spezies; kleinste Teilmengen der 11 P, die alle 96 liefern
import itertools
byP = {m['i']: parse(f"{HERE}/logs/P{m['i']}.sym.txt")['sp'] for m in meta}
cnt = {}
for i, S in byP.items():
    for x in S:
        cnt.setdefault(x, []).append(i)
hist = {}
for x, L in cnt.items():
    hist[len(L)] = hist.get(len(L), 0) + 1
print('Spezies nach Zahl der planaren Arten P, aus denen sie entstehen:', dict(sorted(hist.items())))
only = {x: L[0] for x, L in cnt.items() if len(L) == 1}
print('nur aus einem P:', ' '.join(f"{x}<P{i}" for x, i in sorted(only.items())))
for r in range(1, 12):
    covers = [c for c in itertools.combinations(sorted(byP), r) if len(set().union(*(byP[i] for i in c))) == len(union)]
    if covers:
        print(f'kleinste Teilmengen der P, die alle {len(union)} liefern: Groesse {r}, Anzahl {len(covers)}:',
              '; '.join('{' + ','.join(f'P{i}' for i in c) + '}' for c in covers[:12]))
        break
print('Kontrollen:', 'alle bestanden' if ok else 'FEHLER')
