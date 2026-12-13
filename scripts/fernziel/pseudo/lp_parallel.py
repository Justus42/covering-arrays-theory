"""Gegenprobe: LP nur mit Paaren paralleler Geraden (w = v_0), d.h. nur mit der Autokorrelation jedes
E_v: 0 <= sum_l E_v(l)E_v(l+c) und  sum_l E_v(l)^2 <= (q-1) delta.  Vergleich mit dem vollen LP."""
from fractions import Fraction as Fr
import numpy as np
from scipy.optimize import linprog
import aq, lp_schranke as L, lp_rows

for q in (3, 4, 5):
    a = aq.Aq(q); a.K_matrix()
    full_rows = L.build(a, ("LL",))
    # nur w = v_0
    dirs = a.dirs
    a.dirs = [dirs[0]]
    par = L.build(a, ("LL",))
    a.dirs = dirs
    t = lambda d: (1 - 1 / q) * a.A
    print(f"q={q}: volles LP {L.threshold(a, full_rows, t, 0, a.A):.6f}   nur parallele Geraden {L.threshold(a, par, t, 0, a.A):.6f}"
          f"   (Zeilen {len(full_rows)} / {len(par)})")
