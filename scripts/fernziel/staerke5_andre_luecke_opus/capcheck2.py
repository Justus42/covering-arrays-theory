"""Geometrische Entscheidung gedeckelter Fälle (Dot, Nachtrag 407 §3.3), für gemischte Typen:
Sind in A (Stern b, Vertreter aus abA) und B (Stern a, Liste aus abB) beide Chartachsen gemeinsame
Achsen beider Träger (Flagmaske genau 8), so trägt i zu allen vier Trägerwahlen bei, jeder der 46
übrigen Punkte zu mindestens einer: Summe >= 50 > 48 = 4*12.
Aufruf: python3 capcheck2.py <abA> <flagsA> <abB> <flagsB> <merged-output>"""
import sys
abA, flA, abB, flB, res = sys.argv[1:6]
def load(abf, flf):
    with open(abf) as f:
        na, nb = map(int, f.readline().split())
        reps = [tuple(map(int, f.readline().split())) for _ in range(na)]
        alls = [tuple(map(int, f.readline().split())) for _ in range(nb)]
    flags = [int(l) for l in open(flf)]
    assert len(flags) == nb
    return reps, {l: k for k, l in enumerate(alls)}, flags
repsA, idxA, flagsA = load(abA, flA)
_, _, flagsB = load(abB, flB)
n = undecided = 0
for line in open(res):
    if line.startswith('PASS'):
        raise SystemExit('PASS vorhanden: ' + line)
    if not line.startswith('CAP'):
        continue
    _, i, j, k = line.split(); i, j, k = int(i), int(j), int(k)
    fa, fb = flagsA[idxA[repsA[i]]], flagsB[j]
    ok = fa == 8 and fb == 8
    print('CAP', i, j, k, 'flagmask A', fa, 'flagmask B', fb, 'entschieden 50>48' if ok else 'OFFEN')
    n += 1; undecided += not ok
print('caps', n, 'geometrisch entschieden', n - undecided, 'offen', undecided)
assert undecided == 0
