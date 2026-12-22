#!/usr/bin/env python3
"""Kegelstruktur eines (5, p^3, 3)-Codes mit Translation +1 (Gewicht 5).

D = C / <1> als Teilmenge von F_p^4 (Koordinaten c_i - c_0). Gesucht: Spitze d0 in D mit D - d0 unter allen
Skalaren abgeschlossen. Dann ist C eine Vereinigung von p+1 Ebenen <1, v_k> + c0 durch eine Gerade, und die
Richtungen v_k bilden eine (p+1)-Menge S in PG(3, p). Ausgegeben: S, Kollinearitaeten, Koplanaritaeten,
Lage zu den zehn Kanten E_l E_m des Rahmens (E_i = Bild von e_i), und ob S eine verdrehte Kubik ist
(Bahn eines Punktes unter einer Untergruppe PGL(2,p) ist hier nicht geprueft; Kennzeichen: Bogen, keine
vier Punkte in einer Ebene).
Aufruf: kegel.py CODE p
"""
import itertools
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "p11_tripelzwang"))
from familie import rank  # noqa: E402


def norm(v, p):
    k = next(i for i in range(len(v)) if v[i] % p)
    inv = pow(v[k], p - 2, p)
    return tuple(x * inv % p for x in v)


def main():
    path, p = sys.argv[1], int(sys.argv[2])
    code = [tuple(map(int, l.split())) for l in open(path)]
    D = {tuple((x - c[0]) % p for x in c[1:]) for c in code}
    apexes = []
    for d0 in sorted(D):
        E = {tuple((a - b) % p for a, b in zip(d, d0)) for d in D}
        if all(tuple(m * x % p for x in e) in E for e in E for m in range(2, p)):
            apexes.append(d0)
    print(f"{os.path.basename(path)}: |D| = {len(D)}, Spitzen (D - d0 skalar abgeschlossen): {len(apexes)}")
    if not apexes:
        return
    d0 = apexes[0]
    S = sorted({norm(tuple((a - b) % p for a, b in zip(d, d0)), p) for d in D if d != d0})
    print(f"  Spitze {d0}, Richtungen |S| = {len(S)}: {S}")
    col = sum(1 for Q in itertools.combinations(S, 3) if rank([list(q) for q in Q], p) < 3)
    cop = sum(1 for Q in itertools.combinations(S, 4) if rank([list(q) for q in Q], p) < 4)
    print(f"  kollineare Tripel {col}, koplanare Quadrupel {cop} (Bogen: beide 0)")
    # Rahmen: e_0 -> (-1,-1,-1,-1) (da e_0 = 1 - e_1 - ... - e_4), e_i -> Einheitsvektor
    E = [tuple([p - 1] * 4)] + [tuple(1 if j == i else 0 for j in range(4)) for i in range(4)]
    bad = 0
    for (l, m) in itertools.combinations(range(5), 2):
        for P in S:
            if rank([list(E[l]), list(E[m]), list(P)], p) < 3:
                bad += 1
        for P, Q in itertools.combinations(S, 2):
            if rank([list(E[l]), list(E[m]), list(P), list(Q)], p) < 4:
                bad += 1
    print(f"  Punkte/Sekanten, die eine Rahmenkante treffen: {bad} (MDS verlangt 0)")


if __name__ == "__main__":
    main()
