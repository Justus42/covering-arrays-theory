#!/usr/bin/env python3
"""Schichtenkarte einer Ebene: in welchen Lagen gibt es eine Schicht? (STAERKE5-SCHICHT)

Aufruf: schichtkarte.py PAARBOEGEN-BINARY ARBEITSVERZEICHNIS EBENE [JOBS] [MAXRUNDEN]

Je Lagenbahn (Vertreter (V, A, B) aus staerke5_ohne_e/bahnen.py) wird entschieden:
  * |E_V| = q^2 (V Translationspunkt, aus der Geradenliste bestimmt): paarboegen zaehlt alle Boegen
    der Form durch EIN Punktpaar.  Nach Satz E ist N_Form = q^2 * Anzahl exakt, und die Boegen der
    Lage zerfallen in so viele Schichten (Bahnen der Elationsgruppe).  Die Schichten werden
    ausgerollt und direkt an der Geradenliste geprueft: jede Bahn hat q^2 Boegen der Form, jedes
    Punktpaar auf verschiedenen sichtbaren Geraden liegt in genau einem; zwei Schichten sind
    "vertraeglich", wenn je zwei Boegen aus ihnen hoechstens zwei sichtbare Punkte teilen.
  * sonst: Punktpaare in fester Reihenfolge (Startwert 20261224, je Bahn eigene Folge), bis eines ohne
    Bogen gefunden ist.  Eine Schicht ueberdeckt jedes Paar; ein Paar ohne Bogen schliesst jede Schicht
    in der Lage aus.  Bleibt eine Bahn nach MAXRUNDEN Paaren offen, entscheidet volllage.py.
Die Ausgabe haengt nicht von JOBS ab.
"""
import os
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', 'staerke5_ohne_e'))
import bahnen      # noqa: E402
import ebenen      # noqa: E402
import zentral     # noqa: E402


def lauf(binary, pfad, aufgabe, zeige):
    r = subprocess.run([binary] + (['-b'] if zeige else []) + [pfad], input=aufgabe + '\n',
                       capture_output=True, text=True)
    if r.returncode != 0:
        raise RuntimeError(r.stderr)
    boegen = [list(map(int, z.split()[1:])) for z in r.stdout.split('\n') if z.startswith('B')]
    rz = next(z for z in r.stdout.split('\n') if z.startswith('R'))
    f = rz.split('|')
    return int(f[1]), int(f[2]), boegen


def pruefe_schichten(E, V, A, B, el, boegen):
    """Rollt die Boegen unter der Elationsgruppe aus und prueft Schichten direkt an der Geradenliste.
    Liefert (Zahl der Schichten, Zahl vertraeglicher Schichtpaare, Fehler)."""
    q = E.q
    sicht = [L for L in E.durch[V] if L not in (A, B)]
    spalte = {}
    for i, L in enumerate(sicht):
        for p in E.g[L]:
            if p != V:
                spalte[p] = i
    gruppe = [list(range(E.n))] + [b for _, b in el]
    assert len(gruppe) == q * q
    fehler = 0
    schichten = []
    for K in boegen:
        S = [tuple(b[p] for p in K) for b in gruppe]
        paare = set()
        for w in S:
            # Bogen der Form: je sichtbarer Geraden ein Punkt, keine drei kollinear
            if sorted(spalte[p] for p in w) != list(range(q - 1)):
                fehler += 1
            geraden = set()
            for i in range(q - 1):
                for j in range(i + 1, q - 1):
                    geraden.add(E.lin[w[i]][w[j]])
                    paare.add((w[i], w[j]) if w[i] < w[j] else (w[j], w[i]))
            if len(geraden) != (q - 1) * (q - 2) // 2:
                fehler += 1
        if len(set(S)) != q * q or len(paare) != q * q * (q - 1) * (q - 2) // 2:
            fehler += 1
        schichten.append(S)
    vertr = 0
    for i in range(len(schichten)):
        for j in range(i + 1, len(schichten)):
            # Gruppeninvarianz: es genuegt ein Bogen der ersten gegen alle der zweiten Schicht
            w = set(schichten[i][0])
            if all(len(w.intersection(u)) <= 2 for u in schichten[j]):
                vertr += 1
    return len(schichten), vertr, fehler


def main():
    binary, work, name = sys.argv[1], sys.argv[2], sys.argv[3]
    jobs = int(sys.argv[4]) if len(sys.argv) > 4 else 4
    maxrunden = int(sys.argv[5]) if len(sys.argv) > 5 else 6
    if name.startswith('pg'):                 # Kontrolle: eine Lage (die Gruppe ist auf den Lagen transitiv)
        geraden, q = ebenen.ebene(name)
        d = [L for L, g in enumerate(geraden) if 0 in g]
        bb, ngen = [((0, d[0], d[1]), (q * q + q + 1) * (q + 1) * q // 2)], 0
    else:
        geraden, q, bb, ngen = bahnen.bahnen(name)
    pfad = '%s/%s.txt' % (work, name)
    ebenen.schreibe(geraden, q, pfad)
    E = zentral.Ebene(geraden)
    gruppen = {}
    for (V, A, B), _ in bb:
        if V not in gruppen:
            el = E.elationen(V)
            gruppen[V] = (el, E.homologien(V))
    # Punktpaare je Bahn in fester Reihenfolge
    paare = []
    for nr_bahn, ((V, A, B), _) in enumerate(bb):
        rng = random.Random(20261224 * 1000 + nr_bahn)       # je Bahn eigene Folge, unabhaengig von MAXRUNDEN
        sicht = [L for L in E.durch[V] if L not in (A, B)]
        pl = []
        while len(pl) < maxrunden:
            g1, g2 = rng.sample(sicht, 2)
            p1 = rng.choice([x for x in geraden[g1] if x != V])
            p2 = rng.choice([x for x in geraden[g2] if x != V])
            if (p1, p2) not in pl:
                pl.append((p1, p2))
        paare.append(pl)
    erg = [[] for _ in bb]          # je Bahn Liste (Paar, Anzahl, Knoten, Boegen)
    offen = list(range(len(bb)))
    for runde in range(maxrunden):
        if not offen:
            break

        def eins(i):
            (V, A, B), _ = bb[i]
            p1, p2 = paare[i][runde]
            trans = len(gruppen[V][0]) + 1 == q * q
            a, kn, bg = lauf(binary, pfad, 'P %d %d %d %d %d' % (V, A, B, p1, p2), trans)
            return i, (p1, p2), a, kn, bg
        with ThreadPoolExecutor(jobs) as ex:
            res = list(ex.map(eins, offen))
        neu = []
        for i, pp, a, kn, bg in res:
            erg[i].append((pp, a, kn, bg))
            V = bb[i][0][0]
            trans = len(gruppen[V][0]) + 1 == q * q
            if not trans and a > 0:
                neu.append(i)
        offen = neu
    voll = {}
    if q <= 9:                               # kleine Ordnung: N_Form je Lage voll zaehlen (Teilbarkeit durch |G_V|)
        for i, ((V, A, B), _) in enumerate(bb):
            voll[i] = lauf(binary, pfad, 'L %d %d %d' % (V, A, B), False)[0]
    print('Ebene %s, q = %d, Erzeuger der Gruppe %d, Lagenbahnen %d' % (name, q, ngen, len(bb)))
    print('  Bahn  Laenge   V   A   B | |E_V| |G_V| | Paare: Boegen je Paar | Urteil')
    fehler = 0
    knoten = 0
    mit_schicht = 0
    offene = []
    for i, ((V, A, B), laenge) in enumerate(bb):
        el, hom = gruppen[V]
        eV = len(el) + 1
        gV = eV + hom
        zl = [a for _, a, _, _ in erg[i]]
        zahlen = ' '.join(map(str, zl)) if len(zl) <= 8 else '%d Paare, hoechstens %d, zuletzt %d' % (len(zl), max(zl), zl[-1])
        knoten += sum(kn for _, _, kn, _ in erg[i])
        if eV == q * q:
            pp, a, kn, bg = erg[i][0]
            ns, vertr, f = pruefe_schichten(E, V, A, B, el, bg)
            fehler += f
            if ns != a or (a * q * q) % gV != 0:
                fehler += 1
            urteil = 'Translationspunkt: N_Form = %d exakt, %d Schichten (direkt geprueft), vertraegliche Paare %d von %d' % (
                a * q * q, ns, vertr, ns * (ns - 1) // 2)
            if a:
                mit_schicht += laenge
        elif erg[i][-1][1] == 0:
            pp = erg[i][-1][0]
            urteil = 'keine Schicht: Paar (%d, %d) ohne Bogen' % pp
        else:
            urteil = 'offen: kein leeres Paar in %d Versuchen, weiter mit volllage.py' % len(erg[i])
            offene.append(i)
        if i in voll:
            urteil += '; N_Form = %d, teilbar durch |G_V|: %s' % (voll[i], 'ja' if voll[i] % gV == 0 else 'NEIN')
            if voll[i] % gV != 0 or (eV == q * q and voll[i] != erg[i][0][1] * q * q):
                fehler += 1
        print('  %4d %7d %3d %3d %3d | %5d %5d | %s | %s' % (i, laenge, V, A, B, eV, gV, zahlen, urteil))
    print('  Lagen mit Schicht: %d von %d; offene Bahnen: %s; Suchknoten %d; Fehler %d' %
          (mit_schicht, sum(c for _, c in bb), ' '.join(map(str, offene)) if offene else 'keine', knoten, fehler))
    return 1 if fehler else 0


if __name__ == '__main__':
    sys.exit(main())
