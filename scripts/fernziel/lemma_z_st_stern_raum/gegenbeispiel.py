"""Satz 3 (Gegenbeispiel): fast kollineare Spalten, zwei reiche Spalten, tau_W = d + j > d.

K = (p-2 Punkte (1,t,0), t = 0..p-3, auf der Geraden A: X3 = 0) + x1, x2 ausserhalb.
W = (g ohne j Punkte) + je Fehlwert c: c*z0 + l1*x1, c*z0 + l2*x2 (+ A-Deckung).
Prueft (B), (G), reiche Spalten, Satz-2-Voraussetzung, |Sec|, und tau_W exakt."""
import random
import sys
from gemein import (norm, dot, secant_data, check_B, check_G, conflict_edges,
                    min_vertex_cover, max_matching)


def build_K(p, variant):
    A = [(1, t, 0) for t in range(p - 2)]
    if variant == 0:      # x1 x2 trifft A in einem K-Punkt (1,1,0)
        X = [(0, 0, 1), (1, 1, 1)]
    else:                 # x1 x2 trifft A in (1,p-1,0), kein K-Punkt
        X = [(0, 0, 1), (1, p - 1, 1)]
    return A + X, X


def construct(p, d, j, variant, rng):
    K, X = build_K(p, variant)
    m, secs, s, Z = secant_data(K, p)
    z0 = Z[0]
    fA = (0, 0, 1)                         # Kern von fA ist der 2-Raum zu A
    a0 = K[0]                              # ein K-Punkt auf A
    C = list(range(j))                     # Fehlwerte auf g: y_c = c*z0
    mul = lambda c, v: tuple(c * x % p for x in v)
    add = lambda u, v: tuple((x + y) % p for x, y in zip(u, v))
    for _ in range(2000):
        W = [mul(c, z0) for c in range(p) if c not in C]
        extra = []
        for idx, c in enumerate(C):
            y = mul(c, z0)
            if j >= 2:      # zyklische Verschiebung sigma(c) = C[idx+1]: deckt A ab
                sc = C[(idx + 1) % j]
                lam1 = (sc - c) * dot(fA, z0, p) * pow(dot(fA, X[0], p), -1, p) % p
            else:
                lam1 = rng.randrange(1, p)
            lam2 = rng.randrange(1, p)
            extra += [add(y, mul(lam1, X[0])), add(y, mul(lam2, X[1]))]
            if j == 1:      # eigener Punkt fuer die Sekante A: y + mu*a0
                extra.append(add(y, mul(rng.randrange(1, p), a0)))
        while len(extra) < d + j:          # Fuellpunkte
            extra.append(tuple(rng.randrange(p) for _ in range(3)))
        if len(extra) > d + j:
            return None
        Wt = W + extra
        if len(set(Wt)) != p + d:
            continue
        if check_G(Wt, K, p) and check_B(Wt, secs, p):
            return K, m, secs, Z, Wt
    return None


def main():
    rng = random.Random(20261227)
    print("Satz 3: fast kollineare Spalten (b = 2), Konstruktion und exakte Pruefung")
    print("p d j var | reich #(m_k>2d) |Sec| (d+1)(p-1) |Z| | (B) (G) tau_W M_W")
    cases = [(p, d, j) for p in (7, 11, 13, 17, 19, 23, 29, 31)
             for d in (2, 3, 4) for j in range(1, d + 1)
             if p >= 2 * d + 2 and p >= d + 2 * j + 1]
    for p, d, j in cases:
        for variant in (0, 1):
            r = construct(p, d, j, variant, rng)
            if r is None:
                print(f"{p:2d} {d} {j} {variant}   | keine Konstruktion gefunden")
                continue
            K, m, secs, Z, W = r
            rich = [mk for mk in m if 2 * mk >= p + 2 * d]
            big = sum(1 for mk in m if mk > 2 * d)
            E = conflict_edges(W, secs, p)
            tau = min_vertex_cover(len(W), E, 2 * d)
            mw = max_matching(len(W), E, tau)
            print(f"{p:2d} {d} {j} {variant}   | {len(rich)} {big} {len(secs)} "
                  f"{(d + 1) * (p - 1)} {len(Z)} | ja ja {tau} {mw}")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
