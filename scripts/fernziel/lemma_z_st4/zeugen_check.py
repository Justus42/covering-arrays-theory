#!/usr/bin/env python3
"""Prueft Zeugen ohne SAT/CP-Loeser (nur Abzaehlen, networkx fuer M_W).

  zeugen_check.py fern q datei liste    W-Schicht? delta, M_W; enthaelt W eine Transversale
                                        (alle Translate x + T0, T0 aus liste = alle Transversalen durch 0)?
  zeugen_check.py phantom q datei P     reines Phantom? |W cap K| = 1 + |P cap K| fuer alle Nebenklassen, W cap P leer
                                        (P kommagetrennt)
  zeugen_check.py transversale q datei  Transversale (delta = 0)? additiv? groesster Schnitt mit einer
                                        affinen Transversal-Ebene
  zeugen_check.py partiell q datei      partielle Transversale? groesster Schnitt mit einer affinen
                                        Transversal-Ebene a + L (L aus ebenen.py); liegt I in einer?
"""
import sys
import geom, ebenen


def translate(G, T0, x):
    A, pts, idx = G['A'], G['pts'], G['idx']
    px = pts[x]
    return frozenset(idx[tuple(A[a][b] for a, b in zip(pts[t], px))] for t in T0)


def planes(G):
    q = G['q']
    res, A, M = ebenen.linear_transversals(q)
    return [ebenen.span_indices(q, A, M, l1, l2) for l1, l2 in res]


def lies(fn):
    return [int(z) for line in open(fn) for z in line.split()]


def main():
    mode, q, fn = sys.argv[1], int(sys.argv[2]), sys.argv[3]
    G = geom.setup(q, 4); n = q ** 4
    X = lies(fn); Xs = set(X)
    assert len(Xs) == len(X), "Doppelte Punkte"
    if mode == 'fern':
        exc = geom.check_layer(G, Xs)
        assert exc is not None, "keine W-Schicht"
        assert len(set(exc)) == 1
        M, _ = geom.w_matching(G, Xs)
        T0s = [frozenset(int(z) for z in line.split()) for line in open(sys.argv[4]) if line.strip()]
        enth = 0; best = 0
        for T0 in T0s:
            for x in range(n):
                T = translate(G, T0, x)
                k = len(T & Xs); best = max(best, k)
                if k == len(T): enth += 1
        print(f"{fn}: W-Schicht, |W|={len(Xs)}, delta={exc[0]}, M_W={M}; "
              f"Transversalen (durch 0: {len(T0s)}) in W enthalten: {enth}; max |T cap W| = {best}")
    elif mode == 'phantom':
        P = [int(z) for z in sys.argv[4].split(',')]
        assert not (Xs & set(P)), "W trifft P"
        for cs in G['coset']:
            cnt = [1] * G['ncos']
            for p in P: cnt[cs[p]] += 1
            for w in Xs: cnt[cs[w]] -= 1
            assert all(c == 0 for c in cnt), "Belegung != 1 + |P cap K|"
        M, _ = geom.w_matching(G, Xs)
        print(f"{fn}: reines Phantom mit P={P}, |W|={len(Xs)}, M_W={M}")
    elif mode == 'transversale':
        exc = geom.check_layer(G, Xs)
        assert exc is not None and set(exc) == {0}, "keine Transversale"
        A_, pts, idx = G['A'], G['pts'], G['idx']
        add = all(idx[tuple(A_[x][y] for x, y in zip(pts[a], pts[b]))] in Xs for a in Xs for b in Xs)
        best = max(len(translate(G, L, x) & Xs) for L in planes(G) for x in range(n))
        print(f"{fn}: Transversale, |T|={len(Xs)}, additiv: {add}; max |T cap (a+L)| = {best}")
    elif mode == 'partiell':
        for cs in G['coset']:
            seen = set()
            for w in Xs:
                assert cs[w] not in seen, "keine partielle Transversale"; seen.add(cs[w])
        best = 0; enth = 0
        for L in planes(G):
            for x in range(n):
                k = len(translate(G, L, x) & Xs); best = max(best, k)
                if k == len(Xs): enth += 1
        print(f"{fn}: partielle Transversale, |I|={len(Xs)}; in affiner Ebene enthalten: {enth}; "
              f"max |I cap (a+L)| = {best}; Satz V: <= {(q*q + 3*q - 4)//2}")


if __name__ == "__main__":
    main()
