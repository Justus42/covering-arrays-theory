#!/usr/bin/env python3
"""Lemma Z, Endkern (Opus): unabhaengige Gegenproben zur Doppeldreier-Suche.

(1) Zweiter Suchweg: dieselben Normierungen TT/TI, aber naive Rueckverfolgung in
    fester Reihenfolge x = 2,3,... bzw. 1,2,... mit Mengen statt Bitmasken, ohne
    MRV und ohne Inverstabellen. Vergleich der Loesungsmengen (als Mengen von f)
    mit der Ausgabe von doppeldreier.c.
(2) Vollaufzaehlung p = 7: alle f mit f(0) = f(1) = 0 (jedes K mit Z != leer ist
    projektiv so darstellbar). Fuer jedes nichtlineare f: hat der Kerndreier-
    Hypergraph von Z eine nichtkollineare Komponente? Vergleich der Invarianten-
    menge mit der aus der Suche.
Aufruf: gegenprobe.py LOESUNGSVERZEICHNIS
"""
import sys
from itertools import product
from analyse import analyse, points, lines_with, join


def naive(p, mode):
    inv = [0] + [pow(i, -1, p) for i in range(1, p)]
    out = set()

    def run(cons, fixed, order):
        f = dict(fixed)
        used = [set() for _ in cons]
        for (t, a, b), U in zip(cons, used):
            for x, y in fixed.items():
                if t == 'V' and x == a:
                    if y == b:
                        return
                    continue
                v = (y - b) * inv[(x - a) % p] % p if t == 'V' else (y - b * x) % p
                if v in U:
                    return
                U.add(v)

        def rec(i):
            if i == len(order):
                out.add(tuple(f[x] for x in range(p)))
                return
            x = order[i]
            for y in range(p):
                vs = []
                ok = True
                for (t, a, b), U in zip(cons, used):
                    if t == 'V' and x == a:
                        vs.append(None)
                        continue
                    v = (y - b) * inv[(x - a) % p] % p if t == 'V' else (y - b * x) % p
                    if v in U:
                        ok = False
                        break
                    vs.append(v)
                if not ok:
                    continue
                for v, U in zip(vs, used):
                    if v is not None:
                        U.add(v)
                f[x] = y
                rec(i + 1)
                for v, U in zip(vs, used):
                    if v is not None:
                        U.discard(v)
                del f[x]
        rec(0)

    if mode == 'TT':
        for b2 in range(2, p):
            for b3 in range(1, p):
                for b4 in range(b3 + 1, p):
                    run([('V', 0, 1), ('V', 0, b2), ('V', 1, b3), ('V', 1, b4)], {0: 0, 1: 0}, list(range(2, p)))
    else:
        for b2 in range(2, p):
            run([('I', 0, 0), ('I', 0, 1), ('V', 0, 1), ('V', 0, b2)], {0: 0}, list(range(1, p)))
    return out


def load(fn):
    return {tuple(map(int, l.split())) for l in open(fn)}


def key(r):
    return (r['M0'], r['Z'], r['heavy'], r['maxrho'], r['ceps'], r['secdist'])


def main():
    d = sys.argv[1]
    ok = True
    for p in (7, 11, 13):
        for mode in ('TT', 'TI'):
            a = naive(p, mode)
            b = load(f"{d}/sol_{p}_{mode}.txt")
            same = a == b
            ok &= same
            print(f"Suchweg 2, p={p} {mode}: {len(a)} Loesungen, identisch mit doppeldreier.c: {same}")
    # Vollaufzaehlung p = 7
    p = 7
    P = points(p)
    full = set()
    nnl = nkop = 0
    for tail in product(range(p), repeat=p - 2):
        f = [0, 0] + list(tail)
        if all(v == 0 for v in f):
            continue
        nnl += 1
        r = analyse(f, p, P)
        if r['ncl'] > 0:
            nkop += 1
            full.add(key(r))
    srch = set()
    for mode in ('TT', 'TI'):
        for f in load(f"{d}/sol_{p}_{mode}.txt"):
            a1 = (f[1] - f[0]) % p
            if all((f[x] - f[0] - a1 * x) % p == 0 for x in range(p)):
                continue
            srch.add(key(analyse(list(f), p, P)))
    same = full == srch
    ok &= same
    print(f"Vollaufzaehlung p=7: {nnl} nichtlineare f mit f(0)=f(1)=0, davon {nkop} mit "
          f"nichtkollinearer Dreierkomponente in Z; Invariantenklassen {len(full)}, "
          f"identisch mit Suche: {same}")
    for k in sorted(full):
        print("   ", k)
    print("GEGENPROBE OK" if ok else "GEGENPROBE FEHLGESCHLAGEN")
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
