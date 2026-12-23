#!/usr/bin/env python3
"""Kontrolle zu §7, Punkt 4 (STAERKE5-OHNE-E): die Groesse N_4 und die Identitaet
    N_4^P(c,c') + N_4^P'(c,c') + nu(c,c') = C(q-1,2) C(q-3,2)
im Reed-Solomon-Modell D = {kubische Polynome auf GF(q) u {unendlich}}, einem OA(q^4;4,q+1,q).

P = (Spalte 0, Symbol 0), P' = (Spalte unendlich, Symbol 0), J = GF(q)^*.  Z = {a1 x + a2 x^2}.
Fuer unverbundene Paare c, c' in Z (keine Uebereinstimmung auf J):
  N_4^P  = Zahl der Woerter durch P, nicht P', mit je zwei Uebereinstimmungen mit c und c' auf J,
  N_4^P' = entsprechend, nu = Summe C(i,2) C(j,2) ueber die Woerter durch keinen der beiden Punkte.
Erwartet: {N_4^P, N_4^P'} = {(q-1)(q-3)^2/4, (q-1)(q-3)(q-4)/4}, je nach Klasse des Paars.
Nur Standardbibliothek.
"""
import itertools
import sys

import ebenen


def main():
    fehler = 0
    for q in (5, 7, 9, 11):
        if q == 11:
            F = ebenen.GF(11, 1, [0])
        else:
            F = ebenen.gf(q)
        A, M = F.add, F.mul
        xs = list(range(1, q))
        pw = {x: (x, M[x][x], M[M[x][x]][x]) for x in xs}

        def werte(a0, a1, a2, a3):
            return tuple(A[A[a0][M[a1][pw[x][0]]]][A[M[a2][pw[x][1]]][M[a3][pw[x][2]]]] for x in xs)
        hoch = (q - 1) * (q - 3) ** 2 // 4
        tief = (q - 1) * (q - 3) * (q - 4) // 4
        soll = (q - 1) * (q - 2) // 2 * ((q - 3) * (q - 4) // 2)
        c = werte(0, 0, 0, 0)
        zeile = []
        for name, cc in (('gleiches a2 (Klasse von P\')', werte(0, 1, 0, 0)), ('gleiches a1 (Klasse von P)', werte(0, 0, 1, 0))):
            assert all(u != v for u, v in zip(c, cc))
            nP = nPs = nu = 0
            for a0, a1, a2, a3 in itertools.product(range(q), repeat=4):
                if a0 == 0 and a3 == 0:
                    continue
                w = werte(a0, a1, a2, a3)
                i = sum(u == v for u, v in zip(w, c))
                j = sum(u == v for u, v in zip(w, cc))
                if a0 == 0:
                    assert i <= 2 and j <= 2
                    nP += (i == 2 and j == 2)
                elif a3 == 0:
                    assert i <= 2 and j <= 2
                    nPs += (i == 2 and j == 2)
                else:
                    assert i <= 3 and j <= 3
                    nu += (i * (i - 1) // 2) * (j * (j - 1) // 2)
            ok = (nP + nPs + nu == soll) and sorted((nP, nPs)) == [tief, hoch]
            fehler += not ok
            zeile.append('%s: N_4^P = %d, N_4^P\' = %d, nu = %d, Summe %d' % (name, nP, nPs, nu, nP + nPs + nu))
        print('q = %2d: soll Summe %d, Werte %d / %d' % (q, soll, hoch, tief))
        for z in zeile:
            print('   ' + z)
    print('N_4-Kontrolle: Fehler %d' % fehler)
    sys.exit(1 if fehler else 0)


if __name__ == '__main__':
    main()
