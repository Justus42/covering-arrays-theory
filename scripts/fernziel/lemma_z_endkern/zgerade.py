#!/usr/bin/env python3
"""Lemma Z, Endkern (Opus): Kontrolle des Eingangs von Lemma G.

Behauptung (Lemma X, Nr. 426, und Tangentenfassung, Nr. 431 Drei-Strahl-Beweis):
ist K keine Menge mit p-1 kollinearen Punkten (und nicht kollinear), so traegt
jede Gerade hoechstens (p-1)/2 Punkte von Z(K). Geprueft an allen Binomen
x^k + c x^j und an fest gesaeten Zufallsgraphen; Gegenprobe Typ 'p-1 kollinear
plus eine'. Exakt; Zufall nur zur Auswahl der Testfaelle (Seed fest).
"""
import random
from analyse import points, lines_with


def zset(f, p, P):
    K = [(1, x, f[x]) for x in range(p)]
    sec = lines_with(K, p, 2)
    M0 = max(len(Q) for Q in sec.values())
    Ks = set(K)
    Z = [z for z in P if z not in Ks and not any((l[0] * z[0] + l[1] * z[1] + l[2] * z[2]) % p == 0 for l in sec)]
    return Z, M0


def maxline(Z, p):
    L = lines_with(Z, p, 2)
    return max((len(Q) for Q in L.values()), default=len(Z))


def main():
    rnd = random.Random(20261229)
    for p in (11, 13, 17, 19):
        P = points(p)
        n = viol = 0
        worst = 0
        cases = []
        for k in range(2, p):
            for j in range(1, k):
                for c in range(p):
                    cases.append([(pow(x, k, p) + c * pow(x, j, p)) % p for x in range(p)])
        for _ in range(300):
            cases.append([rnd.randrange(p) for _ in range(p)])
        for f in cases:
            Z, M0 = zset(f, p, P)
            if M0 >= p - 1 or len(Z) < 2:
                continue
            n += 1
            m = maxline(Z, p)
            worst = max(worst, m)
            if m > (p - 1) // 2:
                viol += 1
        g = [0] * p
        g[0] = 1  # p-1 Punkte auf y = 0, einer daneben
        Zg, M0g = zset(g, p, P)
        print(f"p={p}: {n} K (M0 <= p-2, |Z| >= 2), max |Z ∩ Gerade| = {worst} <= (p-1)/2 = {(p-1)//2}: "
              f"{'ja' if viol == 0 else 'NEIN'}; Gegenprobe p-1 kollinear plus eine: M0 = {M0g}, "
              f"max |Z ∩ Gerade| = {maxline(Zg, p)}")


if __name__ == '__main__':
    main()
