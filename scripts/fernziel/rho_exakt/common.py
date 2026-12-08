"""Shared helpers for the exact local minimum rho_q (task A3, R3/R4).

Definitions (docs/fernziel/R3_TQ_M3_KONSTANTE_CHATGPT.md section 1):
  S subset of [q]^3, all 3q planes hit (e = 0), k = |S| - q >= 1, n = q + 2,
  rho(S) = (Z_S + (3q/n) T_S) / (q k).
"""
from fractions import Fraction as Fr
from itertools import product

AX = (0, 1, 2)


def cells(q):
    return list(product(range(q), repeat=3))


def rho_from_counts(q, k, Z, T):
    n = q + 2
    return (Z + Fr(3 * q, n) * T) / (q * k)


# ---- named sets (values in Z/qZ, as in the source documents) ----

def S0(q):
    return {(a, a, a) for a in range(q)}


def S1(q):
    return {(0, b, b) for b in range(q)} | {(a, a, a) for a in range(1, q)}


def S2(q):
    return {(0, b, b) for b in range(1, q)} | {(a, 0, (a + 1) % q) for a in range(1, q)}


def S6(q):
    """'Muster (6)': {(0,b,b)} u {(a,a,a+1): a != 0}."""
    return {(0, b, b) for b in range(q)} | {(a, a, (a + 1) % q) for a in range(1, q)}


def S3(q):
    """S_3(q) = {(0,b,b): b} u {(a,0,a): a != 0}."""
    return {(0, b, b) for b in range(q)} | {(a, 0, a) for a in range(1, q)}


NAMED = {"S_0": S0, "S_1": S1, "S_2": S2, "Muster (6)": S6, "S_3(q)": S3}
