"""Zeuge -> Fix-Datei fuer r4_cnf.py --fix (alle Punkte der Kugel vom Radius R als +wort/-wort).

Aufruf: python3 zeuge_fix.py q zeuge.txt [--perm 0,6,4,5,1,2,3] [--radius 4]
--perm: Spaltenumbenennung, neue Spalte j = alte Spalte perm[j] (Symmetrie des Problems ohne Liste).
"""
import argparse
from itertools import combinations, product

ap = argparse.ArgumentParser()
ap.add_argument("q", type=int)
ap.add_argument("zeuge")
ap.add_argument("--perm", default=None)
ap.add_argument("--radius", type=int, default=4)
a = ap.parse_args()
q, n = a.q, a.q + 2
perm = [int(t) for t in a.perm.split(",")] if a.perm else list(range(n))
assert sorted(perm) == list(range(n))
S = set()
for line in open(a.zeuge):
    w = line.strip()
    if w:
        S.add("".join(w[perm[j]] for j in range(n)))
for k in range(a.radius + 1):
    for supp in combinations(range(n), k):
        for vals in product(range(1, q), repeat=k):
            p = [0] * n
            for c, v in zip(supp, vals):
                p[c] = v
            w = "".join(map(str, p))
            print(("+" if w in S else "-") + w)
