#!/usr/bin/env python3
"""Erweiterung der zyklenfreien Netze vom Translationstyp bei p = 11 um eine beliebige weitere Klasse.

Fuer jedes zyklenfreie y-Netz (k = 4: 132 normierte, k = 5: 44 normierte; translation.py) werden alle
Transversalen (p Punkte, die jede Gerade jeder Klasse genau einmal treffen) und alle Zerlegungen der p^2 Punkte
in p disjunkte Transversalen bestimmt. Jede Zerlegung ist eine weitere Parallelklasse; es wird NICHT verlangt,
dass sie unter y -> y+1 invariant ist. Ausgabe: Zahl der Transversalen, Zahl der Erweiterungen, und je
Erweiterung die Zahl der zyklischen Tripel des groesseren Netzes.
Aufruf: erweiterung.py [4|5] [max. Netze]
"""
import itertools, sys, time
from collections import Counter
import netz as N
import translation as T

p = 11


def transversals(cls):
    k = len(cls)
    by0 = [[] for _ in range(p)]
    for P in range(p * p):
        by0[cls[0][P]].append(P)
    out = []
    used = [0] * k

    def rec(a, mask):
        if a == p:
            out.append(mask); return
        for P in by0[a]:
            if any(used[j] >> cls[j][P] & 1 for j in range(1, k)):
                continue
            for j in range(1, k):
                used[j] |= 1 << cls[j][P]
            rec(a + 1, mask | 1 << P)
            for j in range(1, k):
                used[j] &= ~(1 << cls[j][P])
    rec(0, 0)
    return out


def partitions(trs, limit_nodes=5_000_000):
    """Alle Zerlegungen von {0..p^2-1} in p Transversalen (Algorithmus X, Bitmasken)."""
    full = (1 << (p * p)) - 1
    bypt = [[] for _ in range(p * p)]
    for t in trs:
        m = t
        while m:
            b = m & -m
            bypt[b.bit_length() - 1].append(t)
            m ^= b
    sols = []
    nodes = [0]

    def rec(usedmask, chosen):
        nodes[0] += 1
        if nodes[0] > limit_nodes:
            raise RuntimeError("Knotenlimit")
        if usedmask == full:
            sols.append(tuple(chosen)); return
        # Punkt mit den wenigsten passenden Transversalen
        best, bestc = None, None
        m = full & ~usedmask
        while m:
            b = m & -m
            P = b.bit_length() - 1
            c = [t for t in bypt[P] if not t & usedmask]
            if best is None or len(c) < len(bestc):
                best, bestc = P, c
                if len(c) <= 1:
                    break
            m ^= b
        for t in bestc:
            chosen.append(t)
            rec(usedmask | t, chosen)
            chosen.pop()
    rec(0, [])
    return sols, nodes[0]


def main(k, maxn):
    orth = T.orthomorphisms(p)
    zero = tuple([0] * p); ident = tuple(range(p))
    import numpy as np
    A = np.array(orth, dtype=np.int16)
    idx = {f: i for i, f in enumerate(orth)}
    adj = [set() for _ in orth]
    for i in range(len(orth)):
        D = (A[i + 1:] - A[i]) % p
        good = np.nonzero((np.sort(D, axis=1) == np.arange(p)).all(axis=1))[0]
        for j in good:
            adj[i].add(i + 1 + int(j)); adj[i + 1 + int(j)].add(i)
    r = k - 2
    cl = [(i,) for i in range(len(orth))]
    for _ in range(r - 1):
        cl = [c + (j,) for c in cl for j in set.intersection(*(adj[i] for i in c)) if j > c[-1]]
    nets = []
    for c in cl:
        F = [zero, ident] + [orth[i] for i in c]
        if not any(T.collinear(F[a], F[b], F[d], p) for a, b, d in itertools.combinations(range(len(F)), 3)):
            nets.append(F)
    print(f"k = {k}: {len(nets)} zyklenfreie y-Netze (normiert)")
    tally = Counter()
    t0 = time.time()
    for n, F in enumerate(nets[:maxn]):
        cls = T.net_from(F, p)
        trs = transversals(cls)
        try:
            sols, nodes = partitions(trs)
        except RuntimeError:
            tally[(len(trs), 'Knotenlimit')] += 1
            continue
        res = []
        for s in sols:
            new = [0] * (p * p)
            for lab, t in enumerate(s):
                for P in range(p * p):
                    if t >> P & 1:
                        new[P] = lab
            big = cls + [new]
            assert N.is_net(big, p)
            res.append(len(N.cyclic_triples(big, p)))
        tally[(len(trs), len(sols), tuple(sorted(res)))] += 1
    for key, cnt in sorted(tally.items(), key=str):
        print(f"  {cnt} Netze: Transversalen {key[0]}, Erweiterungen {key[1]}" +
              (f", zyklische Tripel je Erweiterung {list(key[2])}" if len(key) > 2 else ""))
    print(f"  [{time.time() - t0:.0f} s]", file=sys.stderr)


if __name__ == "__main__":
    k = int(sys.argv[1]) if len(sys.argv) > 1 else 5
    maxn = int(sys.argv[2]) if len(sys.argv) > 2 else 10 ** 9
    main(k, maxn)
