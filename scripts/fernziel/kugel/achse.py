#!/usr/bin/env python3
"""Achsenschranke (Bericht §5) an Suchzeugen der vollen linearen Huelle messen.

Fuer S ⊆ L (Datei wie bei zaehle.py: Zeile 'S i1 i2 ...' mit gen.py-simplex-
Indizes) berechnet das Skript
  N2 (unabhaengig, ueber zaehle.zaehle),
  A_i = sum_{x in S} min(q-1, d_i(x)),  d_i(x) = sum_{j != i} (u_{F_ij(x)} - 1),
  die Schranke  N2 <= (1/2) sum_i A_i  (wird zugesichert),
  C' = max_i A_i / (q e).
Aufruf: achse.py q r datei [datei ...]
"""
import sys
from itertools import combinations

sys.path.insert(0, __file__.rsplit('/', 1)[0])
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402
from zaehle import lies, zaehle  # noqa: E402


def main():
    q, r = int(sys.argv[1]), int(sys.argv[2])
    K = Koerper(q)
    for datei in sys.argv[3:]:
        S = lies(datei, K, r)
        if not S:
            continue
        res = zaehle(K, r, S)
        if res['unbedeckt'] or res['e'] <= 0:
            continue
        bel = {}
        key = {}
        for y in S:
            for i, j in combinations(range(r), 2):
                k = (i, j) + tuple(y[t] for t in range(r) if t not in (i, j))
                key[(y, i, j)] = k
                bel[k] = bel.get(k, 0) + 1
        A = []
        for i in range(r):
            a = 0
            for y in S:
                d = sum(bel[key[(y, min(i, j), max(i, j))]] - 1 for j in range(r) if j != i)
                a += min(q - 1, d)
            A.append(a)
        assert 2 * res['N2'] <= sum(A), (datei, res['N2'], A)
        e = res['e']
        print(f"{datei.rsplit('/', 1)[-1]} e={e} N2/e={res['N2'] / e:.3f} "
              f"Achsenschranke/e={sum(A) / 2 / e:.3f} C'={max(A) / (q * e):.3f}")


if __name__ == '__main__':
    main()
