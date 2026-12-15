#!/usr/bin/env python3
"""Gegenbeispiel zu Vermutung P in der Form von Dreieck §5 (4-Flach).

L = {y in F_q^4 : sum y = 0},  S0 = {y in L : sum g_i y_i = 0} mit paarweise
verschiedenen g_i (Transversale, MDS),  F = Flaeche vom Typ {0,1} durch 0,
S = S0 ∪ (u0 Punkte von F, darunter 0).  Gezaehlt direkt an der Definition:
Ueberdeckung, e, je Typ Ueberschuss und u-Verteilung, schwere Komplementflaechen.
Aufruf: p_gegen.py q u0
"""
import sys, itertools
sys.path.insert(0, __file__.rsplit('/', 3)[0] + '/fernziel/packung')
from koerper import Koerper


def main():
    q, u0 = int(sys.argv[1]), int(sys.argv[2])
    K = Koerper(q)
    g = [0, 1, 2, 3] if q > 3 else None
    L = []
    for kopf in itertools.product(range(q), repeat=3):
        s_ = 0
        for v in kopf:
            s_ = K.add[s_][v]
        L.append(kopf + (K.neg[s_],))
    def lin(y):
        a = 0
        for gi, yi in zip(g, y):
            a = K.add[a][K.mul[gi][yi]]
        return a
    S0 = {y for y in L if lin(y) == 0}
    assert len(S0) == q * q
    F = [y for y in L if y[2] == 0 and y[3] == 0]       # Typ {0,1} durch 0
    zusatz = [y for y in F if y not in S0][:u0 - 1]
    S = S0 | set(zusatz)
    assert len([y for y in F if y in S]) == u0
    e = len(S) - q * q
    print(f'q={q} u0={u0} |S|={len(S)} e={e}')
    for t in itertools.combinations(range(4), 2):
        bel = {}
        for y in S:
            key = tuple(y[k] for k in range(4) if k not in t)
            bel[key] = bel.get(key, 0) + 1
        assert len(bel) == q * q, ('nicht ueberdeckt', t)
        ex = sum(u - 1 for u in bel.values())
        hist = {}
        for u in bel.values():
            hist[u] = hist.get(u, 0) + 1
        print(f'  Typ {t}: Ueberschuss {ex}, u-Verteilung {dict(sorted(hist.items()))}')
        assert ex == e
    print(f'leichter Ueberschuss (Typen ausser (0,1)) = {5 * e} = 5(u0-1); Komplementtyp (2,3) max u = 2')


if __name__ == '__main__':
    main()
