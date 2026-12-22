"""Test der Symmetriebrechung (--sb, --sb3, --sbcol) an einem Zeugen, unabhaengig von r4_cnf.py.

Nimmt eine Zeugendatei, fuehrt die im Bericht (§2) beschriebene Normierung aus
(Spalten 3..n-1 nach K_c absteigend sortieren; dann Werte in Spalte c nach key_c sortieren)
und schreibt die normierte Belegung als Fix-Datei (alle Punkte der Kugel). Dass r4_cnf.py mit
denselben Optionen und dieser Fix-Datei erfuellbar ist, prueft run_all.sh.
Aufruf: python3 sb_test.py q zeuge.txt (sb|sb3|sb3col) > fix
"""
import sys
from itertools import combinations, product

q, zf, mode = int(sys.argv[1]), sys.argv[2], sys.argv[3]
n, R = q + 2, 4
S = {tuple(int(ch) for ch in l.strip()) for l in open(zf) if l.strip()}


def K(S, c):
    us = [u for u in product(range(q), repeat=3) if 1 <= sum(1 for t in u if t) <= 2]
    return tuple(int(any(p[:3] == u and p[c] != 0 and all(p[e] == 0 for e in range(3, n) if e != c)
                         for p in S)) for u in us)


if mode == "sb3col":
    order = sorted(range(3, n), key=lambda c: K(S, c), reverse=True)
    perm = list(range(3)) + order            # neue Spalte j = alte Spalte perm[j]
    S = {tuple(p[perm[j]] for j in range(n)) for p in S}
    ks = [K(S, c) for c in range(3, n)]
    assert all(a >= b for a, b in zip(ks, ks[1:]))
cols = range(1, n) if mode == "sb" else range(3, n)
for c in cols:
    e = 2 if c == 1 else 1
    def key(v):
        ts = [p[0] for p in S if p[c] == v and all(p[j] == 0 for j in range(n) if j not in (0, c, e))]
        return min(ts) if ts else q
    vals = sorted(range(1, q), key=key)      # neuer Wert i+1 = alter Wert vals[i]
    m = {0: 0}
    for i, v in enumerate(vals):
        m[v] = i + 1
    S = {p[:c] + (m[p[c]],) + p[c + 1:] for p in S}
for k in range(R + 1):
    for supp in combinations(range(n), k):
        for vals in product(range(1, q), repeat=k):
            p = [0] * n
            for c, v in zip(supp, vals):
                p[c] = v
            print(("+" if tuple(p) in S else "-") + "".join(map(str, p)))
