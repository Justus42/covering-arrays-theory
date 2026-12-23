#!/usr/bin/env python3
"""Ordnung 9, Nachtrag zu ordnung9.py (STAERKE5-OHNE-E): Ergaenzungspunkte in Paaren und Dreiern.

Aufruf: dreier9.py BOEGEN-BINARY ARBEITSVERZEICHNIS
Fuer alle Lagen (ueber Bahnvertreter, mit der Bahnlaenge gewichtet) von hall9, hall9d, hughes9:
 - Paare von Boegen durch ein tau mit Schnitt genau tau, nach Klassenmuster; bei zwei auf derselben
   Zusatzgeraden ergaenzbaren Boegen zusaetzlich, ob der Ergaenzungspunkt derselbe ist;
 - Dreier paarweise genau in tau schneidender Boegen, nach Klassenmuster und Zahl verschiedener
   Ergaenzungspunkte.
Der Ergaenzungspunkt wird hier in Python bestimmt (nicht aus boegen uebernommen) und die Klasse
mit der von boegen verglichen.
"""
import collections
import itertools
import subprocess
import sys

import bahnen
import ebenen


def main():
    binary, work = sys.argv[1], sys.argv[2]
    for name in ('hall9', 'hall9d', 'hughes9'):
        geraden, q, bb, _ = bahnen.bahnen(name)
        pfad = '%s/%s.txt' % (work, name)
        ebenen.schreibe(geraden, q, pfad)
        lin = {}
        for L, g in enumerate(geraden):
            for x in g:
                for y in g:
                    if x != y:
                        lin[(x, y)] = L
        paare = collections.Counter()
        dreier = collections.Counter()
        for (V, A, B), laenge in bb:
            r = subprocess.run([binary, '-b', pfad], input='L %d %d %d\n' % (V, A, B),
                               capture_output=True, text=True, check=True)
            bz = [z.split() for z in r.stdout.split('\n') if z.startswith('B ')]
            kl = [z[1] for z in bz]
            boegen = [tuple(map(int, z[2:])) for z in bz]
            R = []
            for b, k in zip(boegen, kl):
                erg = [(x, 'a' if x in geraden[A] else 'b') for x in geraden[A] + geraden[B]
                       if x != V and len({lin[(x, p)] for p in b}) == len(b)]
                assert len(erg) <= 1 and (erg[0][1] if erg else 'v') == k
                R.append(erg[0][0] if erg else None)
            durch = {}
            for i, b in enumerate(boegen):
                for t in itertools.combinations(b, 3):
                    durch.setdefault(t, []).append(i)
            for t, lst in durch.items():
                genau = {(x, y) for x, y in itertools.combinations(lst, 2)
                         if sum(u == v for u, v in zip(boegen[x], boegen[y])) == 3}
                for x, y in genau:
                    m = ''.join(sorted(kl[x] + kl[y]))
                    if kl[x] == kl[y] and kl[x] != 'v':
                        m = 'zwei ergaenzbare, gleiche Zusatzgerade, ' + ('gleicher Punkt' if R[x] == R[y] else 'verschiedene Punkte')
                    elif m == 'ab':
                        m = 'zwei ergaenzbare, verschiedene Zusatzgeraden'
                    elif m == 'vv':
                        m = 'zwei vollstaendige'
                    else:
                        m = 'ein ergaenzbarer, ein vollstaendiger'
                    paare[m] += laenge
                for s in itertools.combinations(lst, 3):
                    if all(p in genau for p in itertools.combinations(s, 2)):
                        ks = {kl[x] for x in s}
                        if ks == {'v'}:
                            m = 'drei vollstaendige'
                        elif len(ks) == 1:
                            m = 'drei ergaenzbare, gleiche Zusatzgerade, %d Ergaenzungspunkt(e)' % len({R[x] for x in s})
                        else:
                            m = 'gemischt'
                        dreier[m] += laenge
        print('Ebene %s (Summen ueber alle 4095 Lagen)' % name)
        for m, c in sorted(paare.items()):
            print('  Paare  | %-68s | %d' % (m, c))
        for m, c in sorted(dreier.items()):
            print('  Dreier | %-68s | %d' % (m, c))


if __name__ == '__main__':
    main()
