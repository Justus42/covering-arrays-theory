"""Vergleich der berechneten Automorphismengruppen (lift7 gruppen) mit den Originalangaben
in metadata.jsonl (Feld group = |G| in PGammaL(4,7), Feld orbits = Bahnlaengen auf den
50 Komponenten).  Aufruf: python3 vergleich_meta.py METADATA GRUPPEN_AUSGABE"""
import json, re, sys
meta = {}
for line in open(sys.argv[1]):
    d = json.loads(line)
    meta[d['id']] = d
n = bad = 0
for line in open(sys.argv[2]):
    m = re.match(r'(\S+) \|G\| = (\d+), Paarbahnen (\d+), Geradenbahnen([ \d]+)', line)
    if not m:
        continue
    n += 1
    i, g, orb = m.group(1), int(m.group(2)), sorted(map(int, m.group(4).split()))
    d = meta[i]
    mo = []
    for ln, c in re.findall(r'(\d+) \((\d+)\)', d['orbits']):
        mo += [int(ln)] * int(c)
    if g != d['group'] or sorted(mo) != orb:
        bad += 1
        print('ABWEICHUNG', i, g, d['group'], orb, sorted(mo))
print(f'Gruppenvergleich mit metadata.jsonl: {n} Spreizungen, Abweichungen {bad}')
sys.exit(1 if bad else 0)
