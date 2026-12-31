#!/usr/bin/env python3
"""Gegenlese MR-Koerperblock (Opus): R0, M2-I und Zaehlwerte aus Satz HL.

R0 wird an einer eigenen Grundspreizung geprueft (sigma_j = Multiplikation
mit a_j in K*, also regulaer; Dot nahm eine halbierte Andre-Spreizung) -
R0 behauptet Unabhaengigkeit von der Spreizung, beide Beispiele zusammen
sind eine Stichprobe dafuer, kein Beweis.
"""
from fractions import Fraction
from itertools import combinations
from math import comb
from gfq import Fq2, rank_mod


def kmat(F, x):
    """Multiplikationsmatrix von x (Zeilenvektor-Konvention v -> v x)."""
    p = F.p
    a, b = x
    # (s + t w)(a + b w) = (sa + r t b) + (sb + t a) w
    return [[a, b], [F.r * b % p, a]]


def madd(A, B, p):
    return [[(x + y) % p for x, y in zip(r, s)] for r, s in zip(A, B)]


def msub(A, B, p):
    return [[(x - y) % p for x, y in zip(r, s)] for r, s in zip(A, B)]


def mmul(A, B, p):
    return [[sum(a * b for a, b in zip(r, c)) % p for c in zip(*B)] for r in A]


def minv(A, p):
    det = (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p
    di = pow(det, p - 2, p)
    return [[A[1][1] * di % p, -A[0][1] * di % p], [-A[1][0] * di % p, A[0][0] * di % p]]


def r0(p):
    F = Fq2(p)
    q = p * p
    units = [x for x in F.elems if x != F.zero]
    sig = [kmat(F, a) for a in units]           # q-1 Matrizen
    labels = [x for x in F.elems if x not in (F.zero, F.one)]  # q-2 Labels
    D = {
        "a": lambda t: t,
        "b": lambda t: F.inv(t),
        "c": lambda t: F.inv(F.sub(t, F.one)),
    }
    C = {r: [None] * (q - 1) for r in D}
    for r in D:
        C[r][0] = [[0, 0], [0, 0]]
        for j in range(1, q - 1):
            Dm = kmat(F, D[r](labels[j - 1]))
            C[r][j] = [[(-x) % p for x in row] for row in mmul(Dm, msub(sig[j], sig[0], p), p)]

    def U(r, i, j):
        return mmul(msub(C[r][i], C[r][j], p), minv(msub(sig[j], sig[i], p), p), p)

    def mr_ok(R, i, js):
        j0, rest = js[0], js[1:]
        rows = []
        for r in R:
            blocks = [msub(U(r, i, jl), U(r, i, j0), p) for jl in rest]
            for rr in range(2):
                rows.append([x for B in blocks for x in B[rr]])
        return rank_mod(rows, p) == 2 * len(R)

    n = q - 1
    res = {}
    for k in (1, 2, 3):
        tot = bad = 0
        for R in combinations("abc", k):
            for js in combinations(range(1, n), k + 1):
                tot += 1
                bad += not mr_ok(R, 0, js)
        res[k] = (tot, bad)
    # CT-Identitaet fuer alle Paare abseits 0
    ctbad = 0
    cttot = 0
    for r in D:
        for i, j in combinations(range(1, n), 2):
            lhs = mmul(msub(U(r, 0, j), U(r, i, j), p), msub(sig[j], sig[0], p), p)
            rhs = mmul(msub(U(r, 0, i), U(r, i, j), p), msub(sig[i], sig[0], p), p)
            cttot += 1
            ctbad += lhs != rhs
    # globale MR1 ohne Anker 0 (Negativkontrolle)
    glob = {}
    for r in "abc":
        fails = 0
        for i, j0, j1 in combinations(range(1, n), 3):
            fails += not mr_ok((r,), i, (j0, j1))
        glob[r] = fails
    print(f"R0 p={p} (regulaere Grundspreizung): MR1/2/3 mit Anker 0: "
          + ", ".join(f"k={k}: {t} Tests, {b} Fehler" for k, (t, b) in res.items())
          + f"; CT {cttot} Tests, {ctbad} Fehler; MR1 ohne Anker 0 (Tripel aus "
          f"{n - 1}): Fehler je Farbe {glob}")


def m2i():
    for p in (5, 7):
        sq = {x * x % p for x in range(p)}
        sols = [(c1, c2) for c1 in range(1, p) for c2 in range(1, p)
                if (1 + c1 + c2) % p == 0 and (1 + c1 * c1 + c2 * c2) % p == 0
                and c1 != c2]
        print(f"M2-I p={p}: -3 Quadrat: {(-3) % p in sq}; Loesungen (c1,c2) von "
              f"1+c1+c2 = 1+c1^2+c2^2 = 0: {sols}")
    p = 7
    print(f"  p=7, (2,4): Summe {(1 + 2 + 4) % p}, Quadrate {(1 + 4 + 16) % p}, "
          f"Kuben {(1 + 8 + 64) % p}, Lochdifferenz 2-4 = {(2 - 4) % p} != 0")
    print(f"  s = -A x vs h+h' = 6 A x: {(-1) % p} = {6 % p}; "
          f"B = -(Ax)(Ax)^t vs hh^t+h'h'^t = 20 (Ax)(Ax)^t: {(-1) % p} = {20 % p}")
    print(f"  Quotiententripel: binom(50,3)={comb(50, 3)}, mit j*: {comb(49, 2)}, "
          f"ohne j*: {comb(49, 3)}")


def hl_numbers():
    p = 7
    N5 = comb(50, 5)
    single = Fraction(p * p - 1, N5)
    pi_good = Fraction((p * p - 1) * (p * p - p), p ** 4)
    lift = pi_good / (N5 * (1 - pi_good))  # Var/E^2 mit Fehlerwahrscheinlichkeit 1-pi
    print(f"HL p=7: N5={N5}, dim R = 100-8 = 92, dim R_S = 10-8 = 2")
    print(f"  Chebyshev Skalar: (p^2-1)/N5 = {single} (Dot: 48/{N5})")
    print(f"  2D-Lift: P(lokal invertierbar) = {pi_good}, Quote <= {lift} "
          f"= 288/(55 N5): {lift == Fraction(288, 55 * N5)}")
    print(f"  MR-Testzahlen n=48: {3 * comb(48, 3)}, {3 * comb(48, 4)}, {comb(48, 5)}")


if __name__ == "__main__":
    r0(5)
    m2i()
    hl_numbers()
