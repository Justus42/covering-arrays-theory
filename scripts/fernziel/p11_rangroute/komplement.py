#!/usr/bin/env python3
"""Komplement-Identitaet d(N) - d(N') = (k - k') p / 2 an Teilnetzen von AG(2, p), samt der Bausteine.

Fuer zufaellige Klassenmengen K von AG(2, p) (2 <= |K| <= p-1) und ihr Komplement K':
  rang(M M^T) = 2 d - k p                         (Lemma G, an beiden Netzen)
  M M^T + M' M'^T = J mod p                       (je zwei Punkte liegen auf genau einer Geraden)
  d - d' = (k - k') p / 2
Ausserdem k = p: d = (p^2 + p)/2.
"""
import random
import numpy as np
import netz as N


def main():
    rnd = random.Random(20261222)
    for p in (7, 11, 13):
        allc = ['inf'] + list(range(p))
        n = 0
        for k in range(2, p):
            for _ in range(3):
                K = rnd.sample(allc, k)
                Kc = [c for c in allc if c not in K]
                A, B = N.ag_net(p, K), N.ag_net(p, Kc)
                MA, MB = N.inc(A, p), N.inc(B, p)
                dA, dB = N.rank(MA, p), N.rank(MB, p)
                assert N.rank((MA @ MA.T) % p, p) == 2 * dA - k * p
                assert N.rank((MB @ MB.T) % p, p) == 2 * dB - (p + 1 - k) * p
                assert not np.any((MA @ MA.T + MB @ MB.T - 1) % p)
                assert 2 * (dA - dB) == (2 * k - p - 1) * p
                n += 1
        full = N.ag_net(p, allc[:p])
        assert N.net_rank(full, p) == (p * p + p) // 2
        print(f"p = {p}: {n} Klassenmengen, Komplement-Identitaet und Bausteine OK; p-Netz: Rang {(p*p+p)//2}")


if __name__ == "__main__":
    main()
