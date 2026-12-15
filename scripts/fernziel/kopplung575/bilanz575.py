"""Global balance and optimality of the coupling method for CAN(q, q+2, q); exact arithmetic.

1. Bound: local (Kq) with constant c, i.e. Z_C + (3q/n) T_C - (2q/(q+1)) r_C >= c k_C on every
   hole-free 3-section, gives Z + G - qR >= (c/q) C(n,3) d and with the balance
   [q C(n,2) - (q^2+q-1)] d = (q-1) q^q + Z + G - qR + H_0  the bound
   d >= (q-1) q^q / ([q C(n,2) - (q^2+q-1)] - (c/q) C(n,3)).
2. Optimality inside the method: the fractional point P(d*) (only outer points with t = 1, 2,
   R = 0, Z = (c/q) C(n,3) d*) satisfies all exact global identities, and every summed local
   inequality  a Z_C + alpha T_C - beta r_C + gamma >= c' k_C  that holds on S_2(q) and on the
   transversal (k = 0).  Checked here symbolically on a rational grid and by the closed argument
   printed below.  Optional: float LP scan over beta (needs scipy), not part of the proof.
Usage: python3 bilanz575.py
"""
from fractions import Fraction as Fr
from math import comb, ceil


def bound(q, c):
    n = q + 2
    coef = q * comb(n, 2) - (q * q + q - 1)
    const = (q - 1) * q ** q
    den = coef - Fr(c) / q * comb(n, 3)
    return const, coef, den, Fr(const) / den


for q, c in [(4, 4), (5, 5), (6, 6)]:
    const, coef, den, dstar = bound(q, c)
    d = ceil(dstar)
    print(f"q={q}: balance {coef} d = {const} + Z + G - {q}R + H0; local c={c}: {den} d >= {const}"
          f" -> d >= {dstar} -> d >= {d}, N >= {q**q + d}")

# ---- optimality at q = 5 ----
q, n = 5, 7
B = q ** q
c = 5
dstar = Fr(12500, 41)
n2 = 12500 + 29 * dstar
n1 = (q ** n - B) - dstar - n2
Z = q * comb(n, 2) * dstar - n2          # X = sum C(t,2) n_t = n2
R = 0
nt = {1: n1, 2: n2}
assert n1 >= 0 and n2 >= 0 and Z >= 0
# global identities (a) count, (b) incidences, (c) X = q C(n,2) d - Z, balance
assert sum(nt.values()) == q ** n - (B + dstar)
assert sum(t * v for t, v in nt.items()) == (q - 1) * n * (B + dstar) - q * R
assert sum(comb(t, 2) * v for t, v in nt.items()) == q * comb(n, 2) * dstar - Z
G = sum((comb(t - 1, 2) if t else 0) * v for t, v in nt.items())
H0 = 0
assert 76 * dstar == 12500 + Z + G - 5 * R + H0
print(f"P(d*): d*={dstar}, n_1={n1}, n_2={n2}, Z={Z} (= 35 d*: {Z == 35 * dstar}), R=0, G={G}, H0=0")

# sums over all cubes at P(d*):  sum k_C = 35 d, sum Z_C = 5 Z, sum T_C = sum C(t,3) n_t = 0,
# sum r_C = 15 R = 0, number of cubes = 35 * 5^4 = 21875
ncubes = comb(n, 3) * q ** (q - 1)
sk, sZ, sT, sr = comb(n, 3) * dstar, q * Z, 0, 0
# local values of S_2(5): k=3, Z=15, T=0, r=0 ; transversal: k=0, Z=T=r=0
bad = 0; tested = 0
grid = [Fr(i, 4) for i in range(-12, 13)]
for a in grid:
    for cc in grid:
        for alpha in [Fr(0), Fr(15, 7), Fr(-3)]:
            for beta in [Fr(0), Fr(5, 3), Fr(3)]:
                gamma = max(Fr(0), 3 * cc - 15 * a)   # smallest gamma valid on S_2 and transversal
                tested += 1
                total = a * sZ + alpha * sT - beta * sr + gamma * ncubes - cc * sk
                if total < 0:
                    bad += 1
print(f"grid: {tested} local functionals valid on S_2 and transversal, summed at P(d*): {bad} negative")
print("closed form: sum = 35 d*(5a - c) + 21875 gamma; c <= 5a: >= 0 (gamma >= 0); "
      "c > 5a: gamma >= 3(c-5a), sum >= (c-5a)(65625 - 35 d*) > 0.")

try:
    from scipy.optimize import linprog
    print("optional float LP scan (alpha = 15/7, c = 5), min d over the relaxation:")
    for beta in [1.5, 1.6, 5 / 3, 1.8, 1.9, 2.5]:
        phi = [15 / 7 * comb(t, 3) for t in range(n + 1)]
        nv = n + 3; iR, idd = n + 1, n + 2
        Aeq = [[1] * (n + 1) + [0, 1], [t for t in range(n + 1)] + [q, -(q - 1) * n]]
        beq = [q ** n - B, (q - 1) * n * B]
        Aub = [[q * comb(t, 2) - phi[t] for t in range(n + 1)] + [beta * comb(q + 1, 2), -(q * q * comb(n, 2) - c * comb(n, 3))],
               [comb(t, 2) for t in range(n + 1)] + [0, -q * comb(n, 2)]]
        res = linprog([0] * (n + 2) + [1], A_ub=Aub, b_ub=[0, 0], A_eq=Aeq, b_eq=beq, bounds=[(0, None)] * nv, method='highs')
        print(f"  beta={beta:.4f}: LP min d = {res.fun:.4f}")
except ImportError:
    print("scipy not available: LP scan skipped")
