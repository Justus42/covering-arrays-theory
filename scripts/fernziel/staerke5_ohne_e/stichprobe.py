#!/usr/bin/env python3
"""Stichprobe ueber Tripel tau in jeder Lagenbahn einer Ebene (STAERKE5-OHNE-E).

Aufruf: stichprobe.py BOEGEN-BINARY ARBEITSVERZEICHNIS EBENE M [JOBS]
Je Lagenbahn (Vertreter) werden M Tripel tau gezogen (fester Startwert): drei sichtbare Geraden,
je ein Punkt, nicht kollinear.  boegen (Modus T) zaehlt alle Boegen der Form durch V und tau.
Ausgabe je Bahn: Bahnlaenge, Zahl der tau nach Bogenzahl, Klassen der Boegen, groesste Menge
paarweise genau in tau schneidender Boegen, Schaetzung der Boegen je tau (Mittel) und je Lage.
Fuer pg25, pg27 (Kontrolle) vier zufaellige Lagen statt der Bahnen; dort muss jedes tau in genau
zwei Boegen liegen, einer je Zusatzgerade.
Die Ausgabe haengt nicht von JOBS ab.
"""
import random
import subprocess
import sys
from concurrent.futures import ThreadPoolExecutor

import bahnen
import ebenen


def aufgaben(geraden, q, lage, M, rng):
    V, A, B = lage
    durch = [L for L, g in enumerate(geraden) if V in g]
    sicht = [L for L in durch if L not in (A, B)]
    gs = [set(g) for g in geraden]
    out = []
    while len(out) < M:
        g3 = rng.sample(sicht, 3)
        p = [rng.choice([x for x in geraden[L] if x != V]) for L in g3]
        if any(p[0] in s and p[1] in s and p[2] in s for s in gs):
            continue
        out.append('T %d %d %d %d %d %d' % (V, A, B, p[0], p[1], p[2]))
    return out


def main():
    binary, work, name, M = sys.argv[1], sys.argv[2], sys.argv[3], int(sys.argv[4])
    jobs = int(sys.argv[5]) if len(sys.argv) > 5 else 4
    rng = random.Random(20261223)
    if name.startswith('pg'):                # Kontrolle: vier zufaellige Lagen, keine Bahnen
        geraden, q = ebenen.ebene(name)
        ngen, bb = 0, []
        for _ in range(4):
            V = rng.randrange(len(geraden))
            A, B = sorted(rng.sample([L for L, g in enumerate(geraden) if V in g], 2))
            bb.append(((V, A, B), 1))
    else:
        geraden, q, bb, ngen = bahnen.bahnen(name)
    pfad = '%s/%s.txt' % (work, name)
    ebenen.schreibe(geraden, q, pfad)
    alle = []
    for i, (lage, laenge) in enumerate(bb):
        for t in aufgaben(geraden, q, lage, M, rng):
            alle.append((i, t))
    teile = [alle[j::jobs] for j in range(jobs)]

    def lauf(teil):
        r = subprocess.run([binary, pfad], input='\n'.join(t for _, t in teil) + '\n',
                           capture_output=True, text=True)
        if r.returncode != 0:
            raise RuntimeError(r.stderr)
        zeilen = [z for z in r.stdout.split('\n') if z]
        assert len(zeilen) == len(teil)
        return [(i, z) for (i, _), z in zip(teil, zeilen)]
    with ThreadPoolExecutor(jobs) as ex:
        erg = [x for teil in ex.map(lauf, teile) for x in teil]
    print('Ebene %s, q = %d, Erzeuger der Gruppe %d, Lagenbahnen %d, je Bahn %d Tripel' %
          (name, q, ngen, len(bb), M))
    print('  soll je Lage: %d Boegen (3 je tau); PG(2,q): %d (2 je tau)' % (3 * q * q * (q - 1), 2 * q * q * (q - 1)))
    print('  Bahn  Laenge   V   A   B | tau mit 0 1 2 3 4+ Boegen | Boegen a b v | genau max | Mittel je tau | Boegen je Lage (Schaetzung)')
    ges_tau = ges_bog = 0
    for i, (lage, laenge) in enumerate(bb):
        h = [0] * 5
        kl = [0, 0, 0]
        gmax = 0
        summe = 0
        for j, z in erg:
            if j != i:
                continue
            f = z.split('|')
            nbg = int(f[1])
            a, b, v, zwei = map(int, f[2].split())
            assert zwei == 0
            h[min(nbg, 4)] += 1
            kl[0] += a
            kl[1] += b
            kl[2] += v
            gmax = max(gmax, int(f[3]))
            summe += nbg
        assert sum(h) == M
        ges_tau += M * laenge
        ges_bog += summe * laenge
        print('  %4d %7d %3d %3d %3d | %4d %3d %3d %3d %3d | %4d %4d %4d | %d | %.4f | %.0f' %
              (i, laenge, lage[0], lage[1], lage[2], h[0], h[1], h[2], h[3], h[4],
               kl[0], kl[1], kl[2], gmax, summe / M, summe / M * q * q * (q - 1)))
    print('  gewichtet ueber alle Lagen: Mittel je tau %.5f' % (ges_bog / ges_tau))


if __name__ == '__main__':
    main()
