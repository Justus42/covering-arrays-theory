#!/usr/bin/env python3
"""Volle Aufzaehlung einer Lage ueber die Gruppe G_V und Entscheidung "Schicht ja/nein" (STAERKE5-SCHICHT).

Aufruf: volllage.py PAARBOEGEN-BINARY UEBERDECKUNG-BINARY ARBEITSVERZEICHNIS EBENE BAHN [BAHN ...] [-j JOBS]

Fuer Lagen, in denen die zufaelligen Paare von schichtkarte.py alle einen Bogen tragen.
  1. G_V (alle Zentralkollineationen mit Zentrum V) aus der Geradenliste.
  2. Bahnen von G_V auf den Punktpaaren (p1, p2) der ersten beiden sichtbaren Geraden.  Jeder Bogen
     der Form geht durch genau ein solches Paar; paarboegen zaehlt alle Boegen durch je einen
     Bahnvertreter, die Bilder unter G_V sind alle Boegen der Lage (Kontrolle: Summe ueber die
     Bahnen von Bahnlaenge * Anzahl = Zahl der verschiedenen Boegen).
  3. Ueberdeckung: fuer jedes Punktpaar auf verschiedenen sichtbaren Geraden die Zahl der Boegen.
     Gibt es ein Paar ohne Bogen, traegt die Lage keine Schicht.  Sonst zaehlt ueberdeckung alle
     Schichten (exakte Ueberdeckungen der Punktpaare).
"""
import os
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'staerke5_ohne_e'))
import bahnen        # noqa: E402
import ebenen        # noqa: E402
import zentral       # noqa: E402
import schichtkarte  # noqa: E402


def main():
    arg = sys.argv[1:]
    jobs = 4
    if '-j' in arg:
        i = arg.index('-j')
        jobs = int(arg[i + 1])
        del arg[i:i + 2]
    binary, ueber, work, name = arg[:4]
    welche = [int(a) for a in arg[4:]]
    geraden, q, bb, ngen = bahnen.bahnen(name)
    pfad = '%s/%s.txt' % (work, name)
    ebenen.schreibe(geraden, q, pfad)
    E = zentral.Ebene(geraden)
    fehler = 0
    for b in welche:
        (V, A, B), laenge = bb[b]
        gruppe = [list(range(E.n))] + [p for _, p in E.elationen(V)] + [p for _, p in E.homologien(V, False)]
        sicht = [L for L in E.durch[V] if L not in (A, B)]
        l1 = [x for x in geraden[sicht[0]] if x != V]
        l2 = [x for x in geraden[sicht[1]] if x != V]
        offen = {(a, c) for a in l1 for c in l2}
        reps = []
        while offen:
            r = min(offen)
            bahn = {(g[r[0]], g[r[1]]) for g in gruppe}
            assert bahn <= offen
            offen -= bahn
            reps.append((r, len(bahn)))

        def eins(rl):
            (p1, p2), _ = rl
            return schichtkarte.lauf(binary, pfad, 'P %d %d %d %d %d' % (V, A, B, p1, p2), True)
        with ThreadPoolExecutor(jobs) as ex:
            res = list(ex.map(eins, reps))
        alle = set()
        soll = 0
        knoten = 0
        for (r, bl), (a, kn, bg) in zip(reps, res):
            soll += bl * a
            knoten += kn
            for K in bg:
                for g in gruppe:
                    alle.add(tuple(g[p] for p in K))
        if len(alle) != soll or len(alle) % len(gruppe) != 0:
            fehler += 1
        woerter = sorted(alle)
        # Ueberdeckung der Punktpaare
        cnt = {}
        for w in woerter:
            for i in range(q - 1):
                for j in range(i + 1, q - 1):
                    cnt[(w[i], w[j])] = cnt.get((w[i], w[j]), 0) + 1
        npaare = q * q * (q - 1) * (q - 2) // 2
        leer = npaare - len(cnt)
        hist = {}
        for v in cnt.values():
            hist[v] = hist.get(v, 0) + 1
        hist[0] = leer
        text = ', '.join('%d: %d' % kv for kv in sorted(hist.items()))
        print('Ebene %s, Bahn %d (Laenge %d, V = %d, A = %d, B = %d): |G_V| = %d, Paarbahnen auf zwei sichtbaren Geraden %s, '
              'Boegen je Vertreter %s' % (name, b, laenge, V, A, B, len(gruppe), [bl for _, bl in reps], [a for a, _, _ in res]))
        print('  N_Form = %d (Kontrolle Bahnsumme %d), Punktpaare nach Zahl der Boegen: %s' % (len(alle), soll, text))
        if leer:
            # ein leeres Paar ausweisen
            zeuge = None
            for i in range(q - 1):
                for j in range(i + 1, q - 1):
                    for a in geraden[sicht[i]]:
                        if a == V or zeuge:
                            continue
                        for c in geraden[sicht[j]]:
                            if c != V and (a, c) not in cnt and (c, a) not in cnt:
                                zeuge = (a, c)
                                break
                    if zeuge:
                        break
                if zeuge:
                    break
            print('  keine Schicht: %d Punktpaare ohne Bogen, etwa (%d, %d); Suchknoten %d' % (leer, zeuge[0], zeuge[1], knoten))
            # Fast-Schicht: liegen alle leeren Paare auf Geraden durch einen Punkt R der Zusatzgeraden?
            if set(hist) == {0, 1}:
                leere = [(a, c) for i in range(q - 1) for j in range(i + 1, q - 1)
                         for a in geraden[sicht[i]] if a != V for c in geraden[sicht[j]] if c != V and (a, c) not in cnt]
                gl = {}
                for a, c in leere:
                    gl[E.lin[a][c]] = gl.get(E.lin[a][c], 0) + 1
                R = None
                for X in geraden[A] + geraden[B]:
                    if X != V and all(X in E.auf[L] for L in gl):
                        R = X
                print('  Fast-Schicht: %d Boegen, paarweise hoechstens ein gemeinsamer Punkt; die leeren Paare liegen auf %d Geraden, '
                      'alle durch einen Punkt R der Zusatzgeraden: %s' % (len(woerter), len(gl), 'ja, R = %d' % R if R is not None else 'nein'))
        else:
            ein = '%d %d %d\n' % (npaare, len(woerter), (q - 1) * (q - 2) // 2)
            col = {}
            zeilen = []
            for w in woerter:
                zeilen.append(' '.join(str(col.setdefault((w[i], w[j]), len(col)))
                                       for i in range(q - 1) for j in range(i + 1, q - 1)))
            out = subprocess.run([ueber], input=ein + '\n'.join(zeilen) + '\n', capture_output=True, text=True,
                                 check=True).stdout.splitlines()
            print('  kein leeres Paar; exakte Ueberdeckung: %s; Suchknoten %d' % (out[-1], knoten))
    print('  Fehler %d' % fehler)
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
