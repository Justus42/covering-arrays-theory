#!/usr/bin/env python3
"""Huelle einer Bogenliste unter der bekannten Lagengruppe einer Ebene Pi(x^e) (STAERKE5-LOKALFORM).

Aufruf: huelle.py NAME AUSGABE WOERTERDATEI...
  NAME = cm81 (e = 14) oder pgQ (e = 2), Lage ((unendlich), {Ferngerade, [x = 0]}) wie in ebenen_lf.py.
Ein Wort ist die Funktion g auf GF(q) \\ {0} (Position auf [x = c] = y, Gerade c - 1).  Erzeuger:
  (x, y) -> (x, y + t)        g -> g + t
  (x, y) -> (u x, u^e y)      g -> (x -> u^e g(x / u))       (u primitiv)
  (x, y) -> (x^p, y^p)        g -> (x -> g(x^(1/p))^p)
Alle drei halten V, die Ferngerade und [x = 0] fest und sind Kollineationen von Pi(x^e) (fuer die
Skalierung und Frobenius in lagenboegen.c an der Geradenliste geprueft).  Ausgabe: die Bahnvereinigung
als Zeilen "W ..."; auf stdout Zahl der Eingabewoerter, der Bahnen und der Woerter der Huelle.
"""
import sys

import ebenen_lf


def main():
    name, aus, dateien = sys.argv[1], sys.argv[2], sys.argv[3:]
    q = int(name[2:])
    e = 14 if name == 'cm81' else 2
    F = ebenen_lf.koerper(q)
    u = F.pot(ebenen_lf.primitiv(F), 1)
    ue = F.pot(u, e)
    uinv = F.inv[u]
    frob = [F.pot(x, F.p) for x in range(q)]
    frinv = [0] * q
    for x in range(q):
        frinv[frob[x]] = x
    ein = set()
    for d in dateien:
        with open(d) as f:
            for z in f:
                if z.startswith('W '):
                    w = tuple(map(int, z.split()[1:]))
                    assert len(w) == q - 1
                    ein.add(w)

    def g_von(w, x):
        return w[x - 1]

    def erzeuger(w):
        yield tuple(F.plus[y][1] for y in w)                                   # t = 1 (erzeugt mit p-fach)
        for t in (F.p, F.p ** 2, F.p ** 3)[:F.h - 1]:
            yield tuple(F.plus[y][t] for y in w)
        yield tuple(F.mal[ue][g_von(w, F.mal[x][uinv])] for x in range(1, q))   # Skalierung
        yield tuple(frob[g_von(w, frinv[x])] for x in range(1, q))              # Frobenius

    huelle = set()
    bahnen = 0
    for w0 in sorted(ein):
        if w0 in huelle:
            continue
        bahnen += 1
        huelle.add(w0)
        rand = [w0]
        while rand:
            w = rand.pop()
            for v in erzeuger(w):
                if v not in huelle:
                    huelle.add(v)
                    rand.append(v)
    with open(aus, 'w') as f:
        for w in sorted(huelle):
            f.write('W ' + ' '.join(map(str, w)) + '\n')
    print('  Eingabewoerter %d, Bahnen unter <Verschiebung in y, Skalierung, Frobenius> %d, Woerter der Huelle %d'
          % (len(ein), bahnen, len(huelle)))
    return 0


if __name__ == '__main__':
    sys.exit(main())
