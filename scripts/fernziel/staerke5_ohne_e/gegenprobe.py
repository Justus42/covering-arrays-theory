#!/usr/bin/env python3
"""Gegenprobe zu boegen.c (STAERKE5-OHNE-E), unabhaengig geschrieben, nur Standardbibliothek.

Teil 1 (Ordnung 9): fuer jede Lagenbahn von hall9, hall9d, hughes9 und eine Lage von pg9 werden die
Boegen der Form mit einem zweiten Verfahren aufgezaehlt (Punktmengen der Geraden, Test "keine drei
kollinear" ueber die Menge der verbotenen Punkte), jeder Punkt der Ebene als Ergaenzungspunkt
getestet, und die Statistik ueber alle Tripel tau direkt (Woerterbuch) gebildet.  Vergleich mit
der L-Zeile von boegen.
Teil 2 (Ordnung 25, 27): fuer einige Tripel tau Vergleich der Bogenmengen von boegen (Modus T, -b)
mit arcs.c aus scripts/fernziel/staerke5_hall25 (Opus), falls das Binary uebergeben wird.

Aufruf: gegenprobe.py BOEGEN-BINARY ARBEITSVERZEICHNIS [ARCS-BINARY]
"""
import itertools
import random
import subprocess
import sys

import bahnen
import ebenen


def lage_py(geraden, q, V, A, B):
    n = len(geraden)
    gs = [frozenset(g) for g in geraden]
    lin = {}
    for L, g in enumerate(geraden):
        for x in g:
            for y in g:
                if x != y:
                    lin[(x, y)] = L
    sicht = [L for L in range(n) if V in gs[L] and L not in (A, B)]
    pk = [[p for p in geraden[L] if p != V] for L in sicht]
    ng = len(sicht)
    boegen = []

    def rek(i, gew, verboten):
        if i == ng:
            boegen.append(tuple(gew))
            return
        for p in pk[i]:
            if p in verboten:
                continue
            neu = set(verboten)
            for c in gew:
                neu |= gs[lin[(p, c)]]
            gew.append(p)
            rek(i + 1, gew, neu)
            gew.pop()
    rek(0, [], set())
    # Klassen: jeder Punkt der Ebene wird getestet
    kl = []
    for b in boegen:
        voll = set(b) | {V}
        erg = []
        for R in range(n):
            if R in voll:
                continue
            ls = [lin[(R, x)] for x in voll]
            if len(set(ls)) == len(ls):
                erg.append(R)
        assert len(erg) <= 1, 'zwei Ergaenzungspunkte'
        if not erg:
            kl.append('v')
        else:
            assert erg[0] in gs[A] or erg[0] in gs[B]
            kl.append('a' if erg[0] in gs[A] else 'b')
    # Statistik ueber tau
    durch = {}
    for i, b in enumerate(boegen):
        for t in itertools.combinations(b, 3):
            durch.setdefault(t, []).append(i)
    nichtkoll = (ng * (ng - 1) * (ng - 2) // 6) * (q ** 3 - q ** 2)
    hz = [0] * 7
    hg = [0] * 6
    groesser = gleich = 0
    for t, lst in durch.items():
        hz[min(len(lst), 6)] += 1
        best = 1
        if len(lst) >= 2:
            gem = {}
            for x, y in itertools.combinations(lst, 2):
                c = sum(u == v for u, v in zip(boegen[x], boegen[y]))
                gem[(x, y)] = c
                if c > 3:
                    groesser += 1
                if kl[x] == kl[y] and kl[x] != 'v':
                    gleich += 1
            for r in range(len(lst), 1, -1):
                if any(all(gem[p] == 3 for p in itertools.combinations(s, 2))
                       for s in itertools.combinations(lst, r)):
                    best = r
                    break
        hg[min(best, 5)] += 1
    hz[0] = hg[0] = nichtkoll - len(durch)
    return (len(boegen), kl.count('a'), kl.count('b'), kl.count('v'), tuple(hz), tuple(hg), groesser, gleich)


def lage_c(binary, pfad, V, A, B):
    r = subprocess.run([binary, pfad], input='L %d %d %d\n' % (V, A, B), capture_output=True, text=True, check=True)
    f = [x.split() for x in r.stdout.strip().split('|')]
    return (int(f[1][0]), int(f[2][0]), int(f[2][1]), int(f[2][2]), tuple(map(int, f[3])), tuple(map(int, f[4])),
            int(f[5][0]), int(f[6][0]))


def main():
    binary, work = sys.argv[1], sys.argv[2]
    arcs = sys.argv[3] if len(sys.argv) > 3 else None
    fehler = 0
    print('Teil 1: Ordnung 9, zweites Verfahren gegen boegen (Modus L)')
    for name in ('pg9', 'hall9', 'hall9d', 'hughes9'):
        if name == 'pg9':
            geraden, q = ebenen.ebene(name)
            d = [L for L, g in enumerate(geraden) if 5 in g]
            reps = [(5, d[2], d[7])]
        else:
            geraden, q, bb, _ = bahnen.bahnen(name)
            reps = [l for l, _ in bb]
        pfad = '%s/%s.txt' % (work, name)
        ebenen.schreibe(geraden, q, pfad)
        ok = 0
        for (V, A, B) in reps:
            x = lage_py(geraden, q, V, A, B)
            y = lage_c(binary, pfad, V, A, B)
            if x == y:
                ok += 1
            else:
                fehler += 1
                print('  ABWEICHUNG', name, V, A, B, x, y)
        print('  %-8s %d Lagen verglichen, %d gleich' % (name, len(reps), ok))
    if arcs:
        print('Teil 2: Ordnung 25, 27, Bogenmengen durch tau: boegen gegen arcs.c (staerke5_hall25)')
        rng = random.Random(4711)
        for name, lage, anz in (('pg25', None, 3), ('hughes25', (0, 0, 1), 60), ('nf25', (625, 0, 626), 40),
                                ('pg27', None, 1), ('tw27', None, 3)):
            geraden, q = ebenen.ebene(name)
            pfad = '%s/%s.txt' % (work, name)
            ebenen.schreibe(geraden, q, pfad)
            gs = [set(g) for g in geraden]
            n = len(geraden)
            ok = gesamt = 0
            for _ in range(anz):
                if lage is None:
                    V = rng.randrange(n)
                    d = [L for L in range(n) if V in gs[L]]
                    A, B = sorted(rng.sample(d, 2))
                else:
                    V, A, B = lage
                    d = [L for L in range(n) if V in gs[L]]
                sicht = [L for L in d if L not in (A, B)]
                while True:
                    g3 = rng.sample(sicht, 3)
                    p = [rng.choice([x for x in geraden[L] if x != V]) for L in g3]
                    if not any(p[0] in s and p[1] in s and p[2] in s for s in gs):
                        break
                r1 = subprocess.run([binary, '-b', pfad], input='T %d %d %d %d %d %d\n' % (V, A, B, *p),
                                    capture_output=True, text=True, check=True)
                m1 = sorted(tuple(sorted(map(int, z.split()[2:]))) for z in r1.stdout.split('\n') if z.startswith('B '))
                r2 = subprocess.run([arcs, pfad, str(V), str(A), str(B)], input='3 %d %d %d\n' % tuple(p),
                                    capture_output=True, text=True, check=True)
                m2 = sorted(tuple(sorted(map(int, z.split()[2:]))) for z in r2.stdout.split('\n') if z.startswith('A '))
                gesamt += len(m1)
                if m1 == m2:
                    ok += 1
                else:
                    fehler += 1
                    print('  ABWEICHUNG', name, V, A, B, p, len(m1), len(m2))
            print('  %-8s %d Tripel verglichen, %d gleich, zusammen %d Boegen' % (name, anz, ok, gesamt))
    print('Gegenprobe: Fehler %d' % fehler)
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
