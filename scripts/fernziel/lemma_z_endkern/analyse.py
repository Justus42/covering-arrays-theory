#!/usr/bin/env python3
"""Lemma Z, Endkern (Opus): Auswertung der Doppeldreier-Loesungen.

Liest Loesungen f (eine Zeile f(0)..f(p-1)) aus doppeldreier.c, verwirft lineare f
(K kollinear), und berechnet fuer jedes uebrige K = {(1,x,f(x))} projektiv und
unabhaengig vom Suchchart:
  M0   = maximale Zahl von K-Punkten auf einer Geraden,
  Z    = Punkte auf keiner Sekante (direkt gegen alle Sekanten geprueft),
  Kerndreier-Hypergraph von Z (Geraden mit >= 3 Z-Punkten), Komponenten,
  nichtkollineare Komponenten, iterativer Kern C_eps fuer eps in EPS,
  Kontrolle, dass ein Doppeldreier am Chartpunkt (0:0:1) vorliegt.
Exakt, ohne Zufall. Aufruf: analyse.py p datei [datei ...] [--liste]
"""
import sys
from fractions import Fraction
from itertools import combinations
from collections import defaultdict, Counter

EPS = [Fraction(1, 10), Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)]
# zusaetzlich Schwelle rho > 2 (eps = 1 - 2/p), in main ergaenzt


def nrm(v, p):
    v = [x % p for x in v]
    for a in v:
        if a:
            ia = pow(a, -1, p)
            return tuple(x * ia % p for x in v)
    raise ValueError


def join(a, b, p):
    return nrm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]), p)


def points(p):
    return [(1, x, y) for x in range(p) for y in range(p)] + [(0, 1, m) for m in range(p)] + [(0, 0, 1)]


def lines_with(D, p, kmin=2):
    L = defaultdict(set)
    for a, b in combinations(D, 2):
        l = join(a, b, p)
        L[l].add(a); L[l].add(b)
    return {l: Q for l, Q in L.items() if len(Q) >= kmin}


def analyse(f, p, P):
    K = [(1, x, f[x]) for x in range(p)]
    sec = lines_with(K, p, 2)
    M0 = max(len(Q) for Q in sec.values())
    Ks = set(K)
    onsec = set()
    for l in sec:
        for z in P:
            if (l[0] * z[0] + l[1] * z[1] + l[2] * z[2]) % p == 0:
                onsec.add(z)
    Z = [z for z in P if z not in Ks and z not in onsec]
    heavy = lines_with(Z, p, 3)
    # Komponenten: Punkte verbunden, wenn auf gemeinsamer schwerer Geraden
    parent = {z: z for z in Z}

    def find(z):
        while parent[z] != z:
            parent[z] = parent[parent[z]]
            z = parent[z]
        return z
    for Q in heavy.values():
        Q = list(Q)
        for z in Q[1:]:
            parent[find(z)] = find(Q[0])
    comp = defaultdict(set)
    for z in Z:
        comp[find(z)].add(z)
    ncl = 0
    for C in comp.values():
        if len(C) >= 3 and len(lines_with(list(C), p, 2)) > 1:
            ncl += 1
    # Doppeldreier am Chartpunkt
    z0 = (0, 0, 1)
    dd = z0 in Z and sum(1 for Q in heavy.values() if z0 in Q) >= 2
    rho = Counter()
    for Q in heavy.values():
        s = len(Q)
        for z in Q:
            rho[z] += (s - 1) * (s - 2)
    ceps = []
    for e in EPS:
        C = set(Z)
        while True:
            hv = lines_with(list(C), p, 3)
            r = Counter()
            for Q in hv.values():
                s = len(Q)
                for z in Q:
                    r[z] += (s - 1) * (s - 2)
            C2 = {z for z in C if r[z] > (1 - e) * p}
            if C2 == C:
                break
            C = C2
        hv = lines_with(list(C), p, 3)
        # nichtkollineare Komponente in C?
        par = {z: z for z in C}

        def fd(z):
            while par[z] != z:
                par[z] = par[par[z]]
                z = par[z]
            return z
        for Q in hv.values():
            Q = list(Q)
            for z in Q[1:]:
                par[fd(z)] = fd(Q[0])
        cc = defaultdict(set)
        for z in C:
            cc[fd(z)].add(z)
        nc = sum(1 for X in cc.values() if len(X) >= 3 and len(lines_with(list(X), p, 2)) > 1)
        ceps.append((len(C), nc))
    secdist = tuple(sorted(Counter(len(Q) for Q in sec.values()).items()))
    deg = Counter(z for Q in heavy.values() for z in Q)
    return dict(maxdeg=max(deg.values(), default=0), M0=M0, Z=len(Z), heavy=tuple(sorted(len(Q) for Q in heavy.values())),
                ncl=ncl, dd=dd, maxrho=max(rho.values(), default=0), ceps=tuple(ceps), secdist=secdist)


def main():
    liste = '--liste' in sys.argv
    args = [a for a in sys.argv[1:] if a != '--liste']
    p = int(args[0])
    P = points(p)
    EPS.append(1 - Fraction(2, p))
    fs = set()
    for fn in args[1:]:
        for line in open(fn):
            fs.add(tuple(map(int, line.split())))
    lin = 0
    res = []
    for f in sorted(fs):
        a = (f[1] - f[0]) % p
        if all((f[x] - f[0] - a * x) % p == 0 for x in range(p)):
            lin += 1
            continue
        res.append(analyse(list(f), p, P))
        if liste:
            r = res[-1]
            print(f"  f = {' '.join(map(str, f))}   |Z|={r['Z']} schwer={list(r['heavy'])} M0={r['M0']}")
    nodd = sum(1 for r in res if not r['dd'])
    print(f"p={p}: verschiedene Loesungen f {len(fs)}, davon linear (K kollinear) {lin}, "
          f"nichtlinear {len(res)}; ohne Doppeldreier am Chartpunkt (waere Fehler) {nodd}")
    if not res:
        return
    typ = Counter((r['Z'], r['heavy']) for r in res)
    print("  (|Z|, Groessen der schweren Geraden) -> Anzahl f:",
          ", ".join(f"{k[0]},{list(k[1])}: {n}" for k, n in sorted(typ.items())))
    print(f"  max |Z| = {max(r['Z'] for r in res)}, max rho_Z = {max(r['maxrho'] for r in res)}, "
          f"max Punkte auf einer schweren Geraden = {max(max(r['heavy']) for r in res)}, "
          f"max schwere Geraden durch einen Kernpunkt = {max(r['maxdeg'] for r in res)}, "
          f"M0-Bereich = {min(r['M0'] for r in res)}..{max(r['M0'] for r in res)}")
    for i, e in enumerate(EPS):
        ne = sum(1 for r in res if r['ceps'][i][0] > 0)
        nc = sum(1 for r in res if r['ceps'][i][1] > 0)
        print(f"  C_eps, eps = {e} (Schwelle rho > {float((1 - e) * p):.2f}): nichtleer bei {ne}, "
              f"mit nichtkollinearer Komponente bei {nc}")


if __name__ == '__main__':
    main()
