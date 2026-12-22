#!/usr/bin/env python3
"""Bringt den Fuenfeck-Code (Fable, p11_tripelzwang/fuenfeck_11.txt) in die Normalform der Suche:
eine Translation u in U = {sum c = 0, A = B = 0} vom Gewicht 5 bzw. 4 wird durch Spaltenskalierung
(und Spaltentausch, Null nach Spalte 0) zu w = (1,1,1,1,1) bzw. (0,1,1,1,1). Ausgabe: Zeilen "L 0 r1 ... r121"
im Format von translation.c (fuer kanon.c), je Gewicht eine Datei.
Aufruf: fuenfeck_bezug.py AUSGABEPRAEFIX
"""
import itertools
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
p = 11


def main():
    pre = sys.argv[1]
    code = [tuple(map(int, l.split())) for l in open(os.path.join(HERE, "..", "p11_tripelzwang", "fuenfeck_11.txt"))]
    S = set(code)
    trans = [u for u in itertools.product(range(p), repeat=5) if any(u)
             and all(tuple((a + b) % p for a, b in zip(c, u)) in S for c in code[:40])]
    trans = [u for u in trans if all(tuple((a + b) % p for a, b in zip(c, u)) in S for c in code)]
    print(f"Fuenfeck-Code: woertliche Translationen ohne Null: {len(trans)}")
    for w in (5, 4):
        u = next(u for u in trans if sum(1 for x in u if x) == w)
        perm = list(range(5))
        if w == 4:
            z = u.index(0)
            perm = [z] + [i for i in range(5) if i != z]
        scale = [pow(u[i], p - 2, p) if u[i] else 1 for i in perm]
        new = sorted({tuple(c[perm[k]] * scale[k] % p for k in range(5)) for c in code})
        rows = set()
        for c in new:
            if w == 5:
                d = [(x - c[0]) % p for x in c]
                rows.add(((d[1] * p + d[2]) * p + d[3]) * p + d[4])
            else:
                d = [c[0]] + [(x - c[1]) % p for x in c[1:]]
                rows.add(((d[0] * p + d[2]) * p + d[3]) * p + d[4])
        assert len(rows) == p * p
        with open(f"{pre}_w{w}.txt", "w") as f:
            f.write("L 0 " + " ".join(map(str, sorted(rows))) + "\n")
        print(f"  Gewicht {w}: Translation {u}, Spalten {perm}, Datei {pre}_w{w}.txt")


if __name__ == "__main__":
    main()
