"""Gegenprobe: LP (Fassung P) mit Spektrum nur auf m(f) = 1 (und f = 0).  Erwartet: die Schwelle ist
genau die Hyperebenen-Familie delta_H = q^(d-1) sqrt((q-1)/(1 + k(q-1))) (Handrechnung im Bericht),
d.h. das LP sieht die Unschaerfe 'Spektrum nur auf m = 1 => E_v auf A_(q-1)-Geraden konstant'."""
import numpy as np
from scipy.optimize import linprog
import aq, lp_schranke as L

for q in (3, 4, 5):
    a = aq.Aq(q); a.K_matrix()
    rows = L.build(a, ("LL",))
    keep = np.array([m == 1 for m in a.orb_m[1:]])
    C = np.array([r[0] for r in rows], float)[:, keep]
    c = a.orb_size[1:].astype(float)[keep]

    def ex(dl):
        b = np.array([float(r[1] + r[2] * dl + r[3] * dl * dl) for r in rows])
        res = linprog(-c, A_ub=C, b_ub=b, bounds=(0, None), method="highs")
        return (dl ** 2 + c @ res.x) / a.n
    lo, hi = 0.0, float(a.A)
    for _ in range(60):
        mid = (lo + hi) / 2
        if ex(mid) >= (1 - 1 / q) * a.A - 1e-9: hi = mid
        else: lo = mid
    dH = a.A * np.sqrt((q - 1) / (1 + a.k * (q - 1)))
    print(f"q={q}: LP nur m=1: delta* = {hi:.6f};  Hyperebenen-Familie delta_H = {dH:.6f}")
