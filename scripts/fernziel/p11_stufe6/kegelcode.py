#!/usr/bin/env python3
"""Kegelcodes C(S) = { lam*(0, v) + mu*(1,...,1) : v in S, lam, mu in F_p } fuer eine (p+1)-Menge S von Richtungen
v in F_p^(n-1) (Koordinaten c_i - c_0). Schreibt die Codes A, B (n = 5) und A+ (n = 6) aus ihren Richtungsmengen
und prueft sie roh: MDS (Staerke 3, Index 1) und zyklische Tripel (familie.brute, Gruppentest).
Aufruf: kegelcode.py AUSGABEVERZ
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "p11_tripelzwang"))
from familie import brute  # noqa: E402

p = 11
# Richtungen aus kegel.py (Spitze nach 0 verschoben, erster Eintrag != 0 auf 1 normiert)
S_A = [(0, 1, 1, 2), (1, 0, 2, 1), (1, 1, 3, 3), (1, 2, 10, 7), (1, 3, 6, 4), (1, 4, 5, 2), (1, 5, 7, 0),
       (1, 6, 9, 5), (1, 7, 8, 6), (1, 8, 4, 9), (1, 9, 0, 8), (1, 10, 1, 10)]
# A+: sechste Spalte von A (einzige Zerlegung in 11 Netze, sechste.py), Symbole der neuen Spalte so benannt,
# dass mu*(1,...,1) das Symbol mu hat; das Ergebnis ist wieder ein Kegel (Richtungen in F_11^5).
S_AP = [(0, 1, 1, 2, 2), (1, 0, 2, 1, 2), (1, 1, 3, 3, 4), (1, 2, 10, 7, 5), (1, 3, 6, 4, 7), (1, 4, 5, 2, 6),
        (1, 5, 7, 0, 1), (1, 6, 9, 5, 8), (1, 7, 8, 6, 10), (1, 8, 4, 9, 3), (1, 9, 0, 8, 9), (1, 10, 1, 10, 0)]
S_B = [(0, 1, 7, 7), (1, 0, 1, 4), (1, 1, 8, 0), (1, 2, 4, 7), (1, 3, 0, 3), (1, 4, 3, 2), (1, 5, 6, 10),
       (1, 6, 7, 5), (1, 7, 2, 6), (1, 8, 10, 9), (1, 9, 9, 1), (1, 10, 5, 8)]


def cone(S, n):
    C = set()
    for v in S:
        for lam in range(p):
            for mu in range(p):
                C.add(tuple([mu] + [(lam * x + mu) % p for x in v]))
    return sorted(C)


def main():
    out = sys.argv[1]
    codes = {"kegel_A_11.txt": cone(S_A, 5), "kegel_B_11.txt": cone(S_B, 5),
             "kegel_A_plus_11.txt": cone(S_AP, 6)}
    for name, C in codes.items():
        with open(os.path.join(out, name), "w") as f:
            for c in C:
                f.write(" ".join(map(str, c)) + "\n")
        mds, cyc, tot = brute(C, p, 3)
        print(f"{name}: Woerter {len(C)}, MDS {mds}, zyklische Tripel {cyc}/{tot}")
    A = {c[:5] for c in codes["kegel_A_plus_11.txt"]}
    print("A+ ohne letzte Spalte = A:", A == set(codes["kegel_A_11.txt"]))


if __name__ == "__main__":
    main()
