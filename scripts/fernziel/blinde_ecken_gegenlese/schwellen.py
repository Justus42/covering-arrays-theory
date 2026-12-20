#!/usr/bin/env python3
"""Eigene Nachrechnung der analytischen Fallgrenzen und der drei Endrechnungen
(Gegenlese Nr. 277-280).  Nur Standardbibliothek, exakte Brueche.

Bezeichnungen je Wuerfel C (lochfrei, m = q + k Punkte):
  q=4: S = 5Z+10T-8r-20k,          2S = 35k-180+4r+5V1+5T          (I')
  q=5: S = 21Z+45T-35r-105k,       2S = 168k-1260+35r+21V1+27T     (I'_5)
  q=6: S = 28Z+63T-48r-168k,        S = 126k-1260+36r+14V1+21T     (I'_6)
Zielpreise:  q=4: B-4A+2S >= k;  q=5: I-4A+(3/5)S >= (19/3)k;  q=6: I-5A+(9/10)S >= (27/2)k.
"""
from fractions import Fraction as F
from math import comb, ceil

def parts(total, nparts, maxp=None):
    """positive Partitionen von total in genau nparts Teile, absteigend"""
    if maxp is None: maxp = total
    if nparts == 0:
        if total == 0: yield ()
        return
    for p in range(min(maxp, total - (nparts - 1)), 0, -1):
        for rest in parts(total - p, nparts - 1, p):
            yield (p,) + rest

def M(q, k):
    """Partitionsschranke fuer A: je Richtung hoechstens sum_s min((q-s)^2, q+k-s)
    ueber gute Ebenen (2<=s<=q-1); drei Richtungen."""
    best = 0
    for P in parts(q + k, q):
        best = max(best, sum(min((q - s) ** 2, q + k - s) for s in P if 2 <= s <= q - 1))
    return 3 * best

# S = c0(k) + cV*V1 + (nichtneg. Rest);  A <= V1 <= (S - c0)/cV
C0 = {4: lambda k: F(35 * k - 180, 2), 5: lambda k: F(168 * k - 1260, 2), 6: lambda k: F(126 * k - 1260)}
CV = {4: F(5, 2), 5: F(21, 2), 6: F(14)}
LAM = {4: F(2), 5: F(3, 5), 6: F(9, 10)}
CK = {4: F(1), 5: F(19, 3), 6: F(27, 2)}
QA = {4: 4, 5: 4, 6: 5}   # Faktor vor A (q=4: B-4A, sonst I-(q-1)A)

def proves_a(q, k, S, lam=None):
    lam = LAM[q] if lam is None else lam
    # I>=0 (bzw. B>=A>=0 fuer q=4: B-4A >= -3A >= -3M), A<=M(k)
    fa = 3 if q == 4 else QA[q]
    return lam * S - fa * M(q, k) >= CK[q] * k

def proves_b(q, k, S, lam=None):
    lam = LAM[q] if lam is None else lam
    # B-4A >= -3A bzw. I-(q-1)A >= -(q-1)A,  A <= (S-c0)/cV  (nur wenn S >= c0, sonst V1-Bound trivial)
    fa = 3 if q == 4 else QA[q]
    return lam * S - fa * (S - C0[q](k)) / CV[q] >= CK[q] * k

def largest_open_S(q, k, lam=None, Smax=5000):
    """groesstes S >= 0, bei dem weder (a) noch (b) den Preis beweist (None: keins)"""
    last = None
    lo = max(0, int(C0[q](k)) if C0[q](k) == int(C0[q](k)) else int(C0[q](k)) + 1)  # S >= c0(k) nach (I')
    for S in range(lo, Smax):
        if not proves_a(q, k, S, lam) and not proves_b(q, k, S, lam):
            last = S
    return last

def main():
    print("== Partitionsschranke M(k) und groesstes offenes S je k ==")
    for q, ks in ((4, range(1, 9)), (5, range(1, 12)), (6, range(1, 14))):
        for k in ks:
            ob = largest_open_S(q, k)
            print(f"q={q} k={k:2d} M(k)={M(q,k):3d} offen bis S={ob}")
    print("q=6 Multiplikator 3/5 fuer k=2,3:", [(k, M(6, k), largest_open_S(6, k, F(3, 5))) for k in (2, 3)])
    print("q=6 k=1: (a) mit S>=168:", proves_a(6, 1, 168))
    # k=9 bei q=6 ueber die alte Reserve: S>=327
    print("q=6 k=9: (b) bei S=327:", proves_b(6, 9, 327), " erste durch (b) bewiesene S:",
          min(S for S in range(0, 2000) if proves_b(6, 9, S)))
    # Direkte Faelle grosser k (nur c0-Term):
    for q, k0 in ((4, 6), (5, 9), (6, 12)):
        fa = 3 if q == 4 else QA[q]
        # q=4: B-4A+2S >= -3A + 2S >= 2*c0 + (2*cV-3)V1 >= 2c0 ; q=5,6: lam*cV >= q-1 noetig
        assert LAM[q] * CV[q] >= fa, (q, LAM[q] * CV[q])
        ok = all(LAM[q] * C0[q](k) >= CK[q] * k for k in range(k0, 400))
        bad = [k for k in range(1, k0) if LAM[q] * C0[q](k) >= CK[q] * k]
        print(f"q={q}: ab k={k0} direkt: {ok};  kleinere k, die schon direkt gingen: {bad}")
    print()
    print("== Globale Endrechnungen ==")
    # q: (n, D, E, K): Bilanz D*d - E >= H0 + Stot/K ;  Summe k = C(n,3) d
    data = {4: (6, 21, 768, 20), 5: (7, 41, 12500, 105), 6: (8, 71, 233280, 168)}
    base = {4: 256, 5: 3125, 6: 46656}
    for q, (n, D, E, K) in data.items():
        # Kapazitaet je isoliertem Punkt: q=4 (ohne Dedup): q*C(n,2); q=5,6 (Dedup): C(n,3)
        cap = q * comb(n, 2) if q == 4 else comb(n, 3)
        mu = max(F(cap), LAM[q] * K)
        # CK*C(n,3)*d <= cap*H0 + lam*Stot <= mu*(D d - E)
        lhs = CK[q] * comb(n, 3)
        dmin = ceil(mu * E / (mu * D - lhs))
        # exakt: kleinstes d mit lhs*d <= mu*(D d - E)
        d = 0
        while not (lhs * d <= mu * (D * d - E)): d += 1
        assert d == dmin
        print(f"q={q}: Kapazitaet {cap}, lam*K={LAM[q]*K}, mu={mu}, (c*C(n,3))={lhs} -> d>={d}, N>={base[q]+d};"
              f"  d-1 widerspricht: {not (lhs*(d-1) <= mu*(D*(d-1)-E))}")
    # Zwischenstufen ohne Dedup (q=5: B-5A+S >= 19/3 k, Kapazitaet 105; q=6: B-6A+S >= 27/2 k, Kapazitaet 168)
    for q, cap, lam, c in ((5, 105, F(1), F(19, 3)), (6, 168, F(1), F(27, 2))):
        n, D, E, K = data[q]
        mu = max(F(cap), lam * K); lhs = c * comb(n, 3)
        d = 0
        while not (lhs * d <= mu * (D * d - E)): d += 1
        print(f"Zwischenstufe q={q}: d>={d}, N>={base[q]+d}")
    # Vergleich ohne Blindpreis (Kq)
    for q, (n, D, E, K) in data.items():
        print(f"(Kq) q={q}: d>={ceil(F(E, D))}, N>={base[q]+ceil(F(E, D))}")

if __name__ == "__main__":
    main()
