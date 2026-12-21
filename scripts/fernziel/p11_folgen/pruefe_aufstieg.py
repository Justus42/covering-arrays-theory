#!/usr/bin/env python3
"""Unabhaengige Pruefung der von aufstieg.c ausgegebenen Codes (p = 7).

Fuer jede Loesung: Code = N (Netz 'des', Spalte 0 = 0) + 294 ausgegebene Woerter.
Geprueft wird ohne Rueckgriff auf aufstieg.c:
  1. |C| = 343, jede 3-Spaltenprojektion bijektiv (OA Staerke 3, Index 1).
  2. Linearitaet: Es gibt eine Bijektion s auf Spalte 0 mit s(0) = 0, so dass
     C in den Koordinaten (s(c0), c1, ..., c4) ein affiner Unterraum von F_7^5 ist.
     (Spalten 1..4 sind durch N bereits linear normiert; Lemma S/Satz 1 aus
     R4_MDS_PRIM_FABLE.md wird nicht benutzt, die Pruefung ist direkt:
     Schicht c0 = a ist N + v_a mit v_a in F_7^4, und a -> v_a ist injektiv
     auf eine Gerade z * v.)
  3. Alle Zweierschnitt-Tripel (eine Spalte fest, 4 frei, 4 Tripel) sind zu Z_7 isotop.
Aufruf: python3 pruefe_aufstieg.py loesungen_des.txt
"""
import itertools
import sys

P = 7
sys.path.insert(0, __import__("os").path.dirname(__file__))
from folgen import is_group_isotopic, is_latin  # noqa: E402


def dec(code):
    w = []
    for _ in range(5):
        w.append(code % P)
        code //= P
    return tuple(reversed(w))


def net_des():
    return [(0, x, y, (y - x) % P, (y - 2 * x) % P) for x in range(P) for y in range(P)]


def main(path):
    N = net_des()
    Nset = {w[1:] for w in N}
    n_ok = 0
    for line in open(path):
        if not line.startswith("L"):
            continue
        C = N + [dec(int(t)) for t in line.split()[1:]]
        assert len(C) == P ** 3 == len(set(C))
        for T in itertools.combinations(range(5), 3):
            assert len({tuple(w[i] for i in T) for w in C}) == P ** 3
        # Linearitaet
        v = {}
        for a in range(1, P):
            layer = {w[1:] for w in C if w[0] == a}
            assert len(layer) == P * P
            cands = []
            for base in layer:
                shift = tuple((base[i] - 0) % P for i in range(4))
                # N enthaelt (0,0,0,0); Kandidat v = base - (0,0,0,0), dann pruefen
                if {tuple((u[i] + shift[i]) % P for i in range(4)) for u in Nset} == layer:
                    cands.append(shift)
            assert cands, "Schicht ist kein Translat von N"
            v[a] = cands  # alle Verschiebungen (bis auf Richtungen von N)
        # Richtungsraum von N: D = {(x, y, y-x, y-2x)}; Quotient F_7^4 / D hat Dimension 2.
        # Bild von v_a im Quotienten: Koordinaten (c3 - c2 + c1, c4 - c2 + 2 c1)
        q = {a: {((s[2] - s[1] + s[0]) % P, (s[3] - s[1] + 2 * s[0]) % P) for s in v[a]} for a in v}
        assert all(len(q[a]) == 1 for a in q)
        pts = {a: next(iter(q[a])) for a in q}
        # Die 6 Bilder plus 0 muessen genau eine Gerade durch 0 bilden: {z * e : z in F_7}
        e = pts[1]
        line_pts = {((z * e[0]) % P, (z * e[1]) % P) for z in range(P)}
        assert set(pts.values()) | {(0, 0)} == line_pts and len(set(pts.values())) == P - 1
        # Zweierschnitt-Tripel
        nzyk = 0
        for fix in range(5):
            free = [i for i in range(5) if i != fix]
            for val in range(P):
                ws = [w for w in C if w[fix] == val]
                for a, b, c in itertools.combinations(free, 3):
                    L = [[None] * P for _ in range(P)]
                    for w in ws:
                        L[w[a]][w[b]] = w[c]
                    assert is_latin(L)
                    nzyk += is_group_isotopic(L)
        assert nzyk == 5 * P * 4
        n_ok += 1
    print(f"{path}: {n_ok} Codes; je Code OA(343;3,5,7), linear (Schichten = Translate von N "
          f"auf einer Geraden), alle {5 * P * 4} Zweierschnitt-Tripel zu Z_7 isotop")


if __name__ == "__main__":
    main(sys.argv[1])
