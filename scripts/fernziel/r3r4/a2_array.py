#!/usr/bin/env python3
"""Ende-zu-Ende-Kontrolle A2: kleinste Farbklasse einer Gruppenfaerbung als Array auf [q]^n ausschreiben.

Faerbung von [q]^n: c(b) = H * g_{b_1} * ... * g_{b_n} mit g_0 = 1 (Symbol 0 = leer).
Jede Farbklasse trifft jede Koordinaten-2-Flaeche, ist also ein CA(n-2, n, q) (Bericht §A2.1).
Aufruf: a2_array.py gruppe.json n ausgabe.txt   -> schreibt die kleinste Klasse, druckt Groesse und SHA-256
"""
import hashlib
import itertools
import json
import sys


def main():
    d = json.load(open(sys.argv[1]))
    n_cols, out = int(sys.argv[2]), sys.argv[3]
    m, one = d["mult"], d["one"]
    S = [one] + d["S"]
    H = d.get("H", [one])
    q = len(S)
    cos = {}
    cid = {}
    for g in range(d["n"]):
        key = frozenset(m[h][g] for h in H)
        cid[g] = cos.setdefault(key, len(cos))
    classes = {}
    for b in itertools.product(range(q), repeat=n_cols):
        g = one
        for x in b:
            g = m[g][S[x]]
        classes.setdefault(cid[g], []).append(b)
    c, rows = min(classes.items(), key=lambda kv: (len(kv[1]), kv[0]))
    text = "".join(" ".join(map(str, r)) + "\n" for r in rows)
    with open(out, "w") as f:
        f.write(text)
    print("%s n=%d q=%d Farben=%d kleinste Klasse %d Zeilen (Farbe %d), sha256 %s" % (
        d["name"], n_cols, q, len(classes), len(rows), c, hashlib.sha256(text.encode()).hexdigest()))


if __name__ == "__main__":
    main()
