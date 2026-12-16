#!/usr/bin/env python3
"""Independent verification of:
1. Global balance (B6) and lower bound d >= 3286, N >= 49942 (exact Fraction).
2. Fractional optimality point d* = 233280/71 from Section 6 / Nr. 226.
"""

from fractions import Fraction

q = 6
n = q + 2  # 8
B = q ** q  # 46656
total_space = q ** n  # 1679616
num_2faces_orient = n * (n - 1) // 2  # 28
num_3cuts_orient = n * (n - 1) * (n - 2) // 6  # 56
num_3cuts = num_3cuts_orient * (q ** (n - 3))  # 56 * 7776 = 435456

assert B == 46656
assert total_space == 1679616
assert num_2faces_orient == 28
assert num_3cuts_orient == 56
assert num_3cuts == 435456

# Global balance coefficients:
# sum_{w not in A} t(w) = q*(n*N - R) - n*N = (q-1)*n*N - q*R = 40*N - 6*R
coeff_N_in_sumt = (q - 1) * n  # 40
# X - G = sum_{t >= 1} (t - 1) = (40*N - 6*R) - (q^n - N - H0) = 41*N - q^n - 6*R + H0
coeff_N_in_XG = coeff_N_in_sumt + 1  # 41
const_XG = coeff_N_in_XG * B - total_space  # 41*46656 - 1679616 = 233280
assert const_XG == 233280
# X = q * 28 * d - Z = 168*d - Z
coeff_d_in_X = q * num_2faces_orient  # 168
assert coeff_d_in_X == 168
# 168*d - Z - G = 233280 + 41*d - 6*R + H0  =>  127*d = 233280 + Z + G - 6*R + H0
lhs_d = coeff_d_in_X - coeff_N_in_XG  # 127
assert lhs_d == 127

# Local summation:
# 28*Z_C + 63*T_C - 48*r_C >= 168*k_C
# sum Z_C = (n - 2)*Z = 6*Z
# sum r_C = C(n-1, 2)*R = 21*R
# sum k_C = 56*d
# sum T_C <= (n/3)*G = (8/3)*G
mult_Z = n - 2  # 6
mult_R = (n - 1) * (n - 2) // 2  # 21
mult_T_G = Fraction(n, 3)  # 8/3
assert Fraction(28 * mult_Z, 28) == 6
assert Fraction(63, 28) * mult_T_G == 6
assert Fraction(48 * mult_R, 28) == 36
assert Fraction(168 * num_3cuts_orient, 28) == 336
# 6*Z + 6*G - 36*R >= 336*d  =>  Z + G - 6*R >= 56*d
coeff_ZGR = 56

final_d_coeff = lhs_d - coeff_ZGR  # 71
assert final_d_coeff == 71
d_star = Fraction(const_XG, final_d_coeff)
d_min = (const_XG + final_d_coeff - 1) // final_d_coeff
assert 71 * 3285 == 233235 < 233280
assert 71 * 3286 == 233306 >= 233280
assert d_min == 3286
N_min = B + d_min
assert N_min == 49942

print(f"Global balance: {lhs_d}*d = {const_XG} + Z + G - 6*R + H0")
print(f"With Z + G - 6*R >= {coeff_ZGR}*d => {final_d_coeff}*d >= {const_XG}")
print(f"d* = {d_star} (~{float(d_star):.6f}), d >= {d_min}, N >= {N_min}")

# Part B: Fractional optimality point check
N_star = B + d_star
R_star = Fraction(0)
H0_star = Fraction(0)
G_star = Fraction(0)
Z_star = coeff_ZGR * d_star
n2_star = 41 * N_star - total_space
n1_star = total_space - N_star - n2_star

assert n2_star == Fraction(26127360, 71)
assert n1_star > 0 and n2_star > 0
assert n1_star + n2_star == total_space - N_star
assert n1_star + 2 * n2_star == 40 * N_star - 6 * R_star
X_star = n2_star  # C(1,2)*n1 + C(2,2)*n2
assert X_star == 168 * d_star - Z_star
assert lhs_d * d_star == const_XG + Z_star + G_star - 6 * R_star + H0_star

# Check convex combination of Transversal (k=0) and S2(6) (k=4, Z=24, T=r=0)
# Wait: average k_C at fractional point is 56*d* / 435456
avg_k = Fraction(56) * d_star / num_3cuts
theta = avg_k / 4  # weight on S2(6)
assert 0 <= theta <= 1
avg_Z = theta * 24
assert avg_Z == Fraction(6) * Z_star / num_3cuts
# Also check V1 and V2 averages!
# From (I6): V2 = 18*k - Z - 3*T, V1 = 90 + 2*Z - 21*k - 6*r + 3*T, V0 = 210 - k - V1 - V2 - T
sum_V2_cuts = 6 * n2_star  # each t=2 point has C(2,2)*C(6,1) = 6 cuts with t_C = 2
sum_V1_cuts = 21 * n1_star + 30 * n2_star  # t=1: C(1,1)*C(7,2)=21; t=2: C(2,1)*C(6,2)=30
sum_V0_cuts = 35 * n1_star + 20 * n2_star  # t=1: C(7,3)=35; t=2: C(6,3)=20
assert sum_V2_cuts + sum_V1_cuts + sum_V0_cuts == num_3cuts * 210 - 56 * d_star

# Compare against convex combination (1-theta)*Transversal + theta*S2(6):
# Transversal: k=0, Z=0, T=0, r=0 => V2=0, V1=90, V0=120
# S2(6): k=4, Z=24, T=0, r=0 => V2=18*4-24=48, V1=90+48-84=54, V0=210-4-54-48=104
avg_V2_conv = (1 - theta) * 0 + theta * 48
avg_V1_conv = (1 - theta) * 90 + theta * 54
avg_V0_conv = (1 - theta) * 120 + theta * 104
assert avg_V2_conv == sum_V2_cuts / num_3cuts
assert avg_V1_conv == sum_V1_cuts / num_3cuts
assert avg_V0_conv == sum_V0_cuts / num_3cuts

print(f"Fractional point n1={n1_star} (~{float(n1_star):.2f}), n2={n2_star} (~{float(n2_star):.2f})")
print(f"Convex weight on S2(6): theta = {theta} (~{float(theta):.6f}) in [0, 1]")
print("Exact match on all global identities and cut averages (k, Z, T, r, V0, V1, V2): OK")
