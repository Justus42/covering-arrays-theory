#!/usr/bin/env python3
"""Zweites Programm fuer die p = 7-Aufzaehlung, an einer Stichprobe.

Zaehlt in Python (eigene Aufzaehlung der reduzierten Quadrate in derselben Reihenfolge wie p7_netze.c,
eigene Transversalen- und Zerlegungssuche, Rang ueber netz.py, Zyklizitaet ueber den Gruppentest statt ueber
den Rang) das Histogramm (zyklische Tripel, v) der 4-Netze zu den ersten LIMIT reduzierten Quadraten und
vergleicht es mit der Ausgabe von `p7_netze LIMIT`.
Zusaetzlich: das zyklische Quadrat Z_7 hat 133 Transversalen (bekannt) und die Zahl seiner Zerlegungen.
Aufruf: p7_probe.py LIMIT < Ausgabe von p7_netze LIMIT
"""
import itertools, sys
from collections import Counter
import netz as N

p = 7


def reduced_squares(limit):
    L = [[None] * p for _ in range(p)]
    for i in range(p):
        L[0][i] = i; L[i][0] = i
    count = [0]

    def rec(r, c):
        if count[0] >= limit:
            return
        if r == p:
            count[0] += 1
            yield [row[:] for row in L]
            return
        nr, nc = (r, c + 1) if c + 1 < p else (r + 1, 1)
        for s in range(p):
            if any(L[r][j] == s for j in range(c)) or any(L[i][c] == s for i in range(r)):
                continue
            L[r][c] = s
            yield from rec(nr, nc)
            L[r][c] = None
    yield from rec(1, 1)


def transversals(cls):
    k = len(cls)
    out = []

    def rec(a, mask, used):
        if a == p:
            out.append(mask); return
        for P in range(a * p, a * p + p):          # Klasse 0 ist die Zeile
            if any(used[j] >> cls[j][P] & 1 for j in range(1, k)):
                continue
            rec(a + 1, mask | 1 << P, [0] + [used[j] | 1 << cls[j][P] for j in range(1, k)])
    rec(0, 0, [0] * k)
    return out


def partitions(trs):
    full = (1 << (p * p)) - 1
    sols = []

    def rec(used, chosen):
        if used == full:
            sols.append(tuple(chosen)); return
        low = (~used & full) & -(~used & full)
        for t in trs:
            if t & low and not t & used:
                rec(used | t, chosen + [t])
    rec(0, [])
    return sols


def nets_of(L):
    rows = [r for r in range(p) for c in range(p)]
    cols = [c for r in range(p) for c in range(p)]
    sym = [L[r][c] for r in range(p) for c in range(p)]
    base = [rows, cols, sym]
    for s in partitions(transversals(base)):
        m = [0] * (p * p)
        for lab, t in enumerate(s):
            for P in range(p * p):
                if t >> P & 1:
                    m[P] = lab
        yield base + [m]


def main(limit):
    hist = Counter()
    for L in reduced_squares(limit):
        for cls in nets_of(L):
            cyc = sum(N.is_cyclic_square(N.sub(cls, T), p) for T in itertools.combinations(range(4), 3))
            hist[(cyc, N.v0(cls, p))] += 1
    want = Counter()
    for line in sys.stdin:
        if line.startswith("4-Netz |"):
            _, c, v, n = [t.strip() for t in line.split("|")]
            want[(int(c), int(v))] = int(n)
    print(f"Stichprobe: erste {limit} reduzierte Quadrate; Python {dict(sorted(hist.items()))}; C {dict(sorted(want.items()))}; "
          f"{'gleich' if hist == want else 'VERSCHIEDEN'}")
    assert hist == want
    Z = [[(r + c) % p for c in range(p)] for r in range(p)]
    base = [[r for r in range(p) for c in range(p)], [c for r in range(p) for c in range(p)], [Z[r][c] for r in range(p) for c in range(p)]]
    trs = transversals(base)
    print(f"Z_7: Transversalen {len(trs)} (bekannt: 133), Zerlegungen in 7 Transversalen {len(partitions(trs))}")
    assert len(trs) == 133


if __name__ == "__main__":
    main(int(sys.argv[1]))
