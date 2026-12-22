#!/usr/bin/env python3
"""Paritaetsregel (Lemma 3 von Satz K) am Paarwort-Modell HL(q) von Fable.

Feste Schichtspalte s, Schichtwert lam != 0, Fixpunkt P = (g, 0) auf dem
Nullwort K.  Tangenten tau_u = x^lam_{g,u}.  Fuer das Paarwort
E = x^lam_{A,B} (A, B nicht in {g, s}) ist k = 2, also muss
t(E) = #{u : tau_u beruehrt E in der Schicht} gerade und <= 3 sein.
Gezaehlt wird die Verteilung von t ueber alle (s, lam, g, {A,B}).
"""
import sys
from collections import Counter
sys.path.insert(0, '../t4_struktur')
from mp_model import HL  # noqa: E402


def run(q):
    words = HL(q)
    n = q + 2
    dist = Counter()
    for s in range(n):
        for lam in range(1, q):
            # Woerter der Schicht: Wert lam an s  (Paare e ohne s)
            layer = {e: w for (e, l), w in words.items()
                     if s not in e and w[s] == lam}
            for g in range(n):
                if g == s:
                    continue
                tang = [layer[e] for e in layer if g in e]
                assert len(tang) == q
                for e, E in layer.items():
                    if g in e:
                        continue
                    t = 0
                    for tau in tang:
                        a = sum(1 for x in range(n) if x != s and
                                tau.get(x, 0) == E.get(x, 0))
                        t += a == 1
                    dist[t] += 1
    odd = sum(v for t, v in dist.items() if t % 2)
    big = sum(v for t, v in dist.items() if t > 3)
    print(f'HL({q}): Verteilung von t bei k=2: {dict(sorted(dist.items()))}; '
          f'ungerade {odd}, t>3: {big}')


if __name__ == '__main__':
    for q in (3, 7, 11, 19):
        run(q)
