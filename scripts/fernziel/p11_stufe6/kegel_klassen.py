#!/usr/bin/env python3
"""Ordnet die zyklenfreien Cliquen aus kegel_suche.c zu: Kegelcode bauen, MDS und zyklische Tripel roh pruefen
(familie.brute), Netze je Wort (aufstieg.c) der Punktierungen auf 5 Spalten als Invariante ausgeben.
Aufruf: kegel_klassen.py p n AUSGABE_VON_kegel_suche
"""
import collections
import os
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.join(HERE, "..", "p11_tripelzwang"))
import auswertung as A  # noqa: E402
from familie import brute  # noqa: E402


def main():
    p, n, path = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
    D = n - 1
    pts = []
    for c in range(1, p ** D):
        v, x = [], c
        for _ in range(D):
            v.append(x % p)
            x //= p
        v = v[::-1]
        if v[next(i for i in range(D) if v[i])] == 1:
            pts.append(tuple(v))
    stat = collections.Counter()
    for line in open(path):
        if not line.startswith("K"):
            continue
        S = [pts[int(x)] for x in line.split()[2:]]
        C = sorted({tuple([mu] + [(lam * x + mu) % p for x in v]) for v in S for lam in range(p) for mu in range(p)})
        mds, cyc, tot = brute(C, p, 3)
        inv = set()
        for drop in itertools_combinations(range(n), n - 5):
            c5 = sorted(tuple(x for i, x in enumerate(c) if i not in drop) for c in C)
            with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False) as f:
                f.write("".join(" ".join(map(str, c)) + "\n" for c in c5))
            dist, _ = A.nets_per_word(c5, p, f.name)
            os.unlink(f.name)
            inv.add(tuple(sorted(dist.items())))
        stat[(mds, cyc, tot, tuple(sorted(inv)))] += 1
    for (mds, cyc, tot, inv), m in sorted(stat.items()):
        print(f"{m} Clique(n): MDS {mds}, zyklische Tripel {cyc}/{tot}, Netze je Wort der 5-Spalten-Punktierungen {list(inv)}")


def itertools_combinations(it, r):
    import itertools
    return itertools.combinations(it, r)


if __name__ == "__main__":
    main()
