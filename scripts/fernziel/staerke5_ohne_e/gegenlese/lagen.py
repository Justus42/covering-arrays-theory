#!/usr/bin/env python3
"""Gegenlese: eigene Aufzaehlung fuer beliebige Lage; Kennzahlen wie Teil A/B, unabhaengig von boegen.c."""
import os, sys, itertools, time
from collections import Counter
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
sys.dont_write_bytecode = True
import ebenen

def lade(name):
    if name.startswith('pgx'):
        q = int(name[3:]); geraden = ebenen.pg(q)
    else:
        geraden, q = ebenen.ebene(name)
    n = len(geraden)
    line = {}
    for L, g in enumerate(geraden):
        for x, y in itertools.combinations(g, 2):
            assert (x, y) not in line
            line[(x, y)] = L; line[(y, x)] = L
    assert len(line) == n * (n - 1)
    return geraden, q, line

def lage(geraden, q, line, V, A, B, voll=True):
    gs = [frozenset(g) for g in geraden]
    n = len(geraden)
    sicht = [L for L in range(n) if V in gs[L] and L not in (A, B)]
    assert V in gs[A] and V in gs[B] and len(sicht) == q - 1
    sp = [[p for p in geraden[L] if p != V] for L in sicht]
    boegen = []
    def rek(i, gew, verboten):
        if i == q - 1:
            boegen.append(tuple(gew)); return
        for p in sp[i]:
            if p in verboten: continue
            neu = set(verboten)
            for r in gew: neu |= gs[line[(p, r)]]
            gew.append(p); rek(i + 1, gew, neu); gew.pop()
    rek(0, [], set())
    if not voll: return len(boegen)
    def kl(b):
        res = ''
        for nm, Z in (('a', A), ('b', B)):
            for R in geraden[Z]:
                if R != V and len({line[(R, p)] for p in b}) == len(b): res += nm
        return res or 'v'
    K = {b: kl(b) for b in boegen}
    kc = Counter(K.values())
    durch = {}
    pc = Counter()
    for b in boegen:
        for t in itertools.combinations(b, 3): durch.setdefault(t, []).append(b)
        for p in itertools.combinations(b, 2): pc[p] += 1
    ntau = (q - 1) * (q - 2) * (q - 3) // 6 * (q ** 3 - q ** 2)
    hz = Counter(min(len(v), 6) for v in durch.values()); hz[0] = ntau - len(durch)
    def genau(lst):
        best = 1
        for r in range(2, len(lst) + 1):
            if not any(all(len(set(x) & set(y)) == 3 for x, y in itertools.combinations(s, 2)) for s in itertools.combinations(lst, r)): break
            best = r
        return best
    hg = Counter(); mus = Counter(); groesser = gleich = 0
    for t, lst in durch.items():
        hg[genau(lst)] += 1
        for x, y in itertools.combinations(lst, 2):
            if len(set(x) & set(y)) > 3: groesser += 1
            if K[x] == K[y] and K[x] != 'v': gleich += 1
        for s in itertools.combinations(lst, 3):
            if all(len(set(x) & set(y)) == 3 for x, y in itertools.combinations(s, 2)):
                mus[''.join(sorted(K[x] for x in s))] += 1
    hg[0] = ntau - len(durch)
    npaare = (q - 1) * (q - 2) // 2 * q * q
    return (len(boegen), sorted(kc.items()), [hz[i] for i in range(7)], [hg[i] for i in range(6)], groesser, gleich,
            npaare - len(pc), min(pc.values()) if len(pc) == npaare else 0, sorted(mus.items()))

if __name__ == '__main__':
    name = sys.argv[1]
    geraden, q, line = lade(name)
    for arg in sys.argv[2:]:
        V, A, B = map(int, arg.split(','))
        t0 = time.time()
        print(name, (V, A, B), lage(geraden, q, line, V, A, B), '%.1fs' % (time.time() - t0), flush=True)
