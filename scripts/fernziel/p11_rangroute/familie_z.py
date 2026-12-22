#!/usr/bin/env python3
"""Familie Z(p): zyklenfreie Zylindernetze mit k = (p-1)/2 Klassen und vielen Relationen.

Punkte: (tau, s) mit tau in F_p und s in S, S = {(u,0): u in Q u {0}} u {(0,w): w in e*Q} in F_p^2,
Q = Quadrate != 0, e = 1 fuer p = 3 mod 4 und e = Nichtquadrat fuer p = 1 mod 4
(so bestimmt S genau die Richtungen 0, unendlich und die Nichtquadrat-Steigungen ... siehe Bericht).
Klassen: tau + lambda_g(s) mit lambda_g(u,w) = g*u + w/g fuer g in G, G = Untergruppe der Quadrate.
Der Kern von lambda_g - lambda_h hat Steigung gh (ein Quadrat); S bestimmt nur 0, unendlich und Nichtquadrate.

Geprueft wird roh: Netz, kein zyklisches Tripel (Rangtest und Gruppentest), Rang, Relationen je Teilnetz,
und die Identitaeten aus netz.invariants.
"""
import sys
from math import comb
import netz as N


def family(p, G=None):
    Q = sorted({x * x % p for x in range(1, p)})
    nq = next(x for x in range(2, p) if x not in Q)
    e = 1 if p % 4 == 3 else nq
    S = [(0, 0)] + [(u, 0) for u in Q] + [(0, e * u % p) for u in Q]
    assert len(set(S)) == p
    G = G or Q
    pts = [(t, s) for t in range(p) for s in S]
    cls = []
    for g in G:
        gi = pow(g, -1, p)
        cls.append([(t + g * u + gi * w) % p for t, (u, w) in pts])
    return cls, S


def hilbert_conic(k):
    """Relationen, die allein aus der Lage der k Punkte lambda_g auf einem Kegelschnitt folgen:
    Grad e traegt max(0, k - (2e+1)) bei."""
    return sum(max(0, k - (2 * e + 1)) for e in range(1, k))


def main(primes):
    print("p | k | Netz | zyklische Tripel | Rang d | v | floor((k-2)^2/4) | frei | R | R+ | Identitaeten")
    for p in primes:
        cls, S = family(p)
        k = len(cls)
        ok = N.is_net(cls, p)
        cyc = N.cyclic_triples(cls, p)
        cyc2 = [T for T in __import__('itertools').combinations(range(k), 3) if N.is_cyclic_square(N.sub(cls, T), p)]
        assert cyc == cyc2
        inv = N.invariants(cls, p)
        ident = inv['iso'] and inv['rank_MMt'] == inv['rank_MMt_soll'] and inv['dimq'] == inv['dimq_soll'] and inv['disc_ok']
        print(f"{p} | {k} | {'ja' if ok else 'NEIN'} | {len(cyc)} von {comb(k,3)} | {inv['d']} | {inv['v']} | "
              f"{hilbert_conic(k)} | {k*(p-1)+1} | {N.bound_R(p,k)} | {N.bound_Rplus(p,k)} | {'OK' if ident else 'FEHLER'}")
        if p <= 19:
            prof = N.support_profile(cls, p)
            print("   v_T nach Groesse |T|:", prof)


if __name__ == "__main__":
    main([int(a) for a in sys.argv[1:]] or [7, 11, 13, 17, 19, 23])
