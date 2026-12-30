"""§1 der Vorlage: Korang r <= 4. Identitaet (2) und Schranke m_ij <= delta,
also P2 <= c_T C(q,2)(1+delta)/2 = O_C(Q); (v) scheitert fuer q > D(D+1)."""
import random
from fractions import Fraction
from itertools import product
from math import comb
from feld import pruef_schicht, p2_lift, lift_woerter, direkt_p2_block

random.seed(20261230)


def familie(p, art):
    if art == "normkurve":
        return [(1, t, t * t % p, t ** 3 % p) for t in range(p)]
    # entartet: p-2 Spalten in der Ebene <e0,e1>, H2 = p-2
    return [(1, t) + ((0, 0) if t < p - 2 else ((1, 0) if t == p - 2 else (0, 1)))
            for t in range(p)]


def schicht(p, delta, modus):
    U = [(0, 0) + y for y in product(range(p), repeat=2)]  # exakte Transversale
    if modus == "konz":  # alle Zusatzpunkte in einer Klasse der Ebene <e0,e1>
        E = [(0, b, 0, 0) for b in range(1, delta + 1)]
    else:
        kand = [(0, b) + y for b in range(1, p) for y in product(range(p), repeat=2)]
        E = random.sample(kand, delta)
    return U + E


print("== k1: Korang 4, (2) und m_ij <= delta ==")
for p in (5, 7, 11):
    for art in ("normkurve", "entartet"):
        for delta in (1, 2, 4):
            for modus in ("zufall", "konz"):
                cols = familie(p, art)
                W = schicht(p, delta, modus)
                fasern, d = pruef_schicht(cols, W, p)
                assert d == delta
                mmax = max(v - 1 for _, c in fasern.values() for v in c.values())
                assert mmax <= delta
                p2l = p2_lift(fasern)
                # (2): 2 P2 <= c_T sum(1+m_ij), hier je Lift-Einheit p^{p-4}
                rhs = sum(delta * (1 + max(v - 1 for v in c.values())) for _, c in fasern.values())
                assert 2 * p2l <= rhs
                assert 2 * p2l <= delta * comb(p, 2) * (1 + delta)
                ratio = Fraction(p2l, p ** 3)  # P2/(qQ) = P2lift p^{p-4} / p^{p-1}
                extra = ""
                if p == 5:
                    T = lift_woerter(cols, W, p)
                    assert len(T) == len(W) * p
                    assert direkt_p2_block(T, p, p) == p2l * p
                    extra = " direkt=ok"
                print(f"p={p} {art:9s} delta={delta} {modus:6s} m_max={mmax} "
                      f"P2/lift={p2l} P2/(qQ)={float(ratio):.4f}{extra}")

print("Schwelle: P2 < D(D+1)Q/4 < qQ/4 fuer q >= D(D+1); C=4 (D=8): q >= 72")
# Korang 3: delta <= D/q < 1 fuer q > D, also c_T = 0 und P2 = 0.
p = 7
cols3 = [(1, t, t * t % p) for t in range(p)]
W3 = [(0, 0, y) for y in range(p)]
f3, d3 = pruef_schicht(cols3, W3, p)
assert d3 == 0 and p2_lift(f3) == 0
print("Korang 3, p=7, delta=0: P2=0")
