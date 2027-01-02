"""Messung 3: prüft das Zeugenprotokoll von ofix (eine Zeile je genulltem Wort:
`d u_1 … u_d | c v g`), unabhängig von ofix.c: g ist ein Element der Liste aus prep_species.py,
bildet X auf X ab (hier erneut geprüft, für jedes benutzte g), fixiert die gewählten Wörter u_1..u_d
und bildet das widerlegte Kind c auf das genullte Wort v ab.
Aufruf: verify_witness.py SPEZIESDATEI KLASSE ZEUGENLOG"""
import sys, gzip
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / 'lean_export'))
import export as E
spf, cid, logf = sys.argv[1:4]
lines = open(spf).read().split("\n")
N, NP, NG = map(int, lines[0].split())
W = [tuple(map(int, l.split())) for l in lines[1:1 + N]]
els = []
for l in lines[2 + 2 * N: 2 + 2 * N + NG]:
    a = list(map(int, l.split())); els.append((a[:6], [a[6 + 9 * i: 15 + 9 * i] for i in range(6)]))
def app(g, w):
    cm, sm = g; out = [0] * 6
    for i, s in enumerate(w): out[cm[i]] = sm[i][s]
    return tuple(out)
X = set(E.words(cid, E.classes())[0])
okg = {}
n = bad = 0
op = gzip.open if logf.endswith(".gz") else open
for line in op(logf, "rt"):
    left, right = line.split("|")
    d, *path = map(int, left.split()); c, v, gi = map(int, right.split())
    assert d == len(path)
    g = els[gi]
    if gi not in okg: okg[gi] = set(app(g, x) for x in X) == X
    good = okg[gi] and all(app(g, W[u]) == W[u] for u in path) and app(g, W[c]) == W[v]
    n += 1; bad += not good
print(f"{cid} {logf.split('/')[-1]}: {n} Zeugen, {len(okg)} verschiedene Elemente, fehlerhaft {bad}")
sys.exit(1 if bad else 0)
