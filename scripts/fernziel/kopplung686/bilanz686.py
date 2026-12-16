#!/usr/bin/env python3
"""Global balance for CAN(q, q+2, q) via (Kq), exact rationals (standard library only).
Prints the coefficients, the balance, the bound for each admissible base factor c, and checks the
fractional point P(d*) (method maximum, analogue of bilanz575.py)."""
from fractions import Fraction as F
from math import comb, ceil
def bal(q, c):
    n = q + 2
    lhs = q * comb(n, 2) - (q * q + q - 1)          # [q C(n,2) - (q^2+q-1)] d = (q-1)q^q + Z + G - qR + H0
    const = (q - 1) * q ** q
    alpha, beta = F(3 * q, n), F(2 * q, q + 1)
    # sum of (Kq) over all sections: q Z + alpha sum T_C - beta C(q+1,2) R >= c C(n,3) d
    # alpha * (n/3) = q and beta * C(q+1,2) = q^2:  q (Z + G - q R) >= c C(n,3) d
    assert alpha * F(n, 3) == q and beta * comb(q + 1, 2) == q * q
    coef = F(c) * comb(n, 3) / q                     # Z + G - qR >= coef * d
    eff = lhs - coef                                 # eff * d >= const
    d = ceil(F(const) / eff)
    return lhs, const, alpha, beta, coef, eff, d
for q, cs in [(4, [4]), (5, [5]), (6, [5, F(11, 2), 6]), (7, [7])]:
    for c in cs:
        lhs, const, a, b, coef, eff, d = bal(q, c)
        print(f"q={q} c={c}: alpha={a} beta={b}; {lhs} d = {const} + Z + G - {q}R + H0;"
              f" Z+G-{q}R >= {coef} d  =>  {eff} d >= {const}  =>  d >= {d}, N >= {q**q + d}")
# q = 6, c = 6 in detail
q = 6; lhs, const, a, b, coef, eff, d = bal(6, 6)
assert (lhs, const, coef, eff, d) == (127, 233280, 56, 71, 3286)
assert 71 * 3285 < 233280 <= 71 * 3286
print("q=6: 127d = 233280 + Z + G - 6R + H0; Z + G - 6R >= 56d; 71d >= 233280; d >= 3286; CAN(6,8,6) >= 49942")
# fractional point P(d*): R = 0, H0 = 0, outside points only with t in {1,2}
n = 8; ds = F(233280, 71); N = 6 ** 6 + ds
n2 = 41 * N - 6 ** 8            # from sum t = 40N and count of outside points
n1 = 6 ** 8 - N - n2
Z = 56 * ds
X = n2                          # sum C(t,2)
assert X == 6 * comb(8, 2) * ds - Z, "X = 168 d - Z"
assert n1 >= 0 and n2 >= 0
assert 127 * ds == 233280 + Z + 0 - 0 + 0, "balance with G = R = H0 = 0"
# any local linear inequality a Z_C + al T_C - be r_C + g >= c k_C valid at the transversal (g >= 0)
# and at S_2(6) (k = 4, Z = 24, T = r = 0: 24 a + g >= 4c) sums at P(d*) to
#   6a Z - 0 + 7776*56 g - c*56 d*  = 56 d* (6a - c) + 435456 g  >= 0.
sections = comb(8, 3) * 6 ** 5
assert sections == 435456
assert 4 * sections - 56 * ds > 0
print(f"fractional point: d* = {ds} = {float(ds):.4f}, n1 = {n1}, n2 = {n2}; summed local inequality >= 0 "
      f"(c <= 6a trivially; c > 6a: >= (c - 6a)(4*435456 - 56 d*) = (c-6a)*{4*sections - 56*ds} > 0)")
print("method maximum at q = 6: d >= 3286 (no local linear inequality in Z_C, T_C, r_C, k_C, 1 that holds at "
      "transversal and S_2 excludes d = 3285.6...)")
