"""Teil 2 (vermutet): das Gegenstueck zu §6 eine Stufe hoeher. Korang 6,
q-3 Spalten (1,t,t^2,0,0,0) in einem Dreierraum S (H_3 = q-3, H_2 = 2), drei Spalten mit Einheitsvektoren;
W = {(0,0,y)} u {(0,b,c,y): b != 0, y in Y} (volle Scheiben x0 = 0 in S + y), |Y| = 1, 2. Erfuellt (i)-(iii) und (v), nicht (iv)."""
from fractions import Fraction
from itertools import product
from feld import pruef_schicht, p2_lift, h2, schluessel

print("== k4: Korang 6, viele Spalten in Dimension 3 ==")
for p in (7, 11):
    unit = [(1, 0, 0), (0, 1, 0), (0, 0, 1)]
    cols = [(1, t, t * t % p) + (unit[t] if t < 3 else (0, 0, 0)) for t in range(p)]
    U = [(0, 0) + y for y in product(range(p), repeat=4)]
    for Y in ([(0, 0, 0)], [(0, 0, 0), (1, 0, 0)]):
        E = [(0, b, c) + y for y in Y for b in range(1, p) for c in range(p)]
        W = U + E
        fasern, delta = pruef_schicht(cols, W, p)
        assert len(set(W)) == len(W) and delta == len(Y) * p * (p - 1)
        for ann, cnt in fasern.values():  # U exakte Transversale => M <= c_T
            assert len({schluessel(ann, u, p) for u in U}) == len(U)
        p2l = p2_lift(fasern)            # P2 / q^{q-6}
        v = Fraction(p2l, p ** 5)        # P2/(qQ)
        cT = Fraction(delta, p ** 4)     # c_T/Q
        print(f"p={p} |Y|={len(Y)} delta={delta} H2={h2(cols, p)} c_T*q^2/Q={float(cT * p * p):.3f} "
              f"P2/(qQ)={float(v):.4f} c_T/(Q/(2q))={float(cT * 2 * p):.3f}")
