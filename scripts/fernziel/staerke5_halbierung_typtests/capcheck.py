"""Geometrische Entscheidung gedeckelter Fälle wie Dot §3.3: Sind in A (Stern b) und B (Stern a)
beide Chartachsen gemeinsame Achsen beider Träger (Flagmaske genau 8 = nur Kombination 3),
so trägt i zu allen vier Trägerwahlen bei, jeder der 46 übrigen Punkte zu mindestens einer:
Summe >= 50 > 48 = 4*12. Aufruf: python3 capcheck.py <abfile> <abflags> <merged-output>"""
import sys
abf, flf, res = sys.argv[1:4]
with open(abf) as f:
    na, nb = map(int, f.readline().split())
    reps = [tuple(map(int, f.readline().split())) for _ in range(na)]
    alls = [tuple(map(int, f.readline().split())) for _ in range(nb)]
idx = {l: k for k, l in enumerate(alls)}
flags = [int(l) for l in open(flf)]
assert len(flags) == nb
n = undecided = 0
for line in open(res):
    if line.startswith('PASS'):
        raise SystemExit('PASS vorhanden: ' + line)
    if not line.startswith('CAP'):
        continue
    _, i, j, k = line.split(); i, j, k = int(i), int(j), int(k)
    fa, fb = flags[idx[reps[i]]], flags[j]
    ok = fa == 8 and fb == 8
    print('CAP', i, j, k, 'flagmask A', fa, 'flagmask B', fb, 'entschieden 50>48' if ok else 'OFFEN')
    n += 1; undecided += not ok
print('caps', n, 'geometrisch entschieden', n - undecided, 'offen', undecided)
assert undecided == 0
