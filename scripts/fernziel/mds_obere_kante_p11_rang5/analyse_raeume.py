"""Strukturanalyse der Kandidatenraeume aus rang5.c (Zeilen "RAUM k i1 i2 ...").

Fuer jeden Raum: Zahl der Permutationsrichtungen, Stabilisator in der Stellengruppe
S_11 (mit Wertaffinitaeten), Bahnen der Paare (X, z) und kleinster Rang einer
Teilmenge, die die Ankerforderungen ausloest.  Nur Standardbibliothek.
"""
import sys
from itertools import permutations
from collections import Counter

p = 11
INV = [0] + [pow(i, -1, p) for i in range(1, p)]
PERMS = [(0, 1) + t for t in permutations(range(2, p))]


def normperm(v):
    c0 = v[0]
    v = [(a - c0) % p for a in v]
    s = INV[v[1]]
    return tuple(a * s % p for a in v)


CODE = {v: i for i, v in enumerate(PERMS)}


def orbit_min(y):
    """kleinster Code in der Paarbahn von (id, y) (Formel aus Astra §4, eigene Umsetzung)."""
    yi = [0] * p
    for i, a in enumerate(y):
        yi[a] = i
    best = None
    for g in (y, yi):
        for s in range(1, p):
            for t in range(p):
                d = INV[(g[(s + t) % p] - g[t]) % p]
                c = CODE[tuple((g[(s * i + t) % p] - g[t]) * d % p for i in range(p))]
                if best is None or c < best:
                    best = c
    return best


def min_nonorth_type(S):
    """kleinste Bahn (als Code) eines nichtorthogonalen Paares in S."""
    best = None
    cache = {}
    for i in range(len(S)):
        for j in range(i + 1, len(S)):
            u, v = S[i], S[j]
            if sum(a * b for a, b in zip(u, v)) % p == 0:
                continue
            w = [0] * p
            for t in range(p):
                w[u[t]] = v[t]
            w = normperm(w)
            if w not in cache:
                cache[w] = orbit_min(w)
            c = cache[w]
            if best is None or c < best:
                best = c
    return best


def stabilizer(S):
    """Stellenpermutationen pi (bis auf Wertaffinitaet) mit S o pi = S."""
    Sset = set(S)
    found = set()
    for w in S:
        for c in range(1, p):
            for d in range(p):
                pi = tuple((c * w[i] + d) % p for i in range(p))
                if pi in found:
                    continue
                ok = True
                for z in S:
                    if normperm([z[pi[i]] for i in range(p)]) not in Sset:
                        ok = False
                        break
                if ok:
                    found.add(pi)
    return found


def main():
    m = 0
    for path in sys.argv[1:]:
        with open(path, encoding='ascii') as fh:
            for line in fh:
                parts = line.split()
                if not parts or parts[0] != 'RAUM':
                    continue
                m += 1
                k = int(parts[1])
                S = [PERMS[int(x)] for x in parts[2:]]
                st = stabilizer(S)
                # Stabilisator als Stellenpermutationen; Ordnung und Fixpunktstruktur
                cyc = Counter()
                for pi in st:
                    seen, lens = set(), []
                    for i in range(p):
                        if i in seen:
                            continue
                        j, ln = i, 0
                        while j not in seen:
                            seen.add(j)
                            j = pi[j]
                            ln += 1
                        lens.append(ln)
                    cyc[tuple(sorted(lens, reverse=True))] += 1
                mt = min_nonorth_type(S)
                print(f'Raum {m} (Anker {k}): kleinster nichtorthogonaler Paartyp unter allen Permutationen des Raums:'
                      f' Bahnvertreter-Code {mt}; Anker (X, y) hat Code {CODE[S[1]]}')
                affine = sum(1 for pi in st if all((pi[i] - pi[0]) % p == (i * (pi[1] - pi[0])) % p for i in range(p)))
                print(f'Raum {m} (Anker {k}): {len(S)} Permutationsrichtungen; Stabilisator in S_11: Ordnung {len(st)},'
                      f' davon affin {affine}; Zyklentypen {dict(sorted(cyc.items()))}')
    print(f'Analysierte Raeume: {m}')


if __name__ == '__main__':
    main()
