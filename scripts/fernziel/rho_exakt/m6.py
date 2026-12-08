#!/usr/bin/env python3
"""Formula M6 (R3_TQ_M3_KONSTANTE_CHATGPT.md section 2, status B) with a given local minimum rho_q.

Gamma = theta_q * rho_q / 3 + 2/(q+1), theta_q = 1 - 2q/(q+1)^2, J = C(q+2, 2),
d >= ceil((q-1) q^q / (q J (1 - Gamma) + q + 1)),  CAN(q, q+2, q) >= q^q + d   (H_0 = 0).
Prints the bound for the old lower bound b_q = (1 - q^-2)/2 and for the certified rho_q.
"""
from fractions import Fraction as Fr
from math import ceil, comb


def m6(q, rho):
    theta = 1 - Fr(2 * q, (q + 1) ** 2)
    Gamma = theta * rho / 3 + Fr(2, q + 1)
    J = comb(q + 2, 2)
    den = q * J * (1 - Gamma) + q + 1
    d = ceil(Fr((q - 1) * q ** q, den))
    return Gamma, den, d, q ** q + d


RHO = {3: Fr(14, 15), 4: Fr(1), 5: Fr(1), 6: Fr(1)}   # certified values (report section 3)
CATOOLS = {4: (257, "R13"), 5: (3126, "R13"), 6: (47952, "R2")}   # BODEN_ABGLEICH @ ea7b0e2
B2 = {4: 278, 5: 3295, 6: 48501}

if __name__ == "__main__":
    print("q | rho old b_q | Delta old | CAN old | rho_q | Gamma | denominator | Delta new | CAN new | ca-tools | B2")
    for q in (3, 4, 5, 6):
        bq = Fr(q * q - 1, 2 * q * q)
        _, _, d0, c0 = m6(q, bq)
        G, den, d1, c1 = m6(q, RHO[q])
        ct = CATOOLS.get(q, ("-", "-"))
        print(f"{q} | {bq} | {d0} | {c0} | {RHO[q]} | {G} | {den} | {d1} | {c1} | {ct[0]} ({ct[1]}) | {B2.get(q, '-')}")
