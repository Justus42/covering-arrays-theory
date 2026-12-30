"""Satz 1 (Reduktion auf Korang 4), Kontrolle mit Standardbibliothek.

Korang 4: Normkurve u_t = (1,t,t^2,t^3) in F_p^4, Transversale T4 = a + L
(L Ebene mit L cap <u_i,u_j> = 0), Achsenstern W4 = (T4 \\ {r}) cup {r + u_t}.
Hebung: v_t = (u_t, t^4) (Rang 5), W5 = W4 x F_p.  Geprueft: T4/W4/W5 sind
W-Schichten (Blockierung, Geradeneinfachheit), delta5 = p * delta4,
M(W5) = p * M(W4) (Bluetenalgorithmus), also tau(W5) >= p * M(W4).
Zusaetzlich direkt auf T (nur p = 5): Lambda4^{-1}(W4) = Lambda5^{-1}(W5).
"""
import itertools
import random
import geo
from matching import max_matching


def ebene_transversal(g4, rng):
    p = g4.p
    while True:
        b = [tuple(rng.randrange(p) for _ in range(4)) for _ in range(2)]
        if geo.rang(b, p) < 2:
            continue
        if all(geo.rang(b + [g4.cols[i], g4.cols[j]], p) == 4 for i, j in g4.paare):
            return b


def spann(b, p):
    return [tuple((s * x + t * y) % p for x, y in zip(*b)) for s in range(p) for t in range(p)]


def main():
    rng = random.Random(20261230)
    for p in (5, 7):
        g4 = geo.Geo(p, r=4)
        g5 = geo.Geo(p, r=5)
        b = ebene_transversal(g4, rng)
        L = spann(b, p)
        a = (1, 2, 0, 3)
        T4 = [geo.enc(tuple((x + y) % p for x, y in zip(l, a)), p) for l in L]
        r = T4[0]
        W4 = [w for w in T4 if w != r] + [g4.add(r, g4.vielfach(t, 1)) for t in range(p)]
        for name, W in (('T4', T4), ('W4 Achsenstern', W4)):
            bl, ein, d, sig = g4.pruefe(W)
            E = g4.konflikte(W)
            M = max_matching(len(W), E) if E else 0
            print('p=%d %s: blockiert=%s einfach=%s delta4=%d Summe_e=%s M=%d' % (p, name, bl, ein, d, sorted(sig), M))
        # Hebung
        W5 = [geo.enc(g4.pts[w] + (s,), p) for w in W4 for s in range(p)]
        bl, ein, d, sig = g5.pruefe(W5)
        E5 = g5.konflikte(W5)
        M5 = max_matching(len(W5), E5)
        E4 = g4.konflikte(W4)
        M4 = max_matching(len(W4), E4)
        print('p=%d W5 = W4 x F_p: blockiert=%s einfach=%s delta5=%d (= p*delta4: %s) M(W5)=%d p*M(W4)=%d'
              % (p, bl, ein, d, d == p * (len(W4) - p * p), M5, p * M4))
        if p == 5:
            # T direkt: x in F_5^5 (Spaltenzahl q = 5)
            S4, S5 = set(W4), set(W5)
            n4 = n5 = gleich = 0
            for x in itertools.product(range(p), repeat=p):
                y4 = tuple(sum(x[t] * g4.cols[t][k] for t in range(p)) % p for k in range(4))
                y5 = tuple(sum(x[t] * g5.cols[t][k] for t in range(p)) % p for k in range(5))
                i4 = geo.enc(y4, p) in S4
                i5 = geo.enc(y5, p) in S5
                n4 += i4
                n5 += i5
                gleich += (i4 == i5)
            print('p=5 T direkt: |Lambda4^-1(W4)|=%d |Lambda5^-1(W5)|=%d gleich auf allen %d Woertern: %s'
                  % (n4, n5, p ** p, gleich == p ** p))


if __name__ == '__main__':
    main()
