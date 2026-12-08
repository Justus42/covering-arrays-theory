#!/usr/bin/env python3
"""FASER-KOORD: baut aus einem Zeugen (q-Mengen Gamma_1..Gamma_n in G = Z_m1 x ... mit paarweise voller Summenmenge)
die kleinste Faser {x in [q]^n : Summe gamma_i(x_i) = h} als Array (Zeilen = Woerter). Auftrag IDEEN-FERN, 08.12.2026.
Aufruf: python3 scripts/fernziel/fern/faser_array.py q "m1,m2,..." "a,b,c;d,e,f;..." AUSGABE
(Elemente in der Kodierung von faser_koord.c: gemischte Basis, erste Komponente niedrigste Stelle.)
"""
import itertools
import sys


def main():
    q = int(sys.argv[1])
    mods = [int(x) for x in sys.argv[2].split(",")]
    sets = [[int(x) for x in part.split(",")] for part in sys.argv[3].split(";")]
    n = len(sets)
    M = 1
    for m in mods:
        M *= m

    def add(a, b):
        r, mult = 0, 1
        for m in mods:
            r += ((a % m + b % m) % m) * mult
            mult *= m
            a //= m
            b //= m
        return r
    for i, j in itertools.combinations(range(n), 2):
        assert len({add(a, b) for a in sets[i] for b in sets[j]}) == M, "Summenmenge nicht voll: %d,%d" % (i, j)
    fib = {}
    for w in itertools.product(range(q), repeat=n):
        g = 0
        for i, x in enumerate(w):
            g = add(g, sets[i][x])
        fib.setdefault(g, []).append(w)
    assert len(fib) == M
    h = min(fib, key=lambda g: (len(fib[g]), g))
    with open(sys.argv[4], "w") as f:
        for w in fib[h]:
            f.write(" ".join(map(str, w)) + "\n")
    print("q=%d n=%d |G|=%d Fasergroessen min=%d max=%d; geschrieben: %d Zeilen (Faser h=%d); q^n/|G|=%.1f" % (
        q, n, M, len(fib[h]), max(len(v) for v in fib.values()), len(fib[h]), h, q**n / M))


if __name__ == "__main__":
    main()
