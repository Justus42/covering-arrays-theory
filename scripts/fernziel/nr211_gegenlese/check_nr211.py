"""Kontrollrechnung zu Nr. 211 (lineare Verschaerfung, Gegenlese Opus).

Exakt, ganzzahlig/rational, ohne Zufall, nur Standardbibliothek.
(1) (u-1)_+ + (v-1)_+ <= (u+v-2)_+ + [max(u,v) >= 2]   fuer 0 <= u, v <= 300
(2) u(u-1) <= L (u-1)_+ fuer 0 <= u <= L (L rational)
(3) Orientierungen in W = [q]^{q+1}: C(q+1,2) * 2 * 16/q^2 = 16 (1 + 1/q)
(4) 32 (1 + 1/q) <= 33  <=>  q >= 32 (scharf: q = 31 verletzt)
(5) Unabhaengigkeit: u + v <= q  => u(u-1) + v(v-1) <= q [(u-1)_+ + (v-1)_+]
(6) Extremfall: Flaechen (u, v) = (floor L, 0) schoepfen die Schranke bis auf floor aus.
"""
from fractions import Fraction as Fr
from math import comb, floor

pos = lambda x: max(x, 0)
N = 300
# (1)
for u in range(N + 1):
    for v in range(N + 1):
        lhs = pos(u - 1) + pos(v - 1)
        rhs = pos(u + v - 2) + (1 if max(u, v) >= 2 else 0)
        assert lhs <= rhs, (u, v)
        # Gleichheit genau, wenn min(u,v) = 0 oder max(u,v) <= 1
        assert (lhs == rhs) == (min(u, v) == 0 or max(u, v) <= 1), (u, v)
print("(1) ok, u,v <= %d; Gleichheit genau bei min(u,v)=0 oder max(u,v)<=1" % N)
# (2)
for Lnum in range(1, 200):
    for Lden in (1, 2, 3, 7):
        L = Fr(Lnum, Lden)
        for u in range(0, floor(L) + 1):
            assert u * (u - 1) <= L * pos(u - 1)
print("(2) ok")
# (3), (4)
for q in range(3, 2000):
    assert Fr(comb(q + 1, 2) * 2 * 16, q * q) == 16 * (1 + Fr(1, q))
    assert (32 * (1 + Fr(1, q)) <= 33) == (q >= 32), q
print("(3) ok; (4) ok: Schwelle q >= 32 scharf, 32*(1+1/31) =", float(32 * (1 + Fr(1, 31))))
# (5)
for q in range(2, 120):
    for u in range(q + 1):
        for v in range(q + 1 - u):
            assert u * (u - 1) + v * (v - 1) <= q * (pos(u - 1) + pos(v - 1))
print("(5) ok, q < 120")
# (6) Beispielwerte: Budget E = 16C(1+1/q)b (b = 1 normiert), mu, C
for q, mu, C in [(32, Fr(1, 2), 1), (100, Fr(1, 4), 2), (1000, Fr(1, 2), 5)]:
    L = mu * q / (33 * C)
    E = 16 * C * (1 + Fr(1, q))
    k = floor(L)
    small = (k * (k - 1)) * (E / (k - 1)) if k >= 2 else 0  # E/(k-1) Flaechen (k,0)
    assert small <= L * E <= mu * q / 2
    print("(6) q=%d mu=%s C=%d: L=%.3f, Masse kleine Fl. max %.3f <= L*E=%.3f <= mu q/2=%.3f"
          % (q, mu, C, float(L), float(small), float(L * E), float(mu * q / 2)))
print("ALLE PRUEFUNGEN BESTANDEN")
