"""Lemma 6 (Quadrikfunktional) und Lemma 7 (Rang 2) numerisch; Faktor F6 zu (1,t,t^3).

(a) Kegelschnitt-Gegenbeispiel G = T^2 - (u2^2 - 4 u1 u3) (Rang 3):
    Annullatoren vom Grad <= s gegen Tests <= s+2 haben Dimension C(s-1,3)
    (= Vielfache von Q^2, Q = x^T M^{-1} x - 1), und Q^2 annulliert.
(b) Rang 2: G = T^2 - u1 u2: Dimension C(s+2,3) (= Vielfache von x3).
(c) Faktoren vom Grad e >= 3 (F6 = T^6 + 6u2u3 T^4 + 9u2^2u3^2 T^2 + 4u2^3u3^3 + 27u1^2u3^4
    zu (1,t,t^3), zufaellige F): Testgrad, ab dem kein Annullator bleibt (Huerde)."""
from math import comb
import random
from momente import moments, ann_dim, pmul, padd, apply_L, monos


def conic_case(p, smax):
    # F = T^2 + c1 T + c2 mit c1 = 0, c2 = -(u2^2 - 4u1u3)
    c2 = {(0, 2, 0): (-1) % p, (1, 0, 1): 4 % p}
    nmax = 2 * smax + 2
    L = moments([{}, c2], nmax, p)
    # Delta = u^T M u, M = [[0,0,-2],[0,1,0],[-2,0,0]];  Lambda = L/2: Lambda(x x^T) = M
    # M^{-1} = [[0,0,-1/2],[0,1,0],[-1/2,0,0]]  ->  Q = x2^2 - x1 x3 - 1
    Q = {(0, 2, 0): 1, (1, 0, 1): (-1) % p, (0, 0, 0): (-1) % p}
    Q2 = pmul(Q, Q, p)
    q2ok = all(apply_L(L, pmul(Q2, {m: 1}, p)) % p == 0 for m in monos(nmax - 4))
    q1ok = all(apply_L(L, pmul(Q, {m: 1}, p)) % p == 0 for m in monos(nmax - 2))
    dims = []
    for s in range(1, smax + 1):
        dims.append((s, ann_dim(L, s, s + 2, p), comb(s - 1, 3)))
    return q2ok, q1ok, dims


def rank2_case(p, smax):
    c2 = {(1, 1, 0): (-1) % p}
    L = moments([{}, c2], 2 * smax + 2, p)
    return [(s, ann_dim(L, s, s + 2, p), comb(s + 2, 3)) for s in range(1, smax + 1)]


def min_tests(c, p, smax, nmax):
    """Je s: kleinster Testgrad tt, ab dem kein Annullator vom Grad <= s bleibt."""
    L = moments(c, nmax, p)
    out = []
    for s in range(1, smax + 1):
        tt = next((tt for tt in range(s, nmax - s + 1) if ann_dim(L, s, tt, p) == 0), None)
        out.append((s, tt))
    return out


def f6_coeffs(p):
    return [{}, {(0, 1, 1): 6 % p}, {}, {(0, 2, 2): 9 % p}, {},
            {(0, 3, 3): 4 % p, (2, 0, 4): 27 % p}]


def random_coeffs(e, p, rng):
    return [{m: rng.randrange(p) for m in monos(i) if sum(m) == i} for i in range(1, e + 1)]


def main():
    print("(a) Kegelschnitt-Gegenbeispiel G = T^2 - (u2^2 - 4u1u3), Rang 3")
    print("    p | Q^2 annulliert | Q annulliert | (s, dim Ann_s, C(s-1,3))")
    for p, smax in ((11, 4), (13, 5), (17, 6), (23, 7), (31, 8)):
        q2ok, q1ok, dims = conic_case(p, smax)
        ok = all(a == b for _, a, b in dims)
        print(f"   {p:2d} | {q2ok} | {q1ok} | {dims}  gleich: {ok}")
    print("(b) Rang 2: G = T^2 - u1 u2")
    print("    p | (s, dim Ann_s, C(s+2,3))")
    for p, smax in ((11, 4), (13, 5), (17, 6), (23, 7), (31, 8)):
        dims = rank2_case(p, smax)
        ok = all(a == b for _, a, b in dims)
        print(f"   {p:2d} | {dims}  gleich: {ok}")
    print("(c) e >= 3: je s der kleinste Testgrad, ab dem kein Annullator vom Grad <= s bleibt")
    print("    F6 zu (1,t,t^3), p = 101:", min_tests(f6_coeffs(101), 101, 9, 40))
    rng = random.Random(1)
    for e in (3, 4):
        print(f"    zufaelliges F vom Grad {e}, p = 101:", min_tests(random_coeffs(e, 101, rng), 101, 7, 34))


if __name__ == "__main__":
    main()
