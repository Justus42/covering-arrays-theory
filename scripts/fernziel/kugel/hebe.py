#!/usr/bin/env python3
"""Gegencheck Lemma Q fuer c >= 2: eine Menge C im Quotienten F_q^c (aus einer
sa.c-Ausgabe auf einer gen.py-quot-Instanz, oder zufaellig) in die volle
lineare Huelle heben und dort mit zaehle.py unabhaengig zaehlen.

Prueft:  S(C) = {y in L : sum_i y_i u_i in C} ist Ueberdeckung,
         e(S) = q^{r-1-c} (|C| - q^{c-1}),
         N_k(S) = q^{r-1-c} * #{(z, d) : |(z - dP) ∩ C| = k}   (k >= 1).
Aufrufe:
  hebe.py instanz.txt sa_ausgabe.txt     C = Zeile 'S ...' der sa-Ausgabe
  hebe.py instanz.txt zufall p seed      C = Zufallsteilmenge (Dichte p), zur
                                         Ueberdeckung aufgefuellt
Die Ebenen-Zaehlung hier liest nur Kopf, Bloecke und Kopien der Instanz.
"""
import ast
import random
import re
import sys
from collections import Counter
from itertools import product

sys.path.insert(0, __file__.rsplit('/', 1)[0])
sys.path.insert(0, __file__.rsplit('/', 2)[0] + '/packung')
from koerper import Koerper  # noqa: E402
from zaehle import zaehle  # noqa: E402


def lies_instanz(datei):
    zeilen = open(datei).read().split('\n')
    kopf = zeilen[0]
    m = re.search(r'q=(\d+) c=(\d+) r=(\d+) P=(\[.*?\]) ', kopf)
    q, c, r = int(m.group(1)), int(m.group(2)), int(m.group(3))
    P = ast.literal_eval(m.group(4))
    n, b0, r2, nb, nk = map(int, zeilen[1].split())
    bl = [list(map(int, z.split()[1:])) for z in zeilen[2:2 + nb]]
    ku = [list(map(int, z.split())) for z in zeilen[2 + nb:2 + nb + nk]]
    return q, c, r, P, n, b0, bl, ku


def main():
    q, c, r, P, n, b0, bl, ku = lies_instanz(sys.argv[1])
    if sys.argv[2] == 'zufall':
        p, seed = float(sys.argv[3]), int(sys.argv[4])
        rng = random.Random(seed)
        C = {i for i in range(n) if rng.random() < p}
        for B in bl:
            if not C.intersection(B):
                C.add(rng.choice(B))
    else:
        zeile = next(z for z in open(sys.argv[2]) if z.startswith('S '))
        C = set(map(int, zeile.split()[1:]))
    assert all(C.intersection(B) for B in bl), "C ist keine Ueberdeckung der Ebene"
    Nk_ebene = Counter(sum(1 for x in K_ if x in C) for K_ in ku)
    K = Koerper(q)
    pts = list(product(range(q), repeat=c))
    Cset = {pts[i] for i in C}
    S = []
    for y in product(range(q), repeat=r - 1):
        s = 0
        for v in y:
            s = K.add[s][v]
        yy = y + (K.neg[s],)
        w = [0] * c
        for i in range(r):
            for k in range(c):
                w[k] = K.add[w[k]][K.mul[yy[i]][P[i][k]]]
        if tuple(w) in Cset:
            S.append(yy)
    res = zaehle(K, r, S)
    f = q ** (r - 1 - c)
    ok = (res['unbedeckt'] == 0 and res['e'] == f * (len(C) - b0)
          and all(res['Nk'].get(k, 0) == f * v for k, v in Nk_ebene.items() if k >= 1))
    N2e = sum(v for k, v in Nk_ebene.items() if k >= 2)
    print(f"q={q} c={c} r={r} |C|={len(C)} m={len(C) - b0} N2(Ebene)={N2e} "
          f"N2/m={N2e / max(1, len(C) - b0):.4f}")
    print(f"Huelle: |S|={len(S)} e={res['e']} unbedeckt={res['unbedeckt']} N2={res['N2']} "
          f"N_k={res['Nk']}")
    print("UEBEREINSTIMMUNG" if ok else "ABWEICHUNG")


if __name__ == '__main__':
    main()
