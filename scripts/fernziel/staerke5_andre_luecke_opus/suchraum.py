"""Exakte Größen der DL-Suchräume (Burnside über die 336 Elemente von PGL2(7)):
gerichtete simultane Paarbahnen (A, B) = (1/336) sum_g fix_A(g) fix_B(g); Listenzahlen.
Eingabe: fix_*.txt aus fixcount. Ausgabe ohne Zeiten. Kostenmaß: Paarbahnen x Q-Listen."""
import sys
def ld(f):
    v = list(map(int, open(f).read().split())); return v[0], v[1:]
H = {'123': 'ab0', '125': 'ab1', '124': 'ab2'}
HQ = {'123': 'q0', '125': 'q1', '124': 'q2'}
LOW = ['u12', 'u13', 'u34']
fam = {}
for t, f in H.items(): fam['H' + t] = ld(f'fix_{f}.txt')
for u in LOW:
    for c in 'DS': fam[f'{u}{c}'] = ld(f'fix_ab_{u}{c}.txt')
qf = {}
for t, f in HQ.items(): qf['H' + t] = ld(f'fix_{f}.txt')
for u in LOW: qf[u] = ld(f'fix_q_{u}.txt')
def directed(x, y):
    s = sum(a * b for a, b in zip(fam[x][1], fam[y][1])); assert s % 336 == 0; return s // 336
print('A/B-Listenfamilien (gute Markierung im gewählten Träger):')
for k, (n, f) in fam.items(): print(f'  {k:6s} Listen {n:7d}')
print('Q-Listenfamilien (beliebige Marken):')
for k, (n, f) in qf.items(): print(f'  {k:6s} Listen {n:7d}')
NQ = {k: v[0] for k, v in qf.items()}
print('gerichtete Paarbahnen (A-Familie x B-Familie):')
keys = list(fam)
tot = {}
for i, x in enumerate(keys):
    for y in keys[i:]:
        d = directed(x, y); tot[(x, y)] = d
        print(f'  {x:6s} {y:6s} {d:9d}')
# Kostenmaß der gemischten halbierten Tests: Paarbahnen x Q-Listen (bis Ankertausch)
# Umfang in Paar-Q-Prüfungen (Paarbahnen x Q-Listen); gleiche Familie: ungeordnet ~ gerichtet/2
def units(pairs):
    return sum(tot[(x, y)] // (2 if x == y else 1) * NQ[q] for x, y in pairs for q in NQ_use)
NQ_use = ['H123', 'H125', 'H124']
hp = [(x, y) for (x, y) in tot if x.startswith('H') and y.startswith('H')]
print('Umfang halbiert (alle 18 Klassen):', units(hp))
NQ_use = list(NQ)
low_high_D = [(x, y) for (x, y) in tot if x.startswith('H') and y.endswith('D')]
low_any = [(x, y) for (x, y) in tot if not (x.startswith('H') and y.startswith('H'))
           and not (x.endswith('D') and y.endswith('D'))]
print('Umfang niedrig dominant x halbiert, alle sechs Q-Familien:', units(low_high_D))
print('Umfang aller Ankerpaare mit niedrigem Stern außer (D, D), alle sechs Q-Familien:', units(low_any))
