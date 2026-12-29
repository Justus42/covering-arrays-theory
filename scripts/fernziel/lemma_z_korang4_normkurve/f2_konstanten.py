"""F2: Bedingungen (C0), (C1), (C2) aus Satz B exakt (Fraction) pruefen.

Aufruf: python3 f2_konstanten.py pmax
  (a) fuer jede Primzahl 11 <= p <= pmax und jedes delta0 <= sqrt(p)/2, beide |D|-Werte der Normkurve
      (Ebene ohne Spalte: C(p,2); Ebene mit einer Spalte: C(p-1,2) + 1): alle drei Bedingungen;
  (b) fuer p = 7, 13, 19, 31, 37, 43: groesstes delta0, fuer das (C0)-(C2) noch gelten.
Bedingungen (S = p^2 + d0, X = d (p^2 - 1) d0^2, T = S (p^3 - S), Q* = ((p-1) d0 S + X)/p):
  (C0) T > X;  (C1) d0 + X/(p S) < d;  (C2) Den = S - Q*/S - 2p > 0 und Q*/Den < d.
"""
import sys
from fractions import Fraction as Fr
from math import comb, isqrt


def primes(n):
    s = [True] * (n + 1)
    s[0] = s[1] = False
    for i in range(2, isqrt(n) + 1):
        if s[i]:
            s[i * i::i] = [False] * len(s[i * i::i])
    return [i for i in range(n + 1) if s[i]]


def cond(p, d0, d):
    S = p * p + d0
    X = d * (p * p - 1) * d0 * d0
    T = S * (p ** 3 - S)
    c0 = T > X
    c1 = Fr(d0) + Fr(X, p * S) < d
    Q = Fr((p - 1) * d0 * S + X, p)
    Den = S - Q / S - 2 * p
    c2 = Den > 0 and Q / Den < d
    return c0, c1, c2


def main():
    pmax = int(sys.argv[1])
    bad = 0
    n = 0
    for p in primes(pmax):
        if p < 11:
            continue
        for d in (comb(p, 2), comb(p - 1, 2) + 1):
            d0 = 0
            while 4 * d0 * d0 <= p:
                n += 1
                if not all(cond(p, d0, d)):
                    bad += 1
                    print("verletzt: p=%d d0=%d |D|=%d" % (p, d0, d))
                d0 += 1
    print("(a) 11 <= p <= %d, delta0 <= sqrt(p)/2: %d Faelle, %d verletzt" % (pmax, n, bad))
    for p in (7, 13, 19, 31, 37, 43):
        out = []
        for d in (comb(p, 2), comb(p - 1, 2) + 1):
            d0 = 0
            while all(cond(p, d0 + 1, d)):
                d0 += 1
            out.append("|D|=%d: delta0 <= %d" % (d, d0))
        print("(b) p=%d: %s (sqrt(p)/2 = %.2f)" % (p, "; ".join(out), p ** 0.5 / 2))


if __name__ == "__main__":
    main()
