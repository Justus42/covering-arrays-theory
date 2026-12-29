"""Satz Z2 (Zerfall bei delta = 2), Lemma Q. Nur Standardbibliothek.

Lemma Q: Eine quadratische Form Q auf E* = F_p^4, deren Einschraenkung auf jede
Ebene U_ab^perp = H_a cap H_b Rang <= 1 hat, hat selbst Rang <= 1.

(a) Spalte 0, p = 7, 11, 13: alle ternaeren Formen q auf H_0 mit Rang <= 1 auf
    allen p-1 Geraden H_0 cap H_b. Erwartet: Rang 2 kommt nicht vor; die Formen
    vom Rang 3 sind die Vielfachen einer einzigen Form q*; auf H_0 cap H_b ist
    q* = lambda * (u(k_b'))^2 mit k_b' = (0,1,2b,3b^2) (Tangente).
    Zusatz: k_0' und k_b' sind auf H_0 cap H_b nicht proportional.
(b) Lemma Q vollstaendig: p = 5 erschoepfend ueber alle p^10 Formen;
    p = 7 ueber Q|_{H_0} in der Liste aus (a) (dort ist (a) notwendig)
    und alle p^4 Fortsetzungen.
"""
import sys
from itertools import product


def inv(x, p):
    return pow(x % p, p - 2, p)


def rank_mod(M, p):
    M = [row[:] for row in M]
    n, m = len(M), len(M[0])
    r = 0
    for c in range(m):
        piv = next((i for i in range(r, n) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = inv(M[r][c], p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(n):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        r += 1
    return r


def kernel_basis(rows, n, p):
    """Basis des Loesungsraums von rows * x = 0 in F_p^n."""
    M = [list(r) for r in rows]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, len(M)) if M[i][c] % p), None)
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = inv(M[r][c], p)
        M[r] = [x * iv % p for x in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] % p:
                f = M[i][c]
                M[i] = [(x - f * y) % p for x, y in zip(M[i], M[r])]
        piv_cols.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free:
        v = [0] * n
        v[fc] = 1
        for i, pc in enumerate(piv_cols):
            v[pc] = (-M[i][fc]) % p
        basis.append(v)
    return basis


def kvec(a, p):
    return (1, a % p, a * a % p, a ** 3 % p)


# ternaere Form auf (u1,u2,u3): Koeffizienten (c11,c22,c33,c12,c13,c23)
def tern_val(c, u, p):
    c11, c22, c33, c12, c13, c23 = c
    u1, u2, u3 = u
    return (c11*u1*u1 + c22*u2*u2 + c33*u3*u3 + c12*u1*u2 + c13*u1*u3 + c23*u2*u3) % p


def gram2(val, b1, b2, p):
    """Gram-Matrix (g11,g12,g22) einer quadratischen Form auf <b1,b2>."""
    i2 = inv(2, p)
    g11 = val(b1)
    g22 = val(b2)
    s = tuple((x + y) % p for x, y in zip(b1, b2))
    g12 = (val(s) - g11 - g22) * i2 % p
    return g11, g12, g22


def column0(p):
    # Geraden l_b = H_0 cap H_b in Koordinaten (u1,u2,u3): u1 b + u2 b^2 + u3 b^3 = 0
    lines = []
    for b in range(1, p):
        B = kernel_basis([[b, b*b % p, b**3 % p]], 3, p)
        lines.append((b, B[0], B[1]))
    # lineare Gram-Abbildung: Form -> (g11,g12,g22) je Gerade (linear in c)
    unit = []
    for k in range(6):
        e = [0]*6
        e[k] = 1
        unit.append(e)
    lin = []
    for b, b1, b2 in lines:
        cols = [gram2(lambda u, c=e: tern_val(c, u, p), b1, b2, p) for e in unit]
        lin.append(cols)
    surv = []
    for c in product(range(p), repeat=6):
        ok = True
        for cols in lin:
            g11 = sum(ci*col[0] for ci, col in zip(c, cols)) % p
            g12 = sum(ci*col[1] for ci, col in zip(c, cols)) % p
            g22 = sum(ci*col[2] for ci, col in zip(c, cols)) % p
            if (g11*g22 - g12*g12) % p:
                ok = False
                break
        if ok:
            surv.append(c)
    i2 = inv(2, p)
    def mat(c):
        c11, c22, c33, c12, c13, c23 = c
        return [[c11, c12*i2 % p, c13*i2 % p], [c12*i2 % p, c22, c23*i2 % p], [c13*i2 % p, c23*i2 % p, c33]]
    by_rank = {0: [], 1: [], 2: [], 3: []}
    for c in surv:
        by_rank[rank_mod(mat(c), p)].append(c)
    r3 = by_rank[3]
    # alle Rang-3-Formen proportional?
    prop = True
    if r3:
        q0 = r3[0]
        k0 = next(i for i in range(6) if q0[i])
        for c in r3:
            lam = c[k0] * inv(q0[k0], p) % p
            if any((ci - lam*qi) % p for ci, qi in zip(c, q0)):
                prop = False
    # Tangentenpruefung fuer q* = r3[0]
    tang = None
    indep = True
    if r3:
        tang = True
        q = r3[0]
        for b, b1, b2 in lines:
            g11, g12, g22 = gram2(lambda u: tern_val(q, u, p), b1, b2, p)
            # Rang 1: q|_l = lambda * m^2, m = (m1, m2) auf Basis (b1,b2)
            # Kern von q|_l (Gram-Matrix) ist ker m
            # k_b' = (0,1,2b,3b^2) als Funktional u -> u1 + 2b u2 + 3b^2 u3
            kd = lambda u: (u[0] + 2*b*u[1] + 3*b*b*u[2]) % p
            m = (kd(b1), kd(b2))
            # q|_l proportional zu m^2 ?
            mm = (m[0]*m[0] % p, m[0]*m[1] % p, m[1]*m[1] % p)
            G = (g11, g12, g22)
            if rank_mod([list(G), list(mm)], p) > 1 or not any(mm):
                tang = False
            # k_0' = (0,1,0,0) -> Funktional u -> u1
            k0f = (b1[0] % p, b2[0] % p)
            if (k0f[0]*m[1] - k0f[1]*m[0]) % p == 0:
                indep = False
    print(f"(a) p={p} Spalte 0: {len(surv)} Formen (erwartet p^3+p-1={p**3+p-1}); "
          f"Rang 0/1/2/3: {len(by_rank[0])}/{len(by_rank[1])}/{len(by_rank[2])}/{len(by_rank[3])}; "
          f"Rang 3 proportional: {prop}; Tangente k_b': {tang}; k_0', k_b' unabhaengig: {indep}")
    assert len(by_rank[2]) == 0 and prop and len(by_rank[3]) == p - 1 and tang and indep
    return surv


def quat_val(Q, u, p):
    # Q = (q00,q11,q22,q33,q01,q02,q03,q12,q13,q23)
    q00, q11, q22, q33, q01, q02, q03, q12, q13, q23 = Q
    u0, u1, u2, u3 = u
    return (q00*u0*u0 + q11*u1*u1 + q22*u2*u2 + q33*u3*u3 + q01*u0*u1 + q02*u0*u2
            + q03*u0*u3 + q12*u1*u2 + q13*u1*u3 + q23*u2*u3) % p


def pair_lin(p):
    lin = []
    for a in range(p):
        for b in range(a + 1, p):
            B = kernel_basis([kvec(a, p), kvec(b, p)], 4, p)
            cols = []
            for k in range(10):
                e = [0]*10
                e[k] = 1
                cols.append(gram2(lambda u, c=e: quat_val(c, u, p), B[0], B[1], p))
            lin.append(cols)
    return lin


def rank4(Q, p):
    q00, q11, q22, q33, q01, q02, q03, q12, q13, q23 = Q
    i2 = inv(2, p)
    M = [[q00, q01*i2, q02*i2, q03*i2], [q01*i2, q11, q12*i2, q13*i2],
         [q02*i2, q12*i2, q22, q23*i2], [q03*i2, q13*i2, q23*i2, q33]]
    return rank_mod([[x % p for x in r] for r in M], p)


def check(Q, lin, p):
    for cols in lin:
        g11 = sum(ci*col[0] for ci, col in zip(Q, cols)) % p
        g12 = sum(ci*col[1] for ci, col in zip(Q, cols)) % p
        g22 = sum(ci*col[2] for ci, col in zip(Q, cols)) % p
        if (g11*g22 - g12*g12) % p:
            return False
    return True


def lemma_q_full(p, surv0):
    lin = pair_lin(p)
    # Reihenfolge: Paare mit Spalte 0 zuerst sind durch surv0 schon erfuellt;
    # pruefe trotzdem alle
    cnt = 0
    ranks = {}
    if surv0 is None:
        it = product(range(p), repeat=10)
    else:
        # Q|_{H_0}: u0 = 0 -> Koeffizienten (q11,q22,q33,q12,q13,q23) = ternaere Form
        def gen():
            for c in surv0:
                c11, c22, c33, c12, c13, c23 = c
                for q00, q01, q02, q03 in product(range(p), repeat=4):
                    yield (q00, c11, c22, c33, q01, q02, q03, c12, c13, c23)
        it = gen()
    for Q in it:
        if check(Q, lin, p):
            cnt += 1
            r = rank4(Q, p)
            ranks[r] = ranks.get(r, 0) + 1
    print(f"(b) p={p} Lemma Q: {cnt} Formen mit Rang <= 1 auf allen U_ab^perp "
          f"(erwartet p^4={p**4}); Rangverteilung {dict(sorted(ranks.items()))}")
    if p >= 7:
        assert cnt == p**4 and set(ranks) <= {0, 1}
    else:
        print(f"    p={p}: Lemma Q falsch (Beweis braucht p >= 7: Kegelschnitt durch p-1 >= 5 Punkte)")


if __name__ == "__main__":
    ps = [int(x) for x in sys.argv[1:]] or [7, 11, 13]
    surv = {}
    for p in ps:
        surv[p] = column0(p)
    lemma_q_full(5, None)
    for p in (7,):
        if p in surv:
            lemma_q_full(p, surv[p])
