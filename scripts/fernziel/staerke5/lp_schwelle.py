#!/usr/bin/env python3
"""STAERKE5, optional: LP zur Schaerfe des Zertifikats aus check.py Teil A.

Braucht NumPy und SciPy (HiGHS). Nicht Teil von run_all.sh.

Variablen: gemeinsame Verteilung p[k][t] >= 0 (k = 0..4, t = 0..q, gleiche
Paritaet) und x >= 0. Gleichungen: Randverteilung von k (mit x), die drei
Momente von t, Sum t*k = q^2 (q-1). Minimiert wird x. Behauptung:
min x = q(q-1)(q-5)/72, also ist das Handzertifikat LP-optimal.
"""
from math import comb
import numpy as np
from scipy.optimize import linprog


def min_x(q):
    idx = [(k, t) for k in range(5) for t in range(q + 1) if (k - t) % 2 == 0]
    A, b = [], []

    def row(f, xc, rhs):
        A.append([f(k, t) for (k, t) in idx] + [xc])
        b.append(rhs)
    tot = q ** 3 - q ** 2
    n3, n2, n1 = comb(q, 3), comb(q, 2), q * q * (q - 1) // 2
    n0 = tot - n1 - n2 - n3
    row(lambda k, t: float(k == 4), -1, 0)
    row(lambda k, t: float(k == 3), 4, n3)
    row(lambda k, t: float(k == 2), -6, n2)
    row(lambda k, t: float(k == 1), 4, n1)
    row(lambda k, t: float(k == 0), -1, n0)
    row(lambda k, t: t, 0, q * q * (q - 1))
    row(lambda k, t: comb(t, 2), 0, comb(q, 2) * (q - 1))
    row(lambda k, t: comb(t, 3), 0, comb(q, 3))
    row(lambda k, t: t * k, 0, q * q * (q - 1))
    c = np.zeros(len(idx) + 1)
    c[-1] = 1
    r = linprog(c, A_eq=np.array(A, float), b_eq=np.array(b, float),
                bounds=[(0, None)] * (len(idx) + 1), method='highs')
    assert r.status == 0
    return r.x[-1]


if __name__ == '__main__':
    for q in range(5, 42, 2):
        lp = max(0.0, min_x(q))
        hand = q * (q - 1) * (q - 5) / 72
        xmax = (q - 1) * (q - 3) // 6
        assert abs(lp - hand) < 1e-6 * max(1.0, hand)
        print('q=%2d  LP min x = %8.3f  Hand q(q-1)(q-5)/72 = %8.3f  x_max = %3d  %s'
              % (q, lp, hand, xmax, 'Widerspruch' if hand > xmax else 'kein Widerspruch'))
