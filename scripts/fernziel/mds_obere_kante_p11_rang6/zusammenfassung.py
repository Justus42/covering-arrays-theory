"""Fasst die Ausgaben mehrerer rang6-Prozesse zusammen, unabhaengig von ihrer Zahl.

Jeder Prozess schreibt je Anker einen Block (RAUM-/UEBERLEBENDER-Zeilen, dann die Zeile "Anker k: ...").
Die Bloecke werden nach k sortiert ausgegeben, danach eine Summenzeile ueber alle Anker.
"""
import re
import sys

blocks = {}
for fn in sys.argv[1:]:
    cur = []
    for line in open(fn):
        if line.startswith('Paarbahnen') or line.startswith('Summe'):
            continue
        cur.append(line)
        m = re.match(r'Anker\s+(\d+):', line)
        if m:
            k = int(m.group(1))
            assert k not in blocks, k
            blocks[k] = cur
            cur = []
    assert not cur, (fn, cur[:2])
keys = ['Rahmen', 'symmetrisch uebersprungen', 'sofort tot', 'Geraden', 'Endstufen', 'Gruppen voll', 'Hyperebenen voll',
        'Kandidatenraeume', 'verschieden', 'klein', 'Rang<R', 'Fixpunkt', 'Rahmen ', 'Kern', 'Breite', 'UEBERLEBEND']
tot = {}
pairs_r0 = []
for k in sorted(blocks):
    for line in blocks[k]:
        sys.stdout.write(line)
    a = blocks[k][-1]
    head, tail = a.split('|')
    for name in ['Rahmen', 'symmetrisch uebersprungen', 'sofort tot', 'Geraden', 'Endstufen', 'Gruppen voll', 'Hyperebenen voll',
                 'Kandidatenraeume', 'verschieden']:
        m = re.search(r'(?:^|[ (,])' + re.escape(name) + r' (\d+)', head.split('Stabilisator')[1] if name == 'Rahmen' else head)
        tot[name] = tot.get(name, 0) + int(m.group(1))
    for name in ['klein', 'Rang<R', 'Fixpunkt', 'Rahmen', 'Kern', 'Breite', 'UEBERLEBEND']:
        m = re.search(r'(?:^|[ ,])' + re.escape(name) + r' (\d+)', tail)
        tot['T ' + name] = tot.get('T ' + name, 0) + int(m.group(1))
    m = re.search(r'mit (\d+) Paaren', head)
    if int(m.group(1)) == 0:
        pairs_r0.append(k)
print(f'Summe ueber {len(blocks)} Anker: ' + ', '.join(f'{n} {tot[n]}' for n in
      ['Rahmen', 'symmetrisch uebersprungen', 'sofort tot', 'Geraden', 'Endstufen', 'Gruppen voll', 'Hyperebenen voll', 'Kandidatenraeume', 'verschieden']))
print('Pruefung der verschiedenen Raeume: ' + ', '.join(f'{n} {tot["T " + n]}' for n in ['klein', 'Rang<R', 'Fixpunkt', 'Rahmen', 'Kern', 'Breite', 'UEBERLEBEND']))
print(f'Anker ohne Paar fuer r0 (Pool 0): {len(pairs_r0)}')
