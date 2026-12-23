#!/usr/bin/env python3
"""Ordnung 9 vollstaendig (STAERKE5-OHNE-E): alle Lagen (V, {A, B}) aller vier Ebenen der Ordnung 9.

Aufruf: ordnung9.py BOEGEN-BINARY ARBEITSVERZEICHNIS
Teil A: jede der 4095 Lagen je Ebene einzeln (boegen, Modus L), Zusammenfassung nach Kennzeile.
Teil B: je Lagenbahn (Vertreter; PG(2,9): eine Lage):
        - Punktpaare (zwei sichtbare Punkte auf verschiedenen sichtbaren Geraden) ohne Bogen,
        - Bueschel: Paare, durch die es q-1 Boegen gibt, die sich paarweise genau im Paar treffen
          und alle uebrigen sichtbaren Punkte ausserhalb der Verbindungsgeraden ueberdecken
          (so sehen die q-1 Boegen einer Familie durch ein Paar aus), exakte Ueberdeckung,
        - Schicht: q^2 Boegen, paarweise hoechstens ein gemeinsamer sichtbarer Punkt, jedes Punktpaar
          genau einmal (so sieht ein Netz Z(X,Y,W') in der Ebene ueber Z(X,Y,W) aus); nur gesucht,
          wenn jedes Punktpaar in einem Bogen liegt,
        - Klassenmuster der Dreier paarweise genau in tau schneidender Boegen, ein Zeuge.
"""
import collections
import itertools
import subprocess
import sys

import bahnen
import ebenen

sys.setrecursionlimit(10000)
Q = 9
SOLL = 3 * Q * Q * (Q - 1)



def exakte_ueberdeckung(zeilen, spalten, grenze):
    """Algorithmus X mit kleinster Spalte zuerst.  Liefert (Loesung oder None, Knoten, fertig)."""
    X = {s: set() for s in spalten}
    for i, z in enumerate(zeilen):
        for s in z:
            X[s].add(i)
    knoten = [0]
    loesung = []

    def waehle(i):
        entfernt = []
        for s in zeilen[i]:
            for j in X[s]:
                for t in zeilen[j]:
                    if t != s:
                        X[t].discard(j)
            entfernt.append(X.pop(s))
        return entfernt

    def zurueck(i, entfernt):
        for s in reversed(zeilen[i]):
            X[s] = entfernt.pop()
            for j in X[s]:
                for t in zeilen[j]:
                    if t != s:
                        X[t].add(j)

    def suche():
        knoten[0] += 1
        if knoten[0] > grenze:
            return None
        if not X:
            return True
        s = min(X, key=lambda c: len(X[c]))
        if not X[s]:
            return False
        for i in sorted(X[s]):
            loesung.append(i)
            e = waehle(i)
            r = suche()
            zurueck(i, e)
            if r is True:
                return True
            loesung.pop()
            if r is None:
                return None
        return False
    r = suche()
    return (list(loesung) if r is True else None), knoten[0], r is not None



def teil_a(binary, work, name):
    geraden, q = ebenen.ebene(name)
    pfad = '%s/%s.txt' % (work, name)
    ebenen.schreibe(geraden, q, pfad)
    n = len(geraden)
    auf = []
    for V in range(n):
        d = [L for L, g in enumerate(geraden) if V in g]
        for A, B in itertools.combinations(d, 2):
            auf.append('L %d %d %d' % (V, A, B))
    r = subprocess.run([binary, pfad], input='\n'.join(auf) + '\n', capture_output=True, text=True, check=True)
    sig = collections.Counter()
    for z in r.stdout.split('\n'):
        if not z:
            continue
        f = [x.split() for x in z.split('|')]
        nb = int(f[1][0])
        a, b, v, zwei = map(int, f[2])
        assert zwei == 0
        a, b = max(a, b), min(a, b)          # Reihenfolge von A, B ist ohne Bedeutung
        hz = tuple(map(int, f[3]))
        hg = tuple(map(int, f[4]))
        sig[(nb, a, b, v, hz, hg, int(f[5][0]), int(f[6][0]))] += 1
    print('Ebene %s: %d Lagen, %d verschiedene Kennzeilen' % (name, len(auf), len(sig)))
    print('  Lagen | Boegen (soll %d) | erg. auf einer / der anderen Zusatzgeraden, vollstaendig | tau mit 0,1,2,3,4,5,6+ Boegen |'
          ' tau nach "genau" 0,1,2,3,4,5+ | Paare mit Schnitt > tau | Paare gleicher Ergaenzungsgerade' % SOLL)
    for s, c in sorted(sig.items(), key=lambda x: (-x[0][0], x[0])):
        print('  %5d | %4d | %3d %3d %3d | %s | %s | %d | %d' %
              (c, s[0], s[1], s[2], s[3], ' '.join(map(str, s[4])), ' '.join(map(str, s[5])), s[6], s[7]))
    mx = max(s[0] for s in sig)
    print('  groesste Bogenzahl einer Lage: %d; Mittel je tau hoechstens %.3f; Lagen mit jedem tau in >= 1 Bogen: %d;'
          ' Lagen mit einem tau mit "genau" >= 3: %d; mit "genau" >= 4: %d' %
          (mx, mx / (Q * Q * (Q - 1)), sum(c for s, c in sig.items() if s[4][0] == 0),
           sum(c for s, c in sig.items() if s[5][3] + s[5][4] + s[5][5] > 0),
           sum(c for s, c in sig.items() if s[5][4] + s[5][5] > 0)))


def teil_b(binary, work, name):
    if name == 'pg9':
        geraden, q = ebenen.ebene(name)
        d = [L for L, g in enumerate(geraden) if 0 in g]
        bb, ngen = [((0, d[0], d[1]), len(geraden) * (q + 1) * q // 2)], 0
    else:
        geraden, q, bb, ngen = bahnen.bahnen(name)
    pfad = '%s/%s.txt' % (work, name)
    ebenen.schreibe(geraden, q, pfad)
    gs = [set(g) for g in geraden]
    print('Ebene %s: %d Lagenbahnen (Gruppe aus %d Erzeugern)' % (name, len(bb), ngen))
    zeuge = None
    for (V, A, B), laenge in bb:
        r = subprocess.run([binary, '-b', pfad], input='L %d %d %d\n' % (V, A, B),
                           capture_output=True, text=True, check=True)
        bz = [z.split() for z in r.stdout.split('\n') if z.startswith('B ')]
        kl = [z[1] for z in bz]
        boegen = [tuple(map(int, z[2:])) for z in bz]
        sicht = [L for L in range(len(geraden)) if V in gs[L] and L not in (A, B)]
        pk = [[p for p in geraden[L] if p != V] for L in sicht]
        allepaare = [(x, y) for i in range(len(pk)) for j in range(i + 1, len(pk)) for x in pk[i] for y in pk[j]]
        paare = {p: [] for p in allepaare}
        durch = {}
        for i, b in enumerate(boegen):
            for p in itertools.combinations(b, 2):
                paare[p].append(i)
            for t in itertools.combinations(b, 3):
                durch.setdefault(t, []).append(i)
        ohne = sum(1 for v in paare.values() if not v)
        mind = min(len(v) for v in paare.values())
        # Bueschel
        nb = 0
        for p, lst in paare.items():
            if len(lst) < q - 1:
                continue
            z = next(s for s in gs if p[0] in s and p[1] in s)
            rest = set(x for L in sicht if p[0] not in gs[L] and p[1] not in gs[L]
                       for x in geraden[L] if x != V and x not in z)
            zeilen = [[x for x in boegen[i] if x not in p] for i in lst]
            if any(x in z for zz in zeilen for x in zz):
                raise AssertionError('Bogenpunkt auf der Verbindungsgeraden')
            lsg, kn, fertig = exakte_ueberdeckung(zeilen, rest, 500000)
            assert fertig
            nb += lsg is not None
        # Schicht
        if ohne:
            schicht = 'keine Schicht (Paar ohne Bogen)'
        else:
            zeilen = [list(itertools.combinations(b, 2)) for b in boegen]
            lsg, kn, fertig = exakte_ueberdeckung(zeilen, set(allepaare), 2000000)
            assert fertig
            if lsg is not None:
                assert len(lsg) == q * q
                assert all(sum(u == v for u, v in zip(boegen[x], boegen[y])) <= 1
                           for x, y in itertools.combinations(lsg, 2))
            schicht = 'Schicht gefunden' if lsg is not None else 'keine Schicht'
        muster = collections.Counter()
        for t, lst in durch.items():
            if len(lst) < 3:
                continue
            for s in itertools.combinations(lst, 3):
                if all(sum(u == v for u, v in zip(boegen[x], boegen[y])) == 3 for x, y in itertools.combinations(s, 2)):
                    m = ''.join(sorted(kl[x] for x in s))
                    muster[m] += 1
                    if zeuge is None:
                        zeuge = (name, V, A, B, t, [(kl[x], boegen[x]) for x in s])
        print('  Lage %3d %3d %3d (Bahn %4d): %4d Boegen | Punktpaare ohne Bogen %4d von %d, Minimum je Paar %d | '
              'Paare mit Bueschel %d | %s | Dreier "genau" nach Klassen: %s' %
              (V, A, B, laenge, len(boegen), ohne, len(allepaare), mind, nb, schicht,
               ', '.join('%s %d' % kv for kv in sorted(muster.items())) or 'keine'))
    if zeuge:
        name, V, A, B, t, drei = zeuge
        print('  Zeuge (%s, V = %d, A = %d, B = %d), tau = %s:' % (name, V, A, B, t))
        for k, b in drei:
            print('    Klasse %s: %s' % (k, ' '.join(map(str, b))))
        for k, b in drei:                    # Kontrolle des Zeugen direkt an der Ebene
            pts = list(b) + [V]
            assert not any(len(s & set(pts)) > 2 for s in gs)
            vg = [next(L for L, s in enumerate(gs) if V in s and p in s) for p in b]
            assert A not in vg and B not in vg and len(set(vg)) == len(b) == q - 1
        for (k1, b1), (k2, b2) in itertools.combinations(drei, 2):
            assert set(b1) & set(b2) == set(t)
        print('    Kontrolle: drei q-Boegen durch V, paarweiser Schnitt genau {V} u tau: ok')


def main():
    binary, work = sys.argv[1], sys.argv[2]
    print('Teil A: alle Lagen einzeln')
    for name in ('pg9', 'hall9', 'hall9d', 'hughes9'):
        teil_a(binary, work, name)
    print('Teil B: Lagenbahnen: Punktpaare, Bueschel, Schicht, Klassenmuster')
    for name in ('pg9', 'hall9', 'hall9d', 'hughes9'):
        teil_b(binary, work, name)


if __name__ == '__main__':
    main()
