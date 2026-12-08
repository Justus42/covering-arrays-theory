#!/usr/bin/env python3
"""Unabhaengige Gegenprobe zu A2 (q = 7, M = 24) ohne GAP: SL(2,3) als 2x2-Matrizen ueber F_3.

1. Baut SL(2,3) direkt (Determinante 1), prueft |G| = 24.
2. Zaehlt alle S = {I} u {6 Elemente}, mit S b S = G fuer alle b in G (vollstaendig, C(23,6) Mengen).
3. Gibt eine Loesung explizit als Matrizen aus und prueft sie im Wortmodell bis k = 6
   (alle alpha, beta, gamma mit Gesamtlaenge <= 4) mit eigener Zaehlung.
Aufruf: python3 sl23_check.py
"""
import itertools

P = 3


def mul(A, B):
    return ((A[0] * B[0] + A[1] * B[2]) % P, (A[0] * B[1] + A[1] * B[3]) % P,
            (A[2] * B[0] + A[3] * B[2]) % P, (A[2] * B[1] + A[3] * B[3]) % P)


G = [m for m in itertools.product(range(P), repeat=4) if (m[0] * m[3] - m[1] * m[2]) % P == 1]
I = (1, 0, 0, 1)
assert len(G) == 24
idx = {g: i for i, g in enumerate(G)}
T = [[idx[mul(a, b)] for b in G] for a in G]
e = idx[I]
full = (1 << 24) - 1


def good(S):
    for b in range(24):
        m = 0
        for x in S:
            xb = T[x][b]
            for y in S:
                m |= 1 << T[xb][y]
        if m != full:
            return False
    return True


others = [i for i in range(24) if i != e]
sols = [S for S in ([e] + list(c) for c in itertools.combinations(others, 6)) if good(S)]
print("SL(2,3): |G| = %d; Mengen S (|S| = 7, 1 in S) mit S b S = G fuer alle b: %d von %d" % (len(G), len(sols), 100947))
S = sols[0]
print("Beispiel S (Matrizen (a b; c d) als a,b,c,d):", [G[i] for i in S])


def chi(w):
    g = e
    for x in w:
        g = T[g][S[x]]
    return g


q, k = 7, 6
ins = [()] + [(a,) for a in range(1, q)]
bad = nt = 0
for tot in range(k - 1):
    for la in range(tot + 1):
        for lb in range(tot - la + 1):
            lc = tot - la - lb
            for al in itertools.product(range(1, q), repeat=la):
                for be in itertools.product(range(1, q), repeat=lb):
                    for ga in itertools.product(range(1, q), repeat=lc):
                        nt += 1
                        if len({chi(al + x + be + y + ga) for x in ins for y in ins}) != 24:
                            bad += 1
print("Wortmodell q = 7, k = 6, M = 24: %d Tripel, %d verletzt -> %s" % (nt, bad, "OK" if bad == 0 else "FEHLER"))
print("Folgerung (Wortmodell K3, Richtung <=): p(7) >= 24, gamma(7) <= 49/24 - 1 = 25/24")
