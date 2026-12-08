#!/usr/bin/env python3
"""Zeugenfilter C7 Stufe 1 (Auftrag IDEEN-FERN, 08.12.2026): Translationsstabilisator {v : A + v = A} eines Arrays A in Z_q^n
(und fuer q = 4 zusaetzlich in (Z_2^2)^n, Addition = XOR). Ist er trivial, so ist A keine Vereinigung von Nebenklassen
einer Untergruppe in dieser Symbolbenennung (die Benennung der Symbole je Spalte ist frei; geprueft wird nur die gegebene).
Aufruf: python3 scripts/fernziel/fern/stabilisator.py NAME:q:DATEI ...
"""
import gzip
import sys


def main():
    for arg in sys.argv[1:]:
        name, q, path = arg.split(":")
        q = int(q)
        op = gzip.open if path.endswith(".gz") else open
        rows = [tuple(int(x) for x in ln.split()) for ln in op(path, "rt") if ln.strip()]
        A = set(rows)
        a0 = rows[0]
        res = []
        for label, add, sub in [("Z_%d" % q, lambda x, y: (x + y) % q, lambda x, y: (x - y) % q)] + (
                [("Z_2^2 (XOR)", lambda x, y: x ^ y, lambda x, y: x ^ y)] if q == 4 else []):
            stab = 0
            for b in rows:
                v = tuple(sub(x, y) for x, y in zip(b, a0))
                if all(tuple(add(x, y) for x, y in zip(a, v)) in A for a in rows):
                    stab += 1
            res.append("%s: |Stab|=%d" % (label, stab))
        print("%s: N=%d | %s" % (name, len(rows), " | ".join(res)), flush=True)


if __name__ == "__main__":
    main()
