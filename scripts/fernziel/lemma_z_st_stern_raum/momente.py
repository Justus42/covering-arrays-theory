"""Momentfunktionale L_F zu einem normierten Faktor F(T,u) (ternaer) und ihre Annullatoren.

L_F((u.x)^n) = Summe der n-ten Potenzen der Wurzeln von F(.,u)  (n < p),
also L_F(x^a) = a!/n! * [u^a] pi_n(u).  Annullator vom Grad <= s gegen Tests vom
Grad <= tt: h mit L(h f) = 0 fuer alle Monome f.  Python 3, Standardbibliothek."""
import itertools
from math import comb


def monos(deg):
    return [(a, b, n - a - b) for n in range(deg + 1) for a in range(n + 1)
            for b in range(n - a + 1)]


def pmul(A, B, p):
    C = {}
    for ka, va in A.items():
        for kb, vb in B.items():
            k = (ka[0] + kb[0], ka[1] + kb[1], ka[2] + kb[2])
            C[k] = (C.get(k, 0) + va * vb) % p
    return {k: v for k, v in C.items() if v}


def padd(A, B, p, cb=1):
    C = dict(A)
    for k, v in B.items():
        C[k] = (C.get(k, 0) + cb * v) % p
    return {k: v for k, v in C.items() if v}


def power_sums(coeffs, nmax, p):
    """coeffs[i] = c_i(u) (Polynom), F = T^e + c_1 T^{e-1} + ... + c_e.  pi_0..pi_nmax."""
    e = len(coeffs)
    c = [None] + coeffs
    pi = [{(0, 0, 0): e % p}]
    for n in range(1, nmax + 1):
        acc = {}
        for i in range(1, min(n - 1, e) + 1):
            acc = padd(acc, pmul(c[i], pi[n - i], p), p)
        if n <= e:
            acc = padd(acc, {k: n * v % p for k, v in c[n].items()}, p)
        pi.append({k: (-v) % p for k, v in acc.items()})
    return pi


def moments(coeffs, nmax, p):
    pi = power_sums(coeffs, nmax, p)
    fact = [1] * (p)
    for i in range(1, p):
        fact[i] = fact[i - 1] * i % p
    L = {}
    for a in monos(nmax):
        n = sum(a)
        v = pi[n].get(a, 0)
        L[a] = v * fact[a[0]] * fact[a[1]] * fact[a[2]] * pow(fact[n], -1, p) % p
    return L


def rank_mod(rows, p):
    M = [r[:] for r in rows]
    rk, col, ncol = 0, 0, len(M[0]) if M else 0
    for col in range(ncol):
        piv = next((i for i in range(rk, len(M)) if M[i][col] % p), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][col], -1, p)
        M[rk] = [x * inv % p for x in M[rk]]
        for i in range(len(M)):
            if i != rk and M[i][col]:
                f = M[i][col]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[rk])]
        rk += 1
    return rk


def ann_dim(L, s, tt, p):
    rows = [[L[(a[0] + b[0], a[1] + b[1], a[2] + b[2])] for b in monos(tt)] for a in monos(s)]
    return len(rows) - rank_mod(rows, p)


def apply_L(L, poly):
    return sum(v * L[k] for k, v in poly.items())


def lin(u1, u2, u3):
    d = {}
    for k, v in (((1, 0, 0), u1), ((0, 1, 0), u2), ((0, 0, 1), u3)):
        if v:
            d[k] = v
    return d
