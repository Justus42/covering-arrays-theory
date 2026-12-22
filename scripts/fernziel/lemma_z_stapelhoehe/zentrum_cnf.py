"""Zentrumslemma als kleine CNF (Relaxation der Laeufe *-A2-*).

Nur ein Wuerfel [q]^3 mit s = (0,0,0): geradeneinfach im Wuerfel, Grenzprofil
mit s als Streuner (wie (W) in ball_cnf.py, Groesse h = (q+1)/2), und t_w <= 2,
wobei nur die drei Wuerfelachsen gezaehlt werden (untere Schranke fuer t_w).
Jede Belegung eines *-A2-*-Laufs (T = 2) ergibt eingeschraenkt auf den Wuerfel
{0,1,2} eine Belegung dieser CNF. Unerfuellbarkeit hier gibt daher k = 0 in der
Lesart A2 fuer jedes k und die ganze Kugel.
Aufruf: python3 zentrum_cnf.py q  (DIMACS auf stdout)
"""
import sys
from itertools import product

sys.dont_write_bytecode = True
from ball_cnf import CNF  # noqa: E402


def main():
    q = int(sys.argv[1])
    h = (q + 1) // 2
    f = CNF()
    pts = list(product(range(q), repeat=3))
    var = {p: f.new() for p in pts}
    f.add([var[(0, 0, 0)]])
    for i in range(3):
        for p in pts:
            if p[i] == 0:
                f.amo([var[p[:i] + (v,) + p[i + 1:]] for v in range(q)])
    for w in pts:
        nb = [var[w[:i] + (v,) + w[i + 1:]] for i in range(3) for v in range(q) if v != w[i]]
        r = f.totalizer(nb, 3)
        f.add([-r[2]])
    for c in range(3):
        for p in pts:
            if p[c] == 0 and p != (0, 0, 0):
                f.add([-var[p]])
        ys = [f.new() for _ in range(1, q)]
        f.add(ys)
        f.amo(ys)
        for v, y in zip(range(1, q), ys):
            P = [var[p] for p in pts if p[c] == v]
            r = f.totalizer(P, h + 1)
            f.add([r[0]])
            f.add([y, -r[1]])
            f.add([-y, r[h - 1]])
            f.add([-y, -r[h]])
    print(f"c zentrum q={q}")
    print(f"p cnf {f.nv} {len(f.cl)}")
    for c in f.cl:
        print(" ".join(map(str, c)) + " 0")


if __name__ == "__main__":
    main()
