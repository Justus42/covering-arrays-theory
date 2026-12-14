#!/usr/bin/env python3
"""Schreibt ein Sternmodell S(C) als Punktliste (Zeugenformat der vc-Suche,
pruefbar mit ../vc_suche/pruefe_vc.py; q prim).

Aufruf: zeuge.py q n vc datei  a1 b1 ... ar br  --  x1 y1 ... xt yt
        (P = Punkte (a_i, b_i); Segmente Delta*(x_s, y_s), Delta vom Index n)
        zeuge.py hyperoval q0 datei        (Modell aus Satz H; Elemente von
        F_q als Zahlen, Addition = XOR der Binaerziffern)
"""
import sys

from koerper import Koerper
import ebene
import stern

if sys.argv[1] == "hyperoval":
    import hyperoval
    q0, datei = int(sys.argv[2]), sys.argv[3]
    K, E, U, C, P = hyperoval.bau(q0)
    q, r = K.q, len(P)
    assert all(K.add[a][b] == a ^ b for a in range(q) for b in range(q))
    S = sorted(ebene.hebe(K, P, C))
    e = len(S) - q ** (r - 2)
    vc = (q0 * q0 - 3) * q ** (r - 3)
    with open(datei, "w") as f:
        f.write(f"# q={q} r={r} |S|={len(S)} e={e} vc={vc} methode=hyperoval q0={q0}\n")
        for y in S:
            f.write(" ".join(map(str, y)) + "\n")
    print(f"{datei}: q={q} r={r} |S|={len(S)} e={e} behauptetes vc={vc}")
    sys.exit(0)

q, n, vc, datei = int(sys.argv[1]), int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
rest = sys.argv[5:]
k = rest.index("--")
zp = [int(a) for a in rest[:k]]
zw = [int(a) for a in rest[k + 1:]]
P = list(zip(zp[0::2], zp[1::2]))
W = list(zip(zw[0::2], zw[1::2]))
K = Koerper(q)
r = len(P)
C = stern.modell(K, n, W)
S = sorted(ebene.hebe(K, P, C))
e = len(S) - q ** (r - 2)
with open(datei, "w") as f:
    f.write(f"# q={q} r={r} |S|={len(S)} e={e} vc={vc} methode=stern n={n} "
            f"P={P} W={W}\n")
    for y in S:
        f.write(" ".join(map(str, y)) + "\n")
print(f"{datei}: q={q} r={r} |S|={len(S)} e={e} behauptetes vc={vc}")
