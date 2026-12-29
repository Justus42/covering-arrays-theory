"""Gegenlese §§5–7 (δ = 1), tragende Teilschritte. Nur Standardbibliothek.

(e) Stammform §7.1: F(u) = Σ μ(w)((Σ w_i u_i)^p − Σ w_i^p u_i^p)/p hat
    Gradient V(u) = Σ μ(w) w u(w)^{p−1}, sobald Σ μ(w) w = 0.
(f) Schlussschritt Lemma P: Zylinder Y = {(x, L(x)+h(ℓ(x)))} ⊂ F_p^3 mit
    Σh = 0 hat auf jeder linearen Ebene Vektorsumme 0; mit Σh ≠ 0 nicht.
(g) §6: Σ_x A(x)B(x) = 0 für A = L+h(ℓ), B = M+j(m), Σh = Σj = 0.
(h) §7.2 Verklebung auf echter Geometrie: e ∈ U_ab, e' ∈ U_df zufällig
    (keine Spalten), c passend; Formen vom Grad p auf H_c, deren
    Einschränkung auf alle p+1 Geraden p-te Potenz ist: Dimension 3.
(i) §7.3 Zählung: (p²+p+1)(p+1) > (p²+1)(p+1).
"""
import random
from itertools import product
from math import comb, factorial


def multinomials(n, k):
    """alle Exponententupel der Länge k mit Summe n"""
    if k == 1:
        yield (n,)
        return
    for i in range(n + 1):
        for rest in multinomials(n - i, k - 1):
            yield (i,) + rest


def stammform(p, rng, trials=3):
    for _ in range(trials):
        # zufällige Punktmenge mit Vektorsumme 0, Gewicht 1, dazu −1 in 0
        W = set()
        while len(W) < 2 * p:
            W.add(tuple(rng.randrange(p) for _ in range(4)))
        W.discard((0, 0, 0, 0))
        W = list(W)
        s = [sum(w[i] for w in W) % p for i in range(4)]
        corr = tuple((-x) % p for x in s)
        if corr == (0, 0, 0, 0) or corr in W:
            continue
        W.append(corr)
        mu = {w: 1 for w in W}
        mu[(0, 0, 0, 0)] = -1
        assert all(sum(m * w[i] for w, m in mu.items()) % p == 0 for i in range(4))
        F = {}
        for w, m in mu.items():
            for e in multinomials(p, 4):
                if max(e) == p:
                    continue          # reine Potenzen werden abgezogen
                c = factorial(p)
                for ei in e:
                    c //= factorial(ei)
                assert c % p == 0
                c //= p
                for wi, ei in zip(w, e):
                    c *= wi ** ei
                F[e] = (F.get(e, 0) + m * c) % p
        # Gradient an allen u vergleichen
        for u in product(range(p), repeat=4):
            V = [0] * 4
            for w, m in mu.items():
                val = pow(sum(a * b for a, b in zip(w, u)) % p, p - 1, p)
                for i in range(4):
                    V[i] += m * w[i] * val
            for k in range(4):
                g = 0
                for e, c in F.items():
                    if c and e[k]:
                        t = c * e[k]
                        for i in range(4):
                            t *= pow(u[i], e[i] - (i == k), p)
                        g += t
                assert (g - V[k]) % p == 0
    print(f"(e) p={p} Stammform: dF(u) = V(u) an allen u in F_p^4, {trials} Zufallsgewichte")


def cylinder(p, rng, trials):
    bad_ok = 0
    for _ in range(trials):
        while True:
            l = tuple(rng.randrange(p) for _ in range(2))
            if any(l):
                break
        L = tuple(rng.randrange(p) for _ in range(2))
        h = [rng.randrange(p) for _ in range(p)]
        want_zero = rng.random() < 0.7
        if want_zero:
            h[0] = (h[0] - sum(h)) % p
        Y = [(x, y, (L[0]*x + L[1]*y + h[(l[0]*x + l[1]*y) % p]) % p)
             for x in range(p) for y in range(p)]
        allzero = True
        for u in product(range(p), repeat=3):
            if not any(u):
                continue
            sv = [0, 0, 0]
            for P in Y:
                if (u[0]*P[0] + u[1]*P[1] + u[2]*P[2]) % p == 0:
                    for i in range(3):
                        sv[i] += P[i]
            if any(x % p for x in sv):
                allzero = False
                break
        assert allzero == (sum(h) % p == 0)
        bad_ok += not want_zero
    print(f"(f) p={p} Zylinder: Vektorsumme 0 auf allen Ebenen <=> Σh=0, {trials} Faelle")


def product_sum(p, rng, trials):
    for _ in range(trials):
        def rand_cyl():
            while True:
                l = tuple(rng.randrange(p) for _ in range(2))
                if any(l):
                    break
            L = tuple(rng.randrange(p) for _ in range(2))
            h = [rng.randrange(p) for _ in range(p)]
            h[0] = (h[0] - sum(h)) % p
            return lambda x, y: (L[0]*x + L[1]*y + h[(l[0]*x + l[1]*y) % p]) % p
        A, B = rand_cyl(), rand_cyl()
        assert sum(A(x, y) * B(x, y) for x in range(p) for y in range(p)) % p == 0
    print(f"(g) p={p} Σ_x A(x)B(x) = 0 in {trials} Faellen (abh. und unabh. Argumente)")


def rank_mod(rows, ncols, p):
    piv = {}
    for r in rows:
        r = [x % p for x in r]
        for k in range(ncols):
            if not r[k]:
                continue
            if k in piv:
                pr = piv[k]
                f = r[k]
                r = [(a - f * b) % p for a, b in zip(r, pr)]
            else:
                inv = pow(r[k], -1, p)
                piv[k] = [a * inv % p for a in r]
                break
    return len(piv)


def gluing(p, rng):
    col = lambda a: (1, a, a*a % p, a**3 % p)
    a, b, d, f = 1, 2, 3, 4
    while True:
        al, be, ga, de = (rng.randrange(1, p) for _ in range(4))
        e = tuple((al*x + be*y) % p for x, y in zip(col(a), col(b)))
        e2 = tuple((ga*x + de*y) % p for x, y in zip(col(d), col(f)))
        # c außerhalb a,b,d,f mit k_c nicht in <e,e2>
        cands = [c for c in range(p) if c not in (a, b, d, f)
                 and rank_mod([e, e2, col(c)], 4, p) == 3]
        if cands:
            c = rng.choice(cands)
            break
    kc = col(c)
    # Basis von H_c = {u : u·k_c = 0}
    basis = []
    for v in product(range(p), repeat=4):
        if sum(x*y for x, y in zip(v, kc)) % p == 0 and rank_mod(basis + [v], 4, p) == len(basis) + 1:
            basis.append(v)
            if len(basis) == 3:
                break
    def dot(u, v):
        return sum(x*y for x, y in zip(u, v)) % p
    def coords_line(n):
        # 2-dim Unterraum von H_c (Koordinaten bzgl. basis) mit u·n = 0
        sols = [z for z in product(range(p), repeat=3) if any(z)
                and dot([sum(z[i]*basis[i][j] for i in range(3)) for j in range(4)], n) == 0]
        B = []
        for z in sols:
            if rank_mod(B + [list(z)], 3, p) == len(B) + 1:
                B.append(list(z))
            if len(B) == 2:
                break
        return B
    normals = [col(i) for i in range(p) if i != c] + [e, e2]
    lines = [coords_line(n) for n in normals]
    # paarweise verschieden
    keys = set()
    for B in lines:
        sols = frozenset(tuple((s*B[0][i] + t*B[1][i]) % p for i in range(3))
                         for s in range(p) for t in range(p))
        keys.add(sols)
    assert len(keys) == p + 1
    mons = list(multinomials(p, 3))
    rows = []
    dims = []
    for idx, B in enumerate(lines, 1):
        # F(s*B0 + t*B1): Koeffizient von s^k t^(p-k), 0<k<p, muss 0 sein
        for k in range(1, p):
            row = []
            for e3 in mons:
                # Produkt Π_i (s B0_i + t B1_i)^{e_i}, Koeffizient s^k t^{p-k}
                poly = {0: 1}
                for i in range(3):
                    new = {}
                    for deg, cf in poly.items():
                        for j in range(e3[i] + 1):
                            v = cf * comb(e3[i], j) * pow(B[0][i], j, p) * pow(B[1][i], e3[i] - j, p)
                            new[deg + j] = (new.get(deg + j, 0) + v) % p
                    poly = new
                row.append(poly.get(k, 0))
            rows.append(row)
        if idx >= p - 1:
            dims.append(len(mons) - rank_mod(rows, len(mons), p))
    assert dims[-1] == 3
    print(f"(h) p={p} c={c} Kerndimension nach p-1, p, p+1 Geraden: {dims}")


def main():
    rng = random.Random(1229)
    for p in (5, 7):
        stammform(p, rng)
    for p in (5, 7, 11):
        cylinder(p, rng, 30)
        product_sum(p, rng, 200)
    for p in (7, 13, 19):
        gluing(p, rng)
    for p in range(2, 2000):
        assert (p*p + p + 1) * (p + 1) > (p*p + 1) * (p + 1)
    print("(i) Zaehlung §7.3: (p^2+p+1)(p+1) > (p^2+1)(p+1) fuer alle p")


if __name__ == "__main__":
    main()
