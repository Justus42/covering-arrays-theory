#!/usr/bin/env python3
"""Satz E (Bericht §4) an Zufallsinstanzen der Ebene pruefen (q Primzahl).

Fuer zufaellige P (r Punkte, nicht kollinear) und zufaellige minimale
Ueberdeckungen C (Zufallsmenge, aufgefuellt, dann gierig ausgeduennt, dann t
Zusatzpunkte) wird geprueft:
  Identitaet  sum_{(z,d)} C(k,2) = sum_d mu_d E_d,
  (a) falls mu <= 1:  N2/m <= min{(q+m)(q+m-1)/m, C(r,2)(m+1)},
  (b) falls m <= q:   N2/m <= q*Lambda3 + 2*sqrt(2)*q*sqrt(rho*G2),
  Regime (ii) (Ebene): N2 <= (r-1)(q-1)|C|.
Aufruf: pruefe_e.py anzahl seed
"""
import math
import random
import sys
from collections import Counter
from itertools import combinations


def richtung(q, v):
    a, b = v[0] % q, v[1] % q
    if a:
        inv = pow(a, q - 2, q)
        return (1, b * inv % q)
    return (0, 1)


def geraden(q, d):
    """alle Geraden mit Richtung d als Punktlisten"""
    gesehen, out = set(), []
    for x in range(q):
        for y in range(q):
            if (x, y) in gesehen:
                continue
            g = [((x + t * d[0]) % q, (y + t * d[1]) % q) for t in range(q)]
            gesehen.update(g)
            out.append(g)
    return out


def main():
    anzahl, seed = int(sys.argv[1]), int(sys.argv[2])
    rng = random.Random(seed)
    ok = 0
    for fall in range(anzahl):
        q = rng.choice([5, 7, 11, 13])
        r = rng.randint(3, min(8, q))
        while True:
            P = rng.sample([(x, y) for x in range(q) for y in range(q)], r)
            if len({richtung(q, (b[0] - P[0][0], b[1] - P[0][1])) for b in P[1:]}) > 1:
                break
        D = Counter(richtung(q, (P[i][0] - P[j][0], P[i][1] - P[j][1]))
                    for i, j in combinations(range(r), 2))
        G = {d: geraden(q, d) for d in D}
        C = {(x, y) for x in range(q) for y in range(q) if rng.random() < 0.3}
        for d in D:
            for g in G[d]:
                if not C.intersection(g):
                    C.add(rng.choice(g))
        for x in sorted(C, key=lambda _: rng.random()):
            C.discard(x)
            if any(not C.intersection(g) for d in D for g in G[d]):
                C.add(x)
        alle = [(x, y) for x in range(q) for y in range(q)]
        for x in rng.sample([p for p in alle if p not in C], rng.randint(0, q)):
            C.add(x)
        m = len(C) - q
        # Kopien
        N2 = sum2 = 0
        for z in alle:
            for dl in range(1, q):
                k = sum(1 for u in P if ((z[0] - dl * u[0]) % q, (z[1] - dl * u[1]) % q) in C)
                N2 += k >= 2
                sum2 += k * (k - 1) // 2
        E = {d: sum(len(C.intersection(g)) * (len(C.intersection(g)) - 1) for g in G[d]) for d in D}
        ident = sum2 == sum(D[d] * E[d] for d in D)
        # P-Geraden
        lin = {}
        for i, j in combinations(range(r), 2):
            d = richtung(q, (P[i][0] - P[j][0], P[i][1] - P[j][1]))
            # Normalform der Geraden: Richtung + Invariante
            inv = (d[1] * P[i][0] - d[0] * P[i][1]) % q
            lin.setdefault((d, inv), set()).update((i, j))
        L3 = sum(len(v) for v in lin.values() if len(v) >= 3)
        zw = Counter(d for (d, _), v in lin.items() if len(v) == 2)
        G2, rho = sum(zw.values()), max(zw.values(), default=0)
        tests = [ident, N2 <= (r - 1) * (q - 1) * len(C)]
        if m > 0 and max(D.values()) == 1:
            tests.append(N2 / m <= min((q + m) * (q + m - 1) / m, r * (r - 1) / 2 * (m + 1)) + 1e-9)
        if 0 < m <= q:
            tests.append(N2 / m <= q * L3 + 2 * math.sqrt(2) * q * math.sqrt(rho * G2) + 1e-9)
        good = all(tests)
        ok += good
        print(f"q={q} r={r} m={m} N2/m={N2 / max(m, 1):.2f} L3={L3} G2={G2} rho={rho} "
              f"mu_max={max(D.values())} Tests={len(tests)} {'OK' if good else 'FEHLER'}")
    print(f"{ok}/{anzahl} OK")


if __name__ == '__main__':
    main()
