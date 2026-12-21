#!/usr/bin/env python3
"""B4, unabhaengige Pruefung der Zertifikate (nur Python-Standardbibliothek, kein nauty, kein b4.c).

Eingabe: input/P<i>.txt (Quadrat P in der ersten Zeile), certs/P<i>.txt.xz, die Vertreter
data/mds_q9/codes/n06k2-*.txt.gz (Pruefsumme gegen classes.json).
Je Zertifikatszeile  A B C  id  pi  sig :
  1. A, B, C (je 81 Ziffern, Zelle r*9+c) sind lateinische Quadrate, paarweise orthogonal und orthogonal zu
     Zeile, Spalte und P; d. h. die 81 Woerter (r, c, P, A, B, C) bilden einen (6, 81, 5)_9-Code (4-MOLS mit P).
  2. Zeile 0 von A, B, C ist 0..8 (Normierung), A, B, C verschieden.
  3. pi ist eine Permutation von 0..5, sig_j eine Permutation von 0..8, und die Bildmenge
     { w' : w'[pi[j]] = sig_j[w[j]] } ist genau die Wortmenge des Vertreters id.
Ausgabe: je P Zahl der Zeilen und Vertreter; Vereinigung; Pruefsumme der gelesenen Zertifikate.
"""
import gzip
import hashlib
import json
import lzma
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))

meta = {x['id']: x for x in json.load(open(os.path.join(ROOT, 'data/mds_q9/classes.json')))}
REP = {}
for rid, x in meta.items():
    if not rid.startswith('n06k2'):
        continue
    raw = gzip.open(os.path.join(ROOT, 'data/mds_q9', x['file'])).read()
    assert hashlib.sha256(raw).hexdigest() == x['sha256_words'], rid
    W = {tuple(map(int, l.split())) for l in raw.decode().splitlines() if l.strip()}
    assert len(W) == 81
    REP[rid] = W
assert len(REP) == 96

PERM9 = set(range(9))


def check_line(P, line):
    A, B, C, rid, pi, sig = line.split()
    sq = [P] + [[int(ch) for ch in X] for X in (A, B, C)]
    for X in sq[1:]:
        assert len(X) == 81 and X[:9] == list(range(9)), 'Normierung'
    assert len({A, B, C}) == 3, 'nicht verschieden'
    words = [(i // 9, i % 9) + tuple(X[i] for X in sq) for i in range(81)]
    for a in range(6):
        for b in range(a + 1, 6):
            assert len({(w[a], w[b]) for w in words}) == 81, 'nicht orthogonal'
    p = [int(ch) for ch in pi]
    assert sorted(p) == list(range(6))
    s = [[int(ch) for ch in sig[9 * j:9 * j + 9]] for j in range(6)]
    assert len(sig) == 54 and all(set(x) == PERM9 for x in s)
    img = set()
    for w in words:
        x = [0] * 6
        for j in range(6):
            x[p[j]] = s[j][w[j]]
        img.add(tuple(x))
    assert img == REP[rid], 'Bild ist nicht der Vertreter'
    return rid


def main():
    idx = [int(a) for a in sys.argv[1:]] or list(range(11))
    union = set()
    for i in idx:
        P = [int(x) for x in open(os.path.join(HERE, 'input', f'P{i}.txt')).readline().split()]
        assert len(P) == 81
        fn = os.path.join(HERE, 'certs', f'P{i}.txt.xz')
        data = lzma.open(fn).read()
        found, n = {}, 0
        for line in data.decode().splitlines():
            rid = check_line(P, line)
            found[rid] = found.get(rid, 0) + 1
            n += 1
        union |= set(found)
        print(f'P{i}: {n} Zertifikate geprueft, {len(found)} Vertreter, sha256 {hashlib.sha256(data).hexdigest()[:16]}')
        print('   ', ' '.join(r[6:] for r in sorted(found)))
    print(f'Vereinigung: {len(union)} von 96 Vertretern')
    maxi = {r for r in union if meta[r]['table_name'].startswith('EWmax4')}
    print(f'davon maximal (EW-Datei maxMOLS9.4): {len(maxi)}, nicht maximal: {len(union) - len(maxi)}')


if __name__ == '__main__':
    main()
