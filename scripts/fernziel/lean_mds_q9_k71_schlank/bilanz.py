#!/usr/bin/env python3
"""Knotenbilanz je Spezies: K7.1 mit Wurzel-Symmetrie (mds_q9_t7/output.txt, Abschnitt 4b) gegen den typfreien
Streifentest (Streifen (0,0) und bester Streifen ueber i = 0..5, a = 0) und die Kernel-Eichung.
Aufruf: bilanz.py <repo> <tf_summary> <best.tsv>"""
import sys, re, csv, pathlib
repo = pathlib.Path(sys.argv[1])
tf = {l.split()[0]: l.split() for l in open(sys.argv[2])}
best = {r[0]: r for r in (l.rstrip('\n').split('\t') for l in open(sys.argv[3]))}
name2id = {r['table_name']: r['id'] for r in csv.DictReader(open(repo / 'data/mds_q9/classes.csv')) if r['n'] == '6'}
k71 = {}; ncand = {}
for l in open(repo / 'scripts/fernziel/mds_q9_t7/output.txt'):
    m = re.match(r'\[\d+/96, \d+ s\] (\S+): Kandidaten (\d+),.*dlx3 Vertreter \d+, Knoten (\d+)', l)
    if m: k71[name2id[m.group(1)]] = int(m.group(3)); ncand[name2id[m.group(1)]] = int(m.group(2))
assert len(k71) == 96, len(k71)
surv = ['n06k2-%02d' % i for i in (1, 2, 3, 4, 5, 7, 8, 9)]
excl = sorted(set(k71) - set(surv))
assert len(excl) == 88 and all(tf[i][1] == '0' for i in excl) and all(int(tf[i][1]) > 0 for i in surv)
S = lambda xs: sum(xs)
print('Typfreier Streifentest an (0,0): ausgeschlossen (0 Paar-Ueberdeckungen):', len(excl), '; mit Ueberdeckung:',
      ' '.join(surv))
print(f'K7.1 (Symmetrie) gesamt {S(k71.values()):,}; Ueberlebende {S(k71[i] for i in surv):,}; '
      f'davon n06k2-01 {k71["n06k2-01"]:,}; Ueberlebende ohne -01 {S(k71[i] for i in surv if i != "n06k2-01"):,}; '
      f'88 Ausgeschlossene {S(k71[i] for i in excl):,}')
s00 = S(int(tf[i][2]) for i in excl)
have = [i for i in excl if i in best and best[i][2] not in ('None', '')]
sb = S(int(best[i][2]) for i in have)
smin = S(min(k71[i], int(best[i][2]) if i in have else int(tf[i][2])) for i in excl)
print(f'Streifen (0,0) fuer die 88: {s00:,} Knoten; bester Streifen (i = 0..5, a = 0) fuer {len(have)} Spezies: {sb:,} '
      f'(dieselben an (0,0): {S(int(tf[i][2]) for i in have):,}; K7.1 dieselben: {S(k71[i] for i in have):,})')
print(f'je Spezies das Minimum aus K7.1 und Streifen: {smin:,} Knoten')
print('id\tK71_sym\tStreifen00\tbester\t(i,a)')
for i in excl:
    b = best.get(i, [i, '-', '-'])
    print(f'{i}\t{k71[i]}\t{tf[i][2]}\t{b[2]}\t{b[1]}')

# Kernelzeit (ohne Mathlib): K7.1 gepackt linear in der Kandidatenzahl (Stufe 5a: 2,0 ms bei 17 010, 2,3 ms bei 23 328),
# Streifen-Segment gemessen 1,56 ms je Knoten (n06k2-21, 4 000 Knoten, 6,25 s). Mathlib-Faktor 1,2-1,35 (Stufe 5a).
ms = lambda c: 2.0 + 0.3 * (c - 17010) / (23328 - 17010)
def h(sec): return f"{sec/3600:.1f} h ohne Mathlib, {1.2*sec/3600:.1f}-{1.35*sec/3600:.1f} h mit Mathlib-Faktor"
k_ex = S(k71[i] * ms(ncand[i]) / 1000 for i in excl)
k_sv = S(k71[i] * ms(ncand[i]) / 1000 for i in surv if i != 'n06k2-01')
k_01 = k71['n06k2-01'] * ms(ncand['n06k2-01']) / 1000
print()
print('Kernel K7.1 (gepackt, Symmetrie): 88 Ausgeschlossene', h(k_ex))
print('Kernel K7.1 (gepackt, Symmetrie): 7 Ueberlebende ohne -01', h(k_sv))
print('Kernel K7.1 (gepackt, Symmetrie): n06k2-01 (entfaellt)', h(k_01))
print('Kernel K7.1 heute (alle 96)', h(k_ex + k_sv + k_01))
print('Kernel Streifentest S(0,0) fuer die 88 (1,56 ms je Knoten)', h(s00 * 1.56e-3))
print('Kernel bester Streifen fuer die 88', h(sb * 1.56e-3))
tmin = S(min(k71[i] * ms(ncand[i]) / 1000, int(best[i][2]) * 1.56e-3) for i in excl)
nstr = sum(1 for i in excl if int(best[i][2]) * 1.56e-3 < k71[i] * ms(ncand[i]) / 1000)
print(f'Kernel je Spezies der billigere Weg (Streifen bei {nstr} Spezies)', h(tmin))
