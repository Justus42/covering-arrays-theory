#!/usr/bin/env python3
"""Satz M' (Bericht R3_TQ_KUGEL_OPUS.md §2.3) in der Ebene nachzaehlen.

Fuer g1, g2: [r] -> F_q (Paar injektiv, Bild nicht kollinear) und
C = {x1 = 0} ∪ {x2 = 1} zaehlt das Skript #{(z, d) : |(z - dP) ∩ C| >= 2}/(q-1)
direkt ueber alle Kopien (Primzahl q, Arithmetik mod q) und vergleicht mit
q^2 - p1 p2 - s1 p2 - p1 s2 - t.  Aufruf: satz_m_strich.py anzahl seed
(Zufallsfaelle) -- dazu die festen Faelle 'fast perfekte Matchings' fuer ungerade r.
"""
import random
import sys
from collections import Counter


def direkt(q, g1, g2):
    r = len(g1)
    n = 0
    for z1 in range(q):
        for z2 in range(q):
            for d in range(1, q):
                k = sum(1 for i in range(r)
                        if (z1 - d * g1[i]) % q == 0 or (z2 - d * g2[i]) % q == 1)
                n += k >= 2
    return n // (q - 1), n % (q - 1)


def formel(q, g1, g2):
    c1, c2 = Counter(g1), Counter(g2)
    p1, p2 = q - len(c1), q - len(c2)
    s1 = sum(1 for v in c1.values() if v == 1)
    s2 = sum(1 for v in c2.values() if v == 1)
    t = sum(1 for i in range(len(g1)) if c1[g1[i]] == 1 and c2[g2[i]] == 1)
    return q * q - p1 * p2 - s1 * p2 - p1 * s2 - t


def zulaessig(q, g1, g2):
    pts = list(zip(g1, g2))
    if len(set(pts)) < len(pts):
        return False
    (a, b) = pts[0]
    return any(((x - a) * (pts[1][1] - b) - (y - b) * (pts[1][0] - a)) % q for x, y in pts)


def main():
    anzahl, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    faelle = []
    for q, r in [(5, 5), (7, 5), (7, 7), (11, 7), (13, 9)]:
        g1 = [i // 2 for i in range(r)]                 # {0,1},{2,3},...,{r-1}
        g2 = [((i + 1) // 2) % q for i in range(r)]     # {0},{1,2},{3,4},...
        faelle.append((q, g1, g2, 'fast perfekt'))
    while len(faelle) < 5 + anzahl:
        q = rng.choice([5, 7, 11, 13])
        r = rng.randint(3, 8)
        g1 = [rng.randrange(q) for _ in range(r)]
        g2 = [rng.randrange(q) for _ in range(r)]
        if zulaessig(q, g1, g2):
            faelle.append((q, g1, g2, 'zufall'))
    ok = 0
    for q, g1, g2, art in faelle:
        d, rest = direkt(q, g1, g2)
        f = formel(q, g1, g2)
        r = len(g1)
        extra = f"  (r-1)q-(r-1)^2/4+1={(r - 1) * q - (r - 1) ** 2 / 4 + 1}" if art != 'zufall' else ""
        print(f"q={q} r={r} {art} g1={g1} g2={g2} direkt={d} rest={rest} formel={f}{extra}")
        ok += (d == f and rest == 0)
    print(f"{ok}/{len(faelle)} uebereinstimmend")


if __name__ == '__main__':
    main()
