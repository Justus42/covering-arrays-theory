#!/usr/bin/env python3
"""Gegenlese zu STAERKE5-BZ, Zusatz: alle 3 x 4095 Lagen der nicht desarguesschen Ebenen der Ordnung 9 einzeln.

Aufruf: gl_alle.py GL_LAGE-BINARY ARBEITSVERZEICHNIS [PROZESSE]

Zweck: Die Zaehlungen des Berichts ueber "Lagen" (12 190 von 12 285 mit M_7 > M_7(PG), 78 mit M_6 > M_6(PG),
8055 / 3600 / 360 Lagen mit grossem Paar / grosser Fahne / grossem Punkt) sind dort ueber Lagenbahnen und
Bahnlaengen aus staerke5_ohne_e/bahnen.py gewichtet.  Hier wird jede Lage (V, {a, b}) einzeln mit gl_lage
gerechnet, ohne bahnen.py; die Bahnlaengen des Berichts werden damit als Haeufigkeiten der Kennzeilen
nachgeprueft.  Benutzt ebenen.ebene(name) nur fuer die Geradenlisten.  Deterministisch (sortierte Ausgabe).
Laufzeit etwa 20 CPU-Minuten, mit 4 Prozessen etwa 5 Minuten.
"""
import os
import re
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

HIER = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HIER, '..', '..', 'staerke5_ohne_e'))
import ebenen  # noqa: E402

GL_LAGE, WORK = sys.argv[1:3]
PROZ = int(sys.argv[3]) if len(sys.argv) > 3 else 4
PG9 = dict(M6=528768, M7=46656, M8=1296)     # in gl.py (run.sh) selbst gezaehlt


def rechne(arg):
    pfad, V, A, B = arg
    out = subprocess.run([GL_LAGE, pfad, str(V), str(A), str(B)], capture_output=True, text=True, check=True).stdout
    r = {}
    for z in out.splitlines():
        t = z.split()
        r[t[0]] = [int(x) for x in t[1:]]
    H, Psi, PhiA, PhiB = r['INV'][:4]
    assert r['M'][8] == r['ARCS'][0] and r['INV'][4] == Psi and r['INV'][5] == Psi
    # Kennzeile, unabhaengig von der Reihenfolge von a und b
    return (r['M'][6], r['M'][7], r['M'][8], r['QUAD'][1], r['QUAD'][2], H, Psi, min(PhiA, PhiB), max(PhiA, PhiB),
            r['PAAR'][0], r['PAAR'][1], r['PAAR'][2], r['PUNKT'][0], r['PUNKT'][1], r['PUNKT'][2], r['PUNKT'][4],
            r['FAHNE'][0], r['FAHNE'][1], r['FAHNE'][2])


def soll_kennzeilen():
    """Kennzeilen der Lagenbahn-Vertreter aus ../output.txt mit Bahnlaengen (Abschnitte Lemma G und Paare)."""
    g, f = {}, {}
    teil = ''
    for z in open(os.path.join(HIER, '..', 'output.txt')):
        if z.startswith('== '):
            teil = z
            continue
        m = re.match(r'\s+(hall9d?|hughes9)\s+(.*)', z)
        if not m:
            continue
        v = [int(x) for x in re.findall(r'-?\d+', m.group(2))]
        key = (m.group(1),) + tuple(v[:3])
        if teil.startswith('== Lemma G'):
            g[key] = (v[3], (v[4], v[5], v[6], v[7], v[8], v[9], v[10], min(v[11], v[12]), max(v[11], v[12])))
        elif teil.startswith('== Paare'):
            # Bahn N | pmin pmax pge pall | umin umax uge uall | fmin fmax fge fall | ...
            f[key] = (v[5], v[6], v[7], v[9], v[10], v[11], v[13], v[14], v[15])
    soll = {}
    for key, (bahn, kz) in g.items():
        p = f[key]
        k = (key[0], kz + p[:3] + p[3:6] + p[6:9])
        soll[k] = soll.get(k, 0) + bahn
    return soll


def main():
    soll = soll_kennzeilen()
    ist = {}
    gesamt = dict(lagen=0, m6=0, m7=0, m8=0, paar=0, fahne=0, punkt=0, voll=0, ohne=0, leerpaar=0)
    mx = {}
    print('Gegenlese STAERKE5-BZ, Zusatz: alle Lagen der nicht desarguesschen Ebenen der Ordnung 9 einzeln (ohne bahnen.py).')
    print('Kennzeile: M_6 M_7 M_8 | F_2 G | H Psi min(Phi) max(Phi) | Paar min max, Zahl >= 24 | Punkt min max, Zahl >= 216 | Fahne min max, Zahl >= 48')
    for name in ('hall9', 'hall9d', 'hughes9'):
        g, q = ebenen.ebene(name)
        pfad = os.path.join(WORK, name + '.ebene')
        with open(pfad, 'w') as fh:
            fh.write('%d\n' % q)
            for L in g:
                fh.write(' '.join(map(str, L)) + '\n')
        auftraege = []
        for V in range(len(g)):
            d = [L for L, x in enumerate(g) if V in x]
            auftraege += [(pfad, V, d[i], d[j]) for i in range(len(d)) for j in range(i + 1, len(d))]
        assert len(auftraege) == 4095
        with ThreadPoolExecutor(max_workers=PROZ) as ex:
            erg = list(ex.map(rechne, auftraege))
        hier = {}
        for e in erg:
            kz = e[:9] + e[9:12] + e[12:15] + e[16:19]
            hier[kz] = hier.get(kz, 0) + 1
            gesamt['lagen'] += 1
            gesamt['m6'] += e[0] > PG9['M6']
            gesamt['m7'] += e[1] > PG9['M7']
            gesamt['m8'] += e[2] >= PG9['M8']
            gesamt['paar'] += e[11] > 0
            gesamt['punkt'] += e[14] > 0
            gesamt['fahne'] += e[18] > 0
            gesamt['voll'] += e[15] > 0
            gesamt['ohne'] += e[2] == 0
            gesamt['leerpaar'] += e[9] == 0
        mx[name] = (max(e[2] for e in erg), max(e[10] for e in erg), max(e[17] for e in erg), max(e[13] for e in erg),
                    max(e[1] for e in erg))
        print('Ebene %s: 4095 Lagen, %d verschiedene Kennzeilen' % (name, len(hier)))
        for kz in sorted(hier):
            s = soll.get((name, kz))
            print('  %5d Lagen | %d %d %d | %d %d | %d %d %d %d | %d %d, %d | %d %d, %d | %d %d, %d | Bericht (Summe der Bahnlaengen): %s  %s'
                  % ((hier[kz],) + kz + (s, 'gleich' if s == hier[kz] else 'ABWEICHUNG')))
            ist[(name, kz)] = hier[kz]
        sys.stdout.flush()
    fehler = sum(1 for k in set(soll) | set(ist) if soll.get(k) != ist.get(k))
    print()

    def zeile(text, a, b):
        nonlocal fehler
        fehler += a != b
        print('  %-88s Ist %-26s Soll %-26s %s' % (text, a, b, 'gleich' if a == b else 'ABWEICHUNG'))
    zeile('Lagen insgesamt; mit M_6 > M_6(PG); mit M_7 > M_7(PG); mit M_8 >= M_8(PG)',
          (gesamt['lagen'], gesamt['m6'], gesamt['m7'], gesamt['m8']), (12285, 78, 12190, 0))
    zeile('Lagen mit einem Paar >= 24; einer Fahne >= 48; einem Punkt >= 216', (gesamt['paar'], gesamt['fahne'], gesamt['punkt']), (8055, 3600, 360))
    zeile('Lagen, in denen alle Boegen durch einen sichtbaren Punkt gehen (N > 0); Lagen ohne Bogen', (gesamt['voll'], gesamt['ohne']), (360, 240))
    zeile('Lagen mit einem Paar ohne Bogen (alle)', gesamt['leerpaar'], 12285)
    zeile('Hall(9): groesstes M_8, groesster Wert je Paar, Fahne, Punkt; groesstes M_7', mx['hall9'], (1080, 48, 96, 432, 59184))
    zeile('dual:    groesstes M_8, groesster Wert je Paar, Fahne, Punkt; groesstes M_7', mx['hall9d'], (408, 24, 48, 48, 67392))
    zeile('Hughes:  groesstes M_8, groesster Wert je Paar, Fahne, Punkt; groesstes M_7', mx['hughes9'], (324, 15, 24, 42, 54000))
    print()
    print('Abweichungen insgesamt: %d' % fehler)
    return fehler


if __name__ == '__main__':
    sys.exit(1 if main() else 0)
