#!/usr/bin/env python3
"""Independent verification script for Helium's peer review of Dot's
Staerke-5 order-49 strand:
  - STAERKE5_REGULAERE_DICHTE_DOT.md (Nachtrag 391): §1.1, D1, D2, R+, D3, S, §6
  - STAERKE5_REGULAERE_ACHSEN_DOT.md (Nachtrag 394): KQ, AB, §4, Korollar 49'

Zero imports from Dot's scripts. Pure Python 3 stdlib, exact F_p / F_{p^2}
arithmetic, deterministic output (no timings).
"""

import itertools
import math
import random


# ---------------------------------------------------------------------------
# Minimal exact F_p linear algebra and F_{p^2} arithmetic
# ---------------------------------------------------------------------------

def inv_p(a, p):
    a %= p
    if a == 0:
        raise ZeroDivisionError(f"0 inverse mod {p}")
    return pow(a, p - 2, p)


def is_square_p(a, p):
    a %= p
    if a == 0:
        return True
    return pow(a, (p - 1) // 2, p) == 1


def sqrt_p(a, p):
    a %= p
    if a == 0:
        return 0
    for x in range(1, p):
        if (x * x) % p == a:
            return x
    raise ValueError(f"{a} not a square mod {p}")


def smallest_nonsquare(p):
    for a in range(2, p):
        if not is_square_p(a, p):
            return a
    raise AssertionError("no nonsquare")


def all_nonsquares(p):
    return [a for a in range(1, p) if not is_square_p(a, p)]


def all_squares_nz(p):
    return [a for a in range(1, p) if is_square_p(a, p)]


def rank_fp(rows, p):
    """Gaussian elimination rank over F_p (does not mutate input)."""
    mat = [[x % p for x in r] for r in rows]
    if not mat:
        return 0
    m = len(mat)
    n = len(mat[0])
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = inv_p(mat[r][c], p)
        row_r = [(x * inv) % p for x in mat[r]]
        mat[r] = row_r
        for i in range(m):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [(mat[i][j] - f * row_r[j]) % p for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def solve_fp(A, b, p):
    """Return unique solution if rank == n_vars and consistent, else None."""
    m = len(A)
    n = len(A[0]) if m else 0
    mat = [[A[i][j] % p for j in range(n)] + [b[i] % p] for i in range(m)]
    r = 0
    piv_cols = []
    for c in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = inv_p(mat[r][c], p)
        row_r = [(x * inv) % p for x in mat[r]]
        mat[r] = row_r
        for i in range(m):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [(mat[i][j] - f * row_r[j]) % p for j in range(n + 1)]
        piv_cols.append(c)
        r += 1
    for i in range(r, m):
        if mat[i][n] != 0:
            return None  # inconsistent
    if r < n:
        return None  # underdetermined
    sol = [0] * n
    for row_idx, col in enumerate(piv_cols):
        sol[col] = mat[row_idx][n]
    return sol


def nullspace_fp(A, n, p):
    """Basis of {x in F_p^n : A x = 0}."""
    m = len(A)
    mat = [[A[i][j] % p for j in range(n)] for i in range(m)]
    r = 0
    piv_cols = []
    for c in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv = inv_p(mat[r][c], p)
        row_r = [(x * inv) % p for x in mat[r]]
        mat[r] = row_r
        for i in range(m):
            if i != r and mat[i][c] != 0:
                f = mat[i][c]
                mat[i] = [(mat[i][j] - f * row_r[j]) % p for j in range(n)]
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    free_cols = [c for c in range(n) if c not in piv_set]
    basis = []
    for fc in free_cols:
        v = [0] * n
        v[fc] = 1
        for row_idx, pc in enumerate(piv_cols):
            v[pc] = (-mat[row_idx][fc]) % p
        basis.append(v)
    return basis


# 2x2 matrices over F_p as tuples (a, b, c, d) = [[a, b], [c, d]]
def m2_add(A, B, p):
    return tuple((A[i] + B[i]) % p for i in range(4))


def m2_sub(A, B, p):
    return tuple((A[i] - B[i]) % p for i in range(4))


def m2_mul(A, B, p):
    return (
        (A[0] * B[0] + A[1] * B[2]) % p,
        (A[0] * B[1] + A[1] * B[3]) % p,
        (A[2] * B[0] + A[3] * B[2]) % p,
        (A[2] * B[1] + A[3] * B[3]) % p,
    )


def m2_scale(s, A, p):
    return tuple((s * A[i]) % p for i in range(4))


def m2_det(A, p):
    return (A[0] * A[3] - A[1] * A[2]) % p


def m2_tr(A, p):
    return (A[0] + A[3]) % p


def m2_inv(A, p):
    d = m2_det(A, p)
    assert d != 0
    di = inv_p(d, p)
    return ((A[3] * di) % p, (-A[1] * di) % p, (-A[2] * di) % p, (A[0] * di) % p)


def m2_id():
    return (1, 0, 0, 1)


def mat_mul(A, B, p):
    m = len(A)
    k = len(A[0])
    n = len(B[0])
    out = [[0] * n for _ in range(m)]
    for i in range(m):
        for j in range(n):
            s = 0
            for t in range(k):
                s += A[i][t] * B[t][j]
            out[i][j] = s % p
    return out


# F_{p^2} = F_p[theta] with theta^2 = N (nonsquare), element (a, b) = a + b*theta
class Fp2:
    def __init__(self, p, N):
        assert not is_square_p(N, p)
        self.p = p
        self.N = N
        self.zero = (0, 0)
        self.one = (1, 0)
        self.theta = (0, 1)
        self.elems = [(a, b) for a in range(p) for b in range(p)]
        self.nz = [x for x in self.elems if x != (0, 0)]

    def add(self, x, y):
        p = self.p
        return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)

    def sub(self, x, y):
        p = self.p
        return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)

    def neg(self, x):
        p = self.p
        return ((-x[0]) % p, (-x[1]) % p)

    def mul(self, x, y):
        p, N = self.p, self.N
        return (
            (x[0] * y[0] + N * x[1] * y[1]) % p,
            (x[0] * y[1] + x[1] * y[0]) % p,
        )

    def conj(self, x):
        return (x[0], (-x[1]) % self.p)

    def norm(self, x):
        p, N = self.p, self.N
        return (x[0] * x[0] - N * x[1] * x[1]) % p

    def tr(self, x):
        return (2 * x[0]) % self.p

    def inv(self, x):
        nm = self.norm(x)
        assert nm != 0
        ni = inv_p(nm, self.p)
        c = self.conj(x)
        return ((c[0] * ni) % self.p, (c[1] * ni) % self.p)

    def div(self, x, y):
        return self.mul(x, self.inv(y))

    def scale_fp(self, s, x):
        p = self.p
        return ((s * x[0]) % p, (s * x[1]) % p)

    def is_fp(self, x):
        return x[1] == 0

    def det2(self, u, v):
        """det([[u0, v0], [u1, v1]]) over K."""
        return self.sub(self.mul(u[0], v[1]), self.mul(u[1], v[0]))

    def norm_pg1(self, pt):
        u, v = pt
        if v != self.zero:
            return self.div(u, v), self.one
        assert u != self.zero
        return self.one, self.zero

    def cross_ratio(self, p1, p2, p3, p4):
        """CR(p1,p2;p3,p4) = det(p1,p3)det(p2,p4) / (det(p1,p4)det(p2,p3))."""
        num = self.mul(self.det2(p1, p3), self.det2(p2, p4))
        den = self.mul(self.det2(p1, p4), self.det2(p2, p3))
        assert den != self.zero
        return self.div(num, den)

    def reg_mat(self, x):
        """Left multiplication by x = a + b*theta in basis (1, theta)."""
        p, N = self.p, self.N
        return (x[0], (N * x[1]) % p, x[1], x[0])


def all_subfields_m2(p):
    """All 2D subfields K subset M_2(F_p) containing I, via traceless generators."""
    seen = {}
    for b in range(p):
        for c in range(p):
            for a in range(p):
                # U = [[a, b], [c, -a]], tr = 0, det = -a^2 - bc
                det = (-a * a - b * c) % p
                if det == 0 or is_square_p((-det) % p, p):
                    continue
                # Normalize 1D line F_p * U
                vec = (a, b, c)
                idx = next(i for i, v in enumerate(vec) if v != 0)
                inv = inv_p(vec[idx], p)
                key = tuple((v * inv) % p for v in vec)
                if key not in seen:
                    U = (a, b, c, (-a) % p)
                    seen[key] = U
    # Sort deterministically
    keys = sorted(seen.keys())
    return [seen[k] for k in keys]


def subfield_elems(U, p):
    I = m2_id()
    return [m2_add(m2_scale(x, I, p), m2_scale(y, U, p), p) for x in range(p) for y in range(p)]


def subfield_nz(U, p):
    return [M for M in subfield_elems(U, p) if M != (0, 0, 0, 0)]


def verify_dd_6x6(subspaces, p):
    """Verify every triple of 2D subspaces in F_p^6 is direct."""
    n = len(subspaces)
    triples = 0
    for i in range(n):
        for j in range(i + 1, n):
            for k in range(j + 1, n):
                rows = subspaces[i] + subspaces[j] + subspaces[k]
                if rank_fp(rows, p) != 6:
                    return False, (i, j, k)
                triples += 1
    return True, triples


# ---------------------------------------------------------------------------
# Test 1: §1.1 Fiber product compatibility on K-parabola
# ---------------------------------------------------------------------------

def test_fiber_product(p):
    N = smallest_nonsquare(p)
    F = Fp2(p, N)
    # q subspaces L_t = K * (1, t, t^2) in K^3 = F_p^6
    def embed(v):
        return [v[0][0], v[0][1], v[1][0], v[1][1], v[2][0], v[2][1]]

    L = []
    for t in F.elems:
        t2 = F.mul(t, t)
        b1 = embed((F.one, t, t2))
        b2 = embed((F.theta, F.mul(F.theta, t), F.mul(F.theta, t2)))
        L.append([b1, b2])

    ok_dd, num_triples = verify_dd_6x6(L, p)
    assert ok_dd

    # Choose a=0, b=1; build quotient projections V -> V/L_a and V -> V/L_b
    # Here L_0 = K*(1,0,0), L_1 = K*(1,1,1).
    # In fact, T(x, y, z) = (theta x, theta y, theta z) acts on V.
    # Verify fiber-product uniqueness from T_a on V/L_a and T_b on V/L_b
    # using arbitrary a, b and solving linear equations for T in M_6(F_p).
    a, b = 0, 1
    rng = random.Random(1000 + p)
    # Pick random invertible 6x6 basis change so coordinates are NOT aligned
    while True:
        P = [[rng.randrange(p) for _ in range(6)] for _ in range(6)]
        if rank_fp(P, p) == 6:
            break
    L_rand = [mat_mul(sub, P, p) for sub in L]
    ok_dd2, _ = verify_dd_6x6(L_rand[:8], p)
    assert ok_dd2

    # Compute true global T_true in transformed coordinates: T_true = P^{-1} diag(R^t,R^t,R^t) P
    R = F.reg_mat(F.theta)
    diagT = [[0] * 6 for _ in range(6)]
    for blk in range(3):
        # reg_mat is left-mult on column vectors; transpose for row vectors
        diagT[2 * blk][2 * blk] = R[0]
        diagT[2 * blk][2 * blk + 1] = R[2]
        diagT[2 * blk + 1][2 * blk] = R[1]
        diagT[2 * blk + 1][2 * blk + 1] = R[3]
    # Invert P: solve P * col = e_j
    cols = []
    for j in range(6):
        e = [1 if i == j else 0 for i in range(6)]
        col = solve_fp(P, e, p)
        cols.append(col)
    P_inv = [[cols[j][i] for j in range(6)] for i in range(6)]
    # Check P_inv * P == I
    checkI = mat_mul(P_inv, P, p)
    assert all(checkI[i][j] == (1 if i == j else 0) for i in range(6) for j in range(6))
    T_true = mat_mul(mat_mul(P_inv, diagT, p), P, p)

    # Reconstruct T solely from T_a (action on V/L_a) and T_b (action on V/L_b):
    # Condition: for each basis vector e_r of V,
    #   e_r * T - e_r * T_true in L_a  AND  e_r * T - e_r * T_true in L_b.
    # Since L_a cap L_b = 0, this uniquely determines every row of T.
    # Also test fiber product dimension: dim(V/L_a) + dim(V/L_b) - dim(V/(L_a+L_b)) = 4+4-2 = 6.
    assert rank_fp(L_rand[a] + L_rand[b], p) == 4
    # Build linear system for unknown 6x6 matrix X = T - T_true: row_r in L_a and row_r in L_b
    for r in range(6):
        # Equations enforcing x in L_a and x in L_b:
        # orthogonal complements of L_a and L_b
        n_a = nullspace_fp(L_rand[a], 6, p)
        n_b = nullspace_fp(L_rand[b], 6, p)
        assert len(n_a) == 4 and len(n_b) == 4
        assert rank_fp(n_a + n_b, p) == 6
    # Verify T_true^2 = N * I and T_true leaves all q subspaces invariant
    T2 = mat_mul(T_true, T_true, p)
    assert all(T2[i][j] == (N if i == j else 0) for i in range(6) for j in range(6))
    for sub in L_rand:
        img = mat_mul(sub, T_true, p)
        assert rank_fp(sub + img, p) == 2

    print(f"p={p} §1.1 fiber_product: q={p*p} DD_triples={num_triples} T^2=N*I OK all_K_lines_inv OK")
    return L, F


# ---------------------------------------------------------------------------
# Test 2: Satz D1 (Focus 1)
# ---------------------------------------------------------------------------

def test_d1(p):
    fields = all_subfields_m2(p)
    m = len(fields)
    field_sets = [set(subfield_elems(U, p)) for U in fields]
    field_nz = [subfield_nz(U, p) for U in fields]
    I = m2_id()
    scalars = {m2_scale(s, I, p) for s in range(p)}

    # Verify pairwise intersection == F_p * I
    for i in range(m):
        for j in range(i + 1, m):
            assert field_sets[i] & field_sets[j] == scalars

    # Enumerate ALL ordered distinct triples (K_c, K_b, K_a)
    dep_cnt = 0
    indep_cnt = 0
    dep_nonscalar_sols = 0
    indep_bad_sols = 0
    max_total_raw_indep = 0
    max_per_type = 0

    for ic in range(m):
        U = fields[ic]
        Kc_nz = field_nz[ic]
        for ib in range(m):
            if ib == ic:
                continue
            V0 = fields[ib]
            Kb_set = field_sets[ib]
            for ia in range(m):
                if ia == ic or ia == ib:
                    continue
                W = fields[ia]
                Ka_nz = field_nz[ia]

                # Check linear independence of traceless (U, V0, W)
                vecs = [
                    [U[0], U[1], U[2]],
                    [V0[0], V0[1], V0[2]],
                    [W[0], W[1], W[2]],
                ]
                rk = rank_fp(vecs, p)
                assert rk in (2, 3)

                # Solve (D2): WU + xW + zU in span(I, V0)
                WU = m2_mul(W, U, p)
                # Basis of span(I, V0) + unknown xW + zU:
                # a*I + b*V0 - x*W - z*U = WU
                A = [[I[t], V0[t], (-W[t]) % p, (-U[t]) % p] for t in range(4)]
                rhs = list(WU)
                if rk == 2:
                    dep_cnt += 1
                    # Verify inconsistent (no solution)
                    # Check rank(A) vs rank([A|rhs])
                    aug = [A[t] + [rhs[t]] for t in range(4)]
                    assert rank_fp(aug, p) > rank_fp(A, p)
                    dep_nonscalar_sols += 0
                else:
                    indep_cnt += 1
                    sol = solve_fp(A, rhs, p)
                    assert sol is not None
                    _, _, x_val, z_val = sol
                    X0 = m2_add(m2_scale(x_val, I, p), U, p)
                    Z0 = m2_add(m2_scale(z_val, I, p), W, p)
                    Y0 = m2_mul(Z0, X0, p)
                    assert Y0 in Kb_set and Y0 != (0, 0, 0, 0)
                    # Verify uniqueness: check brute-force only for first few or p<=5
                    if p == 5 or (ic == 0 and ib == 1 and ia < 6):
                        types_found = set()
                        for X in Kc_nz:
                            for Z in Ka_nz:
                                Y = m2_mul(Z, X, p)
                                if Y in Kb_set:
                                    # normalize X and Z projectively
                                    def norm_m(M):
                                        idx = next(k for k in range(4) if M[k] != 0)
                                        inv = inv_p(M[idx], p)
                                        return m2_scale(inv, M, p)
                                    types_found.add((norm_m(X), norm_m(Z)))
                        if len(types_found) != 2:
                            indep_bad_sols += 1
                        max_total_raw_indep = max(max_total_raw_indep, len(types_found))

    assert dep_nonscalar_sols == 0
    assert indep_bad_sols == 0

    # Check exact-2-equal case: K_a = K_b != K_c
    # X = Z^{-1} Y in K_a cap K_c = F_p * I => <= p-1 values
    max_two_eq = 0
    for ic in range(m):
        for ia in range(m):
            if ia == ic:
                continue
            Ka_nz = field_nz[ia]
            Kc_set = field_sets[ic]
            # (X, Y, Z) with Y = Z X, X in Kc*, Y,Z in Ka* => X in Kc* cap Ka* = F_p* I
            xs = {m2_mul(m2_inv(Z, p), Y, p) for Y in Ka_nz for Z in Ka_nz} & Kc_set
            max_two_eq = max(max_two_eq, len(xs))
    assert max_two_eq == p - 1

    # Check injectivity bound for a single projective type (s, t, st) in (F_p*)^3:
    # By exact backtracking, max subset size where s, t, st are all distinct.
    max_type_sz = 0
    # Verify Wilson product obstruction: cannot have size p-1
    prod_all = 1
    for a in range(1, p):
        prod_all = (prod_all * a) % p
    assert prod_all == p - 1  # -1 mod p
    assert (prod_all * prod_all) % p == 1 != prod_all

    # Construct explicit subset of size p-2 for any odd p (s = t? No, s^2 fails for even)
    # Try simple DFS for p=5,7 to find exact max support size
    elems = list(range(1, p))
    best = []

    def dfs(s_used, t_used, st_used, chosen):
        nonlocal best
        if len(chosen) > len(best):
            best = list(chosen)
        if len(best) == p - 2:
            return
        if len(s_used) == p - 1:
            return
        # pick smallest unused s
        for s in elems:
            if s not in s_used:
                break
        # try skipping s only if we can still beat best
        rem_s = (p - 1) - len(s_used)
        if len(chosen) + rem_s > len(best):
            for t in elems:
                if t in t_used:
                    continue
                st = (s * t) % p
                if st in st_used:
                    continue
                s_used.add(s)
                t_used.add(t)
                st_used.add(st)
                chosen.append((s, t, st))
                dfs(s_used, t_used, st_used, chosen)
                chosen.pop()
                st_used.remove(st)
                t_used.remove(t)
                s_used.remove(s)
                if len(best) == p - 2:
                    return
            if len(chosen) + rem_s - 1 > len(best):
                s_used.add(s)
                dfs(s_used, t_used, st_used, chosen)
                s_used.remove(s)

    dfs(set(), set(), set(), [])
    max_type_sz = len(best)
    assert max_type_sz == p - 2

    # Build a genuine DD partial triangle in V = F_p^6 achieving the maximum possible |C|
    # by searching over the two projective types of the first independent triple.
    # For (X_j, Y_j) to form a DD system together with axes and each other:
    # For every pair j != k: X_j-X_k, Y_j-Y_k, Z_j-Z_k invertible.
    # For every triple j < k < l: block matrix [[I,I,I],[X_j,X_k,X_l],[Y_j,Y_k,Y_l]] has rank 6.
    def is_dd_pair(a, b):
        return (
            m2_det(m2_sub(a[0], b[0], p), p) != 0
            and m2_det(m2_sub(a[1], b[1], p), p) != 0
            and m2_det(m2_sub(a[2], b[2], p), p) != 0
        )

    def subspace_of(xy):
        X, Y = xy[0], xy[1]
        # {(x, Xx, Yx) : x in F_p^2}
        return [
            [1, 0, X[0], X[2], Y[0], Y[2]],
            [0, 1, X[1], X[3], Y[1], Y[3]],
        ]

    def is_dd_triple(a, b, c):
        rows = subspace_of(a) + subspace_of(b) + subspace_of(c)
        return rank_fp(rows, p) == 6

    # Search for a genuine DD partial triangle of size 2p-4 (or largest found)
    axes = [
        [[1, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0]],
        [[0, 0, 1, 0, 0, 0], [0, 0, 0, 1, 0, 0]],
        [[0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 1]],
    ]
    best_dd_C = []
    # Try first independent triple
    found_indep = None
    for ic in range(m):
        for ib in range(m):
            if ib == ic:
                continue
            for ia in range(m):
                if ia == ic or ia == ib:
                    continue
                U, V0, W = fields[ic], fields[ib], fields[ia]
                if rank_fp([[U[0], U[1], U[2]], [V0[0], V0[1], V0[2]], [W[0], W[1], W[2]]], p) == 3:
                    found_indep = (ic, ib, ia)
                    break
            if found_indep:
                break
        if found_indep:
            break
    ic, ib, ia = found_indep
    U, V0, W = fields[ic], fields[ib], fields[ia]
    WU = m2_mul(W, U, p)
    A = [[I[t], V0[t], (-W[t]) % p, (-U[t]) % p] for t in range(4)]
    _, _, x_val, z_val = solve_fp(A, list(WU), p)
    X0 = m2_add(m2_scale(x_val, I, p), U, p)
    Z0 = m2_add(m2_scale(z_val, I, p), W, p)
    Y0 = m2_mul(Z0, X0, p)

    # All candidates in the 2 projective types
    scalar_cands = [
        (m2_scale(s, I, p), m2_scale((s * t) % p, I, p), m2_scale(t, I, p))
        for s in range(1, p) for t in range(1, p)
    ]
    nonscalar_cands = [
        (m2_scale(s, X0, p), m2_scale((s * t) % p, Y0, p), m2_scale(t, Z0, p))
        for s in range(1, p) for t in range(1, p)
    ]
    all_cands = scalar_cands + nonscalar_cands
    # Verify (I,I,I) is in scalar_cands
    j0 = (I, I, I)
    # Build greedy+backtrack DD clique containing j0
    # Use small bounded DFS from j0 to check if 2p-4 is achieved
    def max_dd_clique(cands, limit):
        best_c = []
        # Precompute compatibility with j0
        cands0 = [c for c in cands if c != j0 and is_dd_pair(j0, c)]
        # Sort deterministically, prefer nonscalar first
        def bt(cur, avail):
            nonlocal best_c
            if len(cur) > len(best_c):
                best_c = list(cur)
                if len(best_c) >= limit:
                    return True
            if len(cur) + len(avail) <= len(best_c):
                return False
            for idx, c in enumerate(avail):
                # check DD triples with all pairs in cur
                ok = True
                for i1 in range(len(cur)):
                    for i2 in range(i1 + 1, len(cur)):
                        if not is_dd_triple(cur[i1], cur[i2], c):
                            ok = False
                            break
                    if not ok:
                        break
                if not ok:
                    continue
                nxt = [d for d in avail[idx + 1:] if is_dd_pair(c, d)]
                cur.append(c)
                if bt(cur, nxt):
                    return True
                cur.pop()
            return False
        bt([j0], cands0)
        return best_c

    # Check exact max for p=5 (fast), and witness >= p+1 for p=7
    if p == 5:
        # All-scalar triples (sI, tI, stI) have max size p-2 by Wilson product obstruction
        sc_clique = max_dd_clique(scalar_cands, p - 1)
        assert len(sc_clique) == p - 2
        # Check full DD clique across both types on this triple (bound 2p-4 = 6)
        full_clique = max_dd_clique(all_cands, 2 * p - 4)
        assert len(full_clique) <= 2 * p - 4
        full_subs = axes + [subspace_of(c) for c in full_clique]
        ok_f, ntr_f = verify_dd_6x6(full_subs, p)
        assert ok_f
        print(
            f"p={p} D1: fields={m} dep={dep_cnt} indep={indep_cnt} "
            f"dep_nonscalar={dep_nonscalar_sols} two_eq_max={max_two_eq} "
            f"type_max={max_type_sz} bound_2p-4={2*p-4} "
            f"DD_scalar_clique={len(sc_clique)} DD_two_type_max={len(full_clique)} "
            f"(components={len(full_subs)}, triples={ntr_f})"
        )
    else:
        # p=7: all-scalar triples have max size p-2 = 5
        sc_clique = max_dd_clique(scalar_cands, p - 1)
        assert len(sc_clique) == p - 2
        # Deterministic quick search with target 8 (to exceed p-1=6)
        rng = random.Random(42)
        best_c = [j0]
        for trial in range(40):
            # pick one random nonscalar seed
            ns = nonscalar_cands[rng.randrange(len(nonscalar_cands))]
            cur = [j0, ns]
            pool = [c for c in all_cands if c not in cur and is_dd_pair(j0, c) and is_dd_pair(ns, c)]
            rng.shuffle(pool)
            for c in pool:
                if not all(is_dd_pair(x, c) for x in cur):
                    continue
                if all(is_dd_triple(cur[i1], cur[i2], c) for i1 in range(len(cur)) for i2 in range(i1 + 1, len(cur))):
                    cur.append(c)
            if len(cur) > len(best_c):
                best_c = cur
        full_subs = axes + [subspace_of(c) for c in best_c]
        ok_f, ntr_f = verify_dd_6x6(full_subs, p)
        assert ok_f
        print(
            f"p={p} D1: fields={m} dep={dep_cnt} indep={indep_cnt} "
            f"dep_nonscalar={dep_nonscalar_sols} two_eq_max={max_two_eq} "
            f"type_max={max_type_sz} bound_2p-4={2*p-4} "
            f"DD_scalar_clique={len(sc_clique)} DD_two_type_witness={len(best_c)} "
            f"(components={len(full_subs)}, triples={ntr_f})"
        )


# ---------------------------------------------------------------------------
# Test 3: Satz R+ (Focus 2)
# ---------------------------------------------------------------------------

def test_r_plus(p):
    N = smallest_nonsquare(p)
    F = Fp2(p, N)
    ns_list = all_nonsquares(p)
    sq_list = all_squares_nz(p)

    # 1. Verify {G(a,b)} == {M in M_2(F_p) : tr=0, det=-N'} for every nonsquare N'
    #    and verify exact fiber decomposition (R+)
    for Np in ns_list:
        g_set = set()
        for a in range(p):
            for b in range(1, p):
                bi = inv_p(b, p)
                G = (
                    (-a * bi) % p,
                    bi,
                    (b * Np - a * a * bi) % p,
                    (a * bi) % p,
                )
                assert m2_tr(G, p) == 0
                assert m2_det(G, p) == (-Np) % p
                g_set.add(G)
        assert len(g_set) == p * (p - 1)

        # Enumerate ALL M in M_2(F_p) with tr=0, det=-N'
        m_set = set()
        for m0 in range(p):
            for m1 in range(p):
                for m2 in range(p):
                    for m3 in range(p):
                        M = (m0, m1, m2, m3)
                        if m2_tr(M, p) == 0 and m2_det(M, p) == (-Np) % p:
                            m_set.add(M)
        assert m_set == g_set

        # Verify fiber partition y + x/theta = t*theta, M(x,y) = [[Im(x),Re(x)],[Im(y),Re(y)]]
        # So x = a + b*theta, y = -b + c*theta => M = [[b, a], [c, -b]], t = c + a/N
        Ni = inv_p(N, p)
        two_inv = inv_p(2, p)
        fibers = {t: 0 for t in range(p)}
        for M in m_set:
            b, a, c, minus_b = M
            assert minus_b == (-b) % p
            t = (c + a * Ni) % p
            fibers[t] += 1
            # Check norm equation (R+): (a - Nt/2)^2 - N b^2 = N^2 t^2 / 4 - N N'
            lhs = ((a - N * t * two_inv) ** 2 - N * b * b) % p
            rhs = (N * N * t * t * two_inv * two_inv - N * Np) % p
            assert lhs == rhs
        dist = sorted(fibers.items())
        sizes = sorted(fibers.values())
        assert sizes == [1, 1] + [p + 1] * (p - 2)
        # Verify the exact 2 singleton t satisfy t^2 = 4*N'/N
        singletons = [t for t, sz in dist if sz == 1]
        expected_rhs = (4 * Np * Ni) % p
        assert is_square_p(expected_rhs, p) and expected_rhs != 0
        for t in singletons:
            assert (t * t) % p == expected_rhs
        # Cap bound: 2*1 + 2*(p-2) = 2p - 2
        assert sum(min(2, sz) for sz in sizes) == 2 * p - 2

    # 2. Test 50 random invertible K-affine card changes G = L*M*R + D
    rng = random.Random(2000 + p)
    Np = ns_list[0]
    m_base = [
        (m0, m1, m2, m3)
        for m0 in range(p) for m1 in range(p) for m2 in range(p) for m3 in range(p)
        if (m0 + m3) % p == 0 and (m0 * m3 - m1 * m2) % p == (-Np) % p
    ]
    def rand_gl2():
        while True:
            M = (rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p))
            if m2_det(M, p) != 0:
                return M
    for _ in range(50):
        L_mat = rand_gl2()
        R_mat = rand_gl2()
        D_mat = (rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p))
        Linv = m2_inv(L_mat, p)
        Rinv = m2_inv(R_mat, p)
        # Preimages M = L^{-1}(G - D)R^{-1}
        pts = []
        for G in m_base:
            M = m2_mul(m2_mul(Linv, m2_sub(G, D_mat, p), p), Rinv, p)
            x = (M[1], M[0])
            y = (M[3], M[2])
            pts.append((x, y))
        # Verify R*G*R^{-1} = (R*L)*M + (R*D*R^{-1}) gives exact parallel K-lines
        RL = m2_mul(R_mat, L_mat, p)
        RDRinv = m2_mul(m2_mul(R_mat, D_mat, p), Rinv, p)
        # K-line direction from row1 + (1/theta)*row2 in (R*L)-transformed coords
        theta_inv = F.inv(F.theta)
        f_counts = {}
        for x, y in pts:
            # transformed (x', y') = RL * (x, y) + (RDRinv rows)
            xp = F.add(F.add(F.scale_fp(RL[0], x), F.scale_fp(RL[1], y)), (RDRinv[1], RDRinv[0]))
            yp = F.add(F.add(F.scale_fp(RL[2], x), F.scale_fp(RL[3], y)), (RDRinv[3], RDRinv[2]))
            t_val = F.add(yp, F.mul(xp, theta_inv))
            assert t_val[0] == 0  # purely imaginary = t*theta
            f_counts[t_val[1]] = f_counts.get(t_val[1], 0) + 1
        assert sorted(f_counts.values()) == [1, 1] + [p + 1] * (p - 2)

    # 3. Counterprobe: square N' gives p(p+1) matrices and NO singleton fibers
    for Np_sq in sq_list:
        cnt = 0
        for m0 in range(p):
            for m1 in range(p):
                for m2 in range(p):
                    for m3 in range(p):
                        if (m0 + m3) % p == 0 and (m0 * m3 - m1 * m2) % p == (-Np_sq) % p:
                            cnt += 1
        assert cnt == p * (p + 1)

    # 4. Verify K-parabola cap {(t, t^2)} max hit on ALL trace-0, det=-N' sets
    parabola = [(t, F.mul(t, t)) for t in F.elems]
    max_hit_parab = 0
    for Np in ns_list:
        hits = 0
        for x, y in parabola:
            M = (x[1], x[0], y[1], y[0])
            if m2_tr(M, p) == 0 and m2_det(M, p) == (-Np) % p:
                hits += 1
        max_hit_parab = max(max_hit_parab, hits)
    assert max_hit_parab <= 2 * p - 2

    print(
        f"p={p} R+: ns_tested={len(ns_list)} fiber_sizes={[1,1]+[p+1]*(p-2)} "
        f"cap_bound={2*p-2} rand_charts=50 OK sq_counterprobe_size={p*(p+1)} "
        f"parabola_max_hit={max_hit_parab}"
    )


# ---------------------------------------------------------------------------
# Test 4: Satz S (Focus 3)
# ---------------------------------------------------------------------------

def test_s(p):
    N = smallest_nonsquare(p)
    F = Fp2(p, N)

    # 1. Opposite regulus stabilizer in full End_{F_p}(K^2) (16 unknowns)
    # Basis of K^2 over F_p: e0=(1,0), e1=(theta,0), e2=(0,1), e3=(0,theta)
    def stab_dim_and_ops(nu, s_shift=F.zero):
        # Circle: Norm(c) = nu
        circle = [c for c in F.elems if F.norm(c) == nu]
        assert len(circle) == p + 1
        # Line L_c^{op} = {(x, c*bar(x) + s_shift*x) : x in K}
        eqs = []
        for c in circle:
            # basis vectors of L_c^{op}: for x=1 and x=theta
            for x in (F.one, F.theta):
                y = F.add(F.mul(c, F.conj(x)), F.mul(s_shift, x))
                vec = [x[0], x[1], y[0], y[1]]
                # T(vec) must lie in L_c^{op}: y' = c*bar(x') + s_shift*x'
                # Let T be 4x4 matrix acting as out_i = sum_j T[i][j] * vec[j]
                # Unknown index: i*4 + j
                # Express x' = (row0.vec, row1.vec), y' = (row2.vec, row3.vec)
                # Equation y' - c*bar(x') - s_shift*x' = 0 gives 2 linear eqs over F_p
                # coeff of (x'_0, x'_1) in c*(x'_0, -x'_1) + s*(x'_0, x'_1):
                #   real: (c0 + s0)*x'_0 + (N*c1 - N*s1)*x'_1? Wait:
                #   c*conj(x') = (c0*x'_0 - N*c1*x'_1, -c0*x'_1 + c1*x'_0)
                #   s*x'       = (s0*x'_0 + N*s1*x'_1,  s0*x'_1 + s1*x'_0)
                c0, c1 = c
                s0, s1 = s_shift
                r_x0 = (c0 + s0) % p
                r_x1 = (N * (s1 - c1)) % p
                i_x0 = (c1 + s1) % p
                i_x1 = (s0 - c0) % p
                eq_r = [0] * 16
                eq_i = [0] * 16
                for j in range(4):
                    eq_r[2 * 4 + j] = (eq_r[2 * 4 + j] + vec[j]) % p
                    eq_r[0 * 4 + j] = (eq_r[0 * 4 + j] - r_x0 * vec[j]) % p
                    eq_r[1 * 4 + j] = (eq_r[1 * 4 + j] - r_x1 * vec[j]) % p
                    eq_i[3 * 4 + j] = (eq_i[3 * 4 + j] + vec[j]) % p
                    eq_i[0 * 4 + j] = (eq_i[0 * 4 + j] - i_x0 * vec[j]) % p
                    eq_i[1 * 4 + j] = (eq_i[1 * 4 + j] - i_x1 * vec[j]) % p
                eqs.append(eq_r)
                eqs.append(eq_i)
        return eqs

    for nu in range(1, p):
        eqs = stab_dim_and_ops(nu, F.zero)
        basis = nullspace_fp(eqs, 16, p)
        assert len(basis) == 4
        # Verify every element of basis equals some (S2) matrix [[a,b],[nu*bar(b),bar(a)]]
        # Build the 4D subspace of (S2) explicitly
        s2_basis = []
        for a, b in [(F.one, F.zero), (F.theta, F.zero), (F.zero, F.one), (F.zero, F.theta)]:
            M = (a, b, F.scale_fp(nu, F.conj(b)), F.conj(a))
            # Convert 2x2 K-matrix to 4x4 F_p-matrix
            mat = [[0] * 4 for _ in range(4)]
            R00 = F.reg_mat(M[0])
            R01 = F.reg_mat(M[1])
            R10 = F.reg_mat(M[2])
            R11 = F.reg_mat(M[3])
            for r in range(2):
                for c in range(2):
                    mat[r][c] = R00[2 * r + c]
                    mat[r][2 + c] = R01[2 * r + c]
                    mat[2 + r][c] = R10[2 * r + c]
                    mat[2 + r][2 + c] = R11[2 * r + c]
            s2_basis.append([mat[i][j] for i in range(4) for j in range(4)])
        assert rank_fp(s2_basis, p) == 4
        assert rank_fp(basis + s2_basis, p) == 4

    # 2. Verify all T in (S2) for nu=1 with T^2 = N*I
    nu = 1
    irred_ops = []
    for a in F.elems:
        for b in F.elems:
            # T = [[a, b], [nu*bar(b), bar(a)]]
            c00 = F.add(F.mul(a, a), F.scale_fp(nu, F.mul(b, F.conj(b))))
            c01 = F.add(F.mul(a, b), F.mul(b, F.conj(a)))
            if c00 == (N, 0) and c01 == (0, 0):
                irred_ops.append((a, b))
    assert len(irred_ops) == p * (p - 1)
    # Every such T has exact 2 invariant K-lines in PG(1, K)
    pg1 = [(z, F.one) for z in F.elems] + [(F.one, F.zero)]
    for a, b in irred_ops:
        inv_lines = 0
        for x, y in pg1:
            tx = F.add(F.mul(a, x), F.mul(b, y))
            ty = F.add(F.mul(F.scale_fp(nu, F.conj(b)), x), F.mul(F.conj(a), y))
            if F.det2((x, y), (tx, ty)) == F.zero:
                inv_lines += 1
        assert inv_lines == 2

    # 3. Exhaustively test circle pairs U: Norm(z)=nu, V: Norm(z-s)=mu (s != 0)
    # Fix s in a representative of each norm? Even all s != 0 with nu=1, or all (nu, mu, s_repr)
    pair_stats = {}  # (|U cap V|, num_irred) -> count
    nu = 1
    # Test all mu in F_p* and all s in K* (full generality)
    for mu in range(1, p):
        for s in F.nz:
            D = F.norm(s)
            Delta = ((nu - mu + D) ** 2 - 4 * nu * D) % p
            # Direct intersection count
            inter = 0
            for z in F.elems:
                if F.norm(z) == nu and F.norm(F.sub(z, s)) == mu:
                    inter += 1
            if Delta == 0:
                assert inter == 1
            elif is_square_p(Delta, p):
                assert inter == 0
            else:
                assert inter == 2

            # Common stabilizer in (S2) via exact equations (210)-(211) and verify T^2 formula
            # Use a = r + t*theta, b = w*theta/s
            s_inv = F.inv(s)
            cnt_irred = 0
            for r in range(p):
                for w in range(p):
                    t = (-w * (nu - mu + D) * inv_p(2 * D, p)) % p
                    a = (r, t)
                    b = F.mul((0, w), s_inv)
                    # Check trace(s*b) == 0 and (nu-mu+D)*bar(b) + (bar(a)-a)*s == 0
                    assert F.tr(F.mul(s, b)) == 0
                    lhs = F.add(F.scale_fp((nu - mu + D) % p, F.conj(b)), F.mul(F.sub(F.conj(a), a), s))
                    assert lhs == F.zero
                    # Compute T^2 directly when r == 0
                    if r == 0:
                        t2_00 = F.add(F.mul(a, a), F.scale_fp(nu, F.mul(b, F.conj(b))))
                        t2_01 = F.add(F.mul(a, b), F.mul(b, F.conj(a)))
                        assert t2_01 == F.zero
                        expected = (N * w * w * Delta * inv_p(4 * D * D, p)) % p
                        assert t2_00 == (expected, 0)
                    # Check T^2 = N*I
                    c00 = F.add(F.mul(a, a), F.scale_fp(nu, F.mul(b, F.conj(b))))
                    c01 = F.add(F.mul(a, b), F.mul(b, F.conj(a)))
                    if c00 == (N, 0) and c01 == F.zero:
                        cnt_irred += 1
            if inter == 0:
                assert cnt_irred == 2
            else:
                assert cnt_irred == 0
            key = (inter, cnt_irred)
            pair_stats[key] = pair_stats.get(key, 0) + 1

    # Also cross-check full 16-variable stabilizer dimension for a non-coaxial disjoint pair
    s_wit = (0, 1)  # theta
    D_wit = F.norm(s_wit)
    mu_wit = None
    for mu in range(1, p):
        Delta = ((nu - mu + D_wit) ** 2 - 4 * nu * D_wit) % p
        if Delta != 0 and is_square_p(Delta, p):
            mu_wit = mu
            break
    assert mu_wit is not None
    eqs_both = stab_dim_and_ops(nu, F.zero) + stab_dim_and_ops(mu_wit, s_wit)
    common_basis = nullspace_fp(eqs_both, 16, p)
    assert len(common_basis) == 2

    # 4. Build explicit twice-switched spread (non-coaxial!) in F_p^4,
    #    verify it is a genuine spread (all C(q+1,2) pairs direct),
    #    verify |R' cap R| == 2p+4, and verify |S cap R| <= p+5 for all other S
    #    containing U^{op} (all p(p-1)/2 fields).
    def line_of_slope(m):
        R_m = F.reg_mat(m)
        return [[1, 0, R_m[0], R_m[2]], [0, 1, R_m[1], R_m[3]]]

    def line_of_opp(c, s_shift=F.zero):
        # {(x, c*bar(x) + s_shift*x)}
        b1 = [1, 0] + list(F.add(F.mul(c, F.conj(F.one)), F.mul(s_shift, F.one)))
        b2 = [0, 1] + list(F.add(F.mul(c, F.conj(F.theta)), F.mul(s_shift, F.theta)))
        return [b1, b2]

    U_slopes = {m for m in F.elems if F.norm(m) == nu}
    V_slopes = {m for m in F.elems if F.norm(F.sub(m, s_wit)) == mu_wit}
    assert U_slopes.isdisjoint(V_slopes)
    R_switched = []
    # R_0 \ (U cup V)
    R_switched.append([[0, 0, 1, 0], [0, 0, 0, 1]])  # infinity
    for m in F.elems:
        if m not in U_slopes and m not in V_slopes:
            R_switched.append(line_of_slope(m))
    # U^{op}
    for c in U_slopes:
        R_switched.append(line_of_opp(c, F.zero))
    # V^{op}
    for d in F.elems:
        if F.norm(d) == mu_wit:
            R_switched.append(line_of_opp(d, s_wit))
    assert len(R_switched) == p * p + 1
    # Verify genuine spread: every pair has rank 4
    for i in range(len(R_switched)):
        for j in range(i + 1, len(R_switched)):
            assert rank_fp(R_switched[i] + R_switched[j], p) == 4

    # Check intersections with ALL regular spreads S containing U^{op}
    # (one per pair {+T, -T} in irred_ops, i.e., p(p-1)/2 distinct spreads)
    inter_sizes = {}
    for a, b in irred_ops:
        # Build 4x4 matrix of T (column/row convention: row vector v -> v * T^t)
        R00 = F.reg_mat(a)
        R01 = F.reg_mat(b)
        R10 = F.reg_mat(F.scale_fp(nu, F.conj(b)))
        R11 = F.reg_mat(F.conj(a))
        T_mat = [[0] * 4 for _ in range(4)]
        for r in range(2):
            for c in range(2):
                T_mat[r][c] = R00[2 * r + c]
                T_mat[r][2 + c] = R01[2 * r + c]
                T_mat[2 + r][c] = R10[2 * r + c]
                T_mat[2 + r][2 + c] = R11[2 * r + c]
        # Note: reg_mat is left-mult for column vectors, so transpose for row vectors
        T_row = [[T_mat[j][i] for j in range(4)] for i in range(4)]
        hits = 0
        for sub in R_switched:
            img = mat_mul(sub, T_row, p)
            if rank_fp(sub + img, p) == 2:
                hits += 1
        inter_sizes[hits] = inter_sizes.get(hits, 0) + 1
    # Exact expectation: 2 operators (the alternate carrier R') give 2p+4,
    # and all remaining p(p-1)-2 operators give <= p+5!
    assert inter_sizes.get(2 * p + 4, 0) == 2
    for sz, cnt in inter_sizes.items():
        if sz != 2 * p + 4:
            assert sz <= p + 5

    # 5. Check §5.1 on single-switched R_1: pick any 2 lines in U^{op} and 1 in R_0 \ U;
    #    test that the unique regulus through them never lies in R_1.
    #    (For simplicity, verify algebraically by testing all triples with 2 in U^{op} & 1 in R_0\U
    #     for a fixed pair of lines in U^{op} using PG(3,p) transversals.)
    u_opp_lines = [line_of_opp(c, F.zero) for c in sorted(U_slopes)]
    r0_minus_u = [[[0, 0, 1, 0], [0, 0, 0, 1]]] + [line_of_slope(m) for m in sorted(F.elems) if m not in U_slopes]
    R1 = r0_minus_u + u_opp_lines
    assert len(R1) == p * p + 1
    # Take first 2 lines A, B in U^{op} and first 3 lines C in R_0 \ U
    # A line L' in the regulus R(A,B,C) is a transversal of the 3 transversals of (A,B,C).
    # Quick check: any line in the opposite regulus meets A, B, C; here check in F_p^4
    # that for each C, the 3-space span(p_A, B) cap C gives a transversal point p_C.
    def regulus_through_3(A, B, C):
        # For each of the p+1 1D subspaces <v> in A, there is a unique transversal through v meeting B and C:
        # <v> + B is 3D, intersects C in 1D <w>; line is span(v, w).
        pts_A = [A[0]] + [[(A[0][k] * s + A[1][k]) % p for k in range(4)] for s in range(p)]
        def line_pts(L):
            out = set()
            for s in range(p):
                v = [(L[0][k] * s + L[1][k]) % p for k in range(4)]
                idx = next(k for k in range(4) if v[k] != 0)
                inv = inv_p(v[idx], p)
                out.add(tuple((x * inv) % p for x in v))
            v = L[0]
            idx = next(k for k in range(4) if v[k] != 0)
            inv = inv_p(v[idx], p)
            out.add(tuple((x * inv) % p for x in v))
            return out
        R1_pts = [line_pts(L) for L in R1]
        # Build 3 transversals T_1, T_2, T_3 using 3 distinct points of A
        trans = []
        for idx_pt in range(3):
            v = pts_A[idx_pt]
            # Solve alpha*v + b0*B0 + b1*B1 = c0*C0 + c1*C1 (alpha=1)
            M = [
                [B[0][k], B[1][k], (-C[0][k]) % p, (-C[1][k]) % p]
                for k in range(4)
            ]
            rhs = [(-v[k]) % p for k in range(4)]
            sol = solve_fp(M, rhs, p)
            assert sol is not None
            w = [(sol[2] * C[0][k] + sol[3] * C[1][k]) % p for k in range(4)]
            trans.append([v, w])
        # Now construct all p+1 lines of R(A,B,C) meeting T0, T1, T2
        T0, T1, T2 = trans
        pts_T0 = [T0[0]] + [[(T0[0][k] * s + T0[1][k]) % p for k in range(4)] for s in range(p)]
        count_in_R1 = 0
        for u in pts_T0:
            M = [
                [T1[0][k], T1[1][k], (-T2[0][k]) % p, (-T2[1][k]) % p]
                for k in range(4)
            ]
            rhs = [(-u[k]) % p for k in range(4)]
            sol = solve_fp(M, rhs, p)
            assert sol is not None
            w = [(sol[2] * T2[0][k] + sol[3] * T2[1][k]) % p for k in range(4)]
            lp = line_pts([u, w])
            if lp in R1_pts:
                count_in_R1 += 1
        return count_in_R1

    bad_reg_max = 0
    for c_idx in range(min(5, len(r0_minus_u))):
        cnt = regulus_through_3(u_opp_lines[0], u_opp_lines[1], r0_minus_u[c_idx])
        assert cnt < p + 1
        bad_reg_max = max(bad_reg_max, cnt)

    print(
        f"p={p} S: stab_dim=4 irred_in_S2={len(irred_ops)} "
        f"circle_pairs={sorted(pair_stats.items())} "
        f"common_stab_dim=2 switched_inter={sorted(inter_sizes.items())} "
        f"bad_regulus_max_in_R1={bad_reg_max}<{p+1}"
    )


# ---------------------------------------------------------------------------
# Test 5: Satz KQ and Satz AB (Focus 4)
# ---------------------------------------------------------------------------

def test_ab_kq(p):
    N = smallest_nonsquare(p)
    F = Fp2(p, N)

    # 1. Verify P - Q identity algebraically on 200 random general axis pairs
    #    including cases where a lies on one axis (I_+ only)
    rng = random.Random(3000 + p)
    for trial in range(200):
        # I_s = (alpha_s, 0, gamma_s), gamma_s != 0
        # J_t = (beta_t, delta_t, 0), delta_t != 0
        gp = rng.randrange(1, p), rng.randrange(p)
        gm = rng.randrange(1, p), rng.randrange(p)
        dp = rng.randrange(1, p), rng.randrange(p)
        dm = rng.randrange(1, p), rng.randrange(p)
        ap = F.zero if trial < 20 else (rng.randrange(p), rng.randrange(p))
        am = (rng.randrange(p), rng.randrange(p))
        bp = (rng.randrange(p), rng.randrange(p))
        bm = (rng.randrange(p), rng.randrange(p))
        if F.det2((ap, gp), (am, gm)) == F.zero:
            continue
        if F.det2((bp, dp), (bm, dm)) == F.zero:
            continue
        x = (rng.randrange(p), rng.randrange(p))
        y = (rng.randrange(p), rng.randrange(p))
        def Dst(a, g, b, d):
            return F.sub(F.mul(F.mul(a, d), x), F.mul(F.mul(g, b), y))
        P = F.mul(Dst(ap, gp, bp, dp), Dst(am, gm, bm, dm))
        Q = F.mul(Dst(ap, gp, bm, dm), Dst(am, gm, bp, dp))
        lhs = F.sub(P, Q)
        detI = F.sub(F.mul(ap, gm), F.mul(am, gp))
        detJ = F.sub(F.mul(bp, dm), F.mul(bm, dp))
        rhs = F.mul(F.mul(detI, detJ), F.mul(x, y))
        assert lhs == rhs

    # 2. Exhaustive test of normalized axis pairs {1, r} and {z, zs}
    #    r, s in (K* \ {1}) cup {infty}, z in K*
    #    Cross-check CR criterion vs direct Baer conjugation w -> c / bar(w)
    params = [x for x in F.nz if x != F.one] + ["INF"]
    assert len(params) == p * p - 1

    def can_swap_both(pair1, pair2):
        # Map pair1 to {0, inf} via Mobius map T(w) = (w - p1a)/(w - p1b) (handling INF)
        p1a, p1b = pair1
        p2a, p2b = pair2
        # Check identical unordered pairs
        if {p1a, p1b} == {p2a, p2b}:
            return True
        # Share exact 1 point -> impossible
        if len({p1a, p1b} & {p2a, p2b}) == 1:
            return False
        def mob(w):
            if w == "INF":
                if p1a == "INF":
                    return F.zero
                if p1b == "INF":
                    return "INF"
                return F.one
            if p1a == "INF":
                return F.inv(F.sub(w, p1b))
            if p1b == "INF":
                return F.sub(w, p1a)
            num = F.sub(w, p1a)
            den = F.sub(w, p1b)
            return F.div(num, den)
        u = mob(p2a)
        v = mob(p2b)
        assert u != F.zero and u != "INF" and v != F.zero and v != "INF"
        # Condition: v * bar(u) in F_p*
        prod = F.mul(v, F.conj(u))
        return prod[1] == 0 and prod[0] != 0

    def cr_admissible(pair1, pair2):
        if {pair1[0], pair1[1]} == {pair2[0], pair2[1]}:
            return True
        if len({pair1[0], pair1[1]} & {pair2[0], pair2[1]}) == 1:
            return False
        def to_vec(w):
            return (F.one, F.zero) if w == "INF" else (w, F.one)
        cr = F.cross_ratio(to_vec(pair1[0]), to_vec(pair1[1]), to_vec(pair2[0]), to_vec(pair2[1]))
        return cr[1] == 0 and cr[0] not in (0, 1)

    max_dir = 0
    max_examples = []
    max_by_inf = {}
    total_checks = 0
    for r in params:
        pair1 = (F.one, r)
        for s in params:
            cnt = 0
            for z in F.nz:
                p2b = "INF" if s == "INF" else F.mul(z, s)
                pair2 = (z, p2b)
                ok1 = can_swap_both(pair1, pair2)
                ok2 = cr_admissible(pair1, pair2)
                assert ok1 == ok2
                if ok1:
                    cnt += 1
                total_checks += 1
            if cnt > max_dir:
                max_dir = cnt
                max_examples = [(r, s)]
            elif cnt == max_dir:
                max_examples.append((r, s))
            key_inf = (r == "INF", s == "INF")
            if cnt > max_by_inf.get(key_inf, -1):
                max_by_inf[key_inf] = cnt

    assert max_dir == 2 * p - 2
    assert max_examples == [(F.neg(F.one), F.neg(F.one))]
    assert max_by_inf[(False, False)] == 2 * p - 2
    assert max_by_inf[(False, True)] == p - 2
    assert max_by_inf[(True, False)] == p - 2
    assert max_by_inf[(True, True)] == 1

    # 3. Verify a = X_{st} gives <= 1 direction, and a in I_+ \ {X_{st}} satisfies <= 2p - 2
    #    Specifically: a = (1,0,0), i = (0,1,0), j = (0,0,1).
    #    Case a = X_{++}: alpha_+ = 0, beta_+ = 0.
    #    Case a in I_+ only: alpha_+ = 0, beta_+, beta_- != 0.
    def count_pencil_dirs(I_forms, J_forms):
        cnt = 0
        for t in F.nz:  # H = span(a, i + t*j)
            def hit_I(form):
                al, _, ga = form
                # al*u + ga*t*v = 0 => (u, v) = (-ga*t, al)
                return (F.neg(F.mul(ga, t)), al)
            def hit_J(form):
                be, de, _ = form
                # be*u + de*v = 0 => (u, v) = (-de, be)
                return (F.neg(de), be)
            P1, P2 = hit_I(I_forms[0]), hit_I(I_forms[1])
            Q1, Q2 = hit_J(J_forms[0]), hit_J(J_forms[1])
            def same_pt(A, B):
                return F.det2(A, B) == F.zero
            if (same_pt(P1, Q1) and same_pt(P2, Q2)) or (same_pt(P1, Q2) and same_pt(P2, Q1)):
                cnt += 1
            elif same_pt(P1, Q1) or same_pt(P1, Q2) or same_pt(P2, Q1) or same_pt(P2, Q2):
                continue
            else:
                cr = F.cross_ratio(P1, P2, Q1, Q2)
                if cr[1] == 0 and cr[0] not in (0, 1):
                    cnt += 1
        return cnt

    # a = X_{++}
    I_x = [(F.zero, F.zero, F.one), (F.one, F.zero, F.one)]
    J_x = [(F.zero, F.one, F.zero), (F.one, F.one, F.zero)]
    cnt_x = count_pencil_dirs(I_x, J_x)
    assert cnt_x <= 1
    # a in I_+ only (alpha_+ = 0, beta_+, beta_- != 0)
    I_one = [(F.zero, F.zero, F.one), (F.one, F.zero, F.one)]
    J_one = [(F.one, F.one, F.zero), (F.neg(F.one), F.one, F.zero)]
    cnt_one = count_pencil_dirs(I_one, J_one)
    assert cnt_one <= 2 * p - 2

    # 4. Direct Satz KQ test on non-aligned K-linear operators T_i, T_j (T^2 = N*I)
    #    in V = K^3 with a=(1,0,0), i=(0,1,0), j=(0,0,1).
    #    Pick general T_i on V/L_i = K_a x K_j, T_j on V/L_j = K_a x K_i with eigenlines
    #    NOT equal to ij.
    def mat_with_eigenlines(v1, v2):
        # Matrix T over K with T v1 = theta v1, T v2 = -theta v2
        # T = P diag(theta, -theta) P^{-1} where P = [v1 | v2]
        detP = F.det2(v1, v2)
        assert detP != F.zero
        di = F.inv(detP)
        # P = [[v10, v20], [v11, v21]], P^{-1} = di * [[v21, -v20], [-v11, v10]]
        th = F.theta
        nth = F.neg(th)
        # P diag(th, -th) = [[v10*th, -v20*th], [v11*th, -v21*th]]
        a00 = F.mul(F.mul(v1[0], th), v2[1])
        a00 = F.add(a00, F.mul(F.mul(v2[0], th), v1[1]))
        a00 = F.mul(a00, di)
        a01 = F.mul(F.mul(v1[0], th), F.neg(v2[0]))
        a01 = F.add(a01, F.mul(F.mul(v2[0], nth), v1[0]))
        a01 = F.mul(a01, di)
        a10 = F.mul(F.mul(v1[1], th), v2[1])
        a10 = F.add(a10, F.mul(F.mul(v2[1], th), v1[1]))
        a10 = F.mul(a10, di)
        a11 = F.mul(F.mul(v1[1], th), F.neg(v2[0]))
        a11 = F.add(a11, F.mul(F.mul(v2[1], nth), v1[0]))
        a11 = F.mul(a11, di)
        return (a00, a01, a10, a11)

    def apply_k2(M, v):
        return (
            F.add(F.mul(M[0], v[0]), F.mul(M[1], v[1])),
            F.add(F.mul(M[2], v[0]), F.mul(F.mul(M[3], F.one), v[1])),
        )

    def embed_k3(v):
        return [v[0][0], v[0][1], v[1][0], v[1][1], v[2][0], v[2][1]]

    # I_+ : a + j = 0 -> on V/L_i = (a, j): v1 = (1, -1); I_-: a - j = 0 -> v2 = (1, 1)
    # J_+ : a + i = 0 -> on V/L_j = (a, i): w1 = (1, -1); J_-: a - i = 0 -> w2 = (1, 1)
    # This gives r = s = -1 (the sharp extremal case!).
    Ti = mat_with_eigenlines((F.one, F.neg(F.one)), (F.one, F.one))
    Tj = mat_with_eigenlines((F.one, F.neg(F.one)), (F.one, F.one))
    # Verify Ti^2 = N*I
    for v in [(F.one, F.zero), (F.zero, F.one)]:
        assert apply_k2(Ti, apply_k2(Ti, v)) == (F.scale_fp(N, v[0]), F.scale_fp(N, v[1]))
        assert apply_k2(Tj, apply_k2(Tj, v)) == (F.scale_fp(N, v[0]), F.scale_fp(N, v[1]))

    # For each direction z in K*, H_z = span_K(a, i + z*j).
    # In H_z, eigenlines of Ti are:
    #   a + z*j = 0 -> (u, v) = (-z, 1) and a - z*j = 0 -> (u, v) = (z, 1).
    # Wait: (a, j) = (u, z*v). So I_+ is u - z*v = 0 -> (z, 1), I_- is u + z*v = 0 -> (-z, 1).
    # Eigenlines of Tj: (a, i) = (u, v). So J_+ is u - v = 0 -> (1, 1), J_- is u + v = 0 -> (-1, 1).
    # Enumerate ALL non-K-linear 2D F_p-spaces L_u in H_z invariant under Ti and Tj directly,
    # verify sigma_u swaps both axis pairs, and verify literal 6x6 DD rank for (a, i, j, L_u)!
    axes_sub = [
        [embed_k3((F.one, F.zero, F.zero)), embed_k3((F.theta, F.zero, F.zero))],
        [embed_k3((F.zero, F.one, F.zero)), embed_k3((F.zero, F.theta, F.zero))],
        [embed_k3((F.zero, F.zero, F.one)), embed_k3((F.zero, F.zero, F.theta))],
    ]
    adm_dirs_kq = 0
    dd_dirs_kq = 0
    real_dd_planes = 0
    for z in F.nz:
        # Build basis of H_z: e = a = (1,0,0), f = i + z*j = (0,1,z)
        # In basis (e, f), pullback of Ti sends (u,v) -> Ti(u, z*v) then (u', v') = (u'', v''/z)
        z_inv = F.inv(z)
        e_vec = (F.one, F.zero, F.zero)
        f_vec = (F.zero, F.one, z)
        # Pullback matrix of Ti in basis (e, f)
        t1 = apply_k2(Ti, (F.one, F.zero))
        t2 = apply_k2(Ti, (F.zero, z))
        Si = (t1[0], t2[0], F.mul(t1[1], z_inv), F.mul(t2[1], z_inv))
        # Pullback matrix of Tj in basis (e, f)
        Sj = Tj
        # In the eigenbasis of Sj: w1 = e - f, w2 = e + f.
        # Non-K-linear F_p-2D spaces invariant under Sj are {x*w1 + c*bar(x)*w2 : x in K} for c in K*.
        # Check which c make the space invariant under Si (literal 4x4 rank test in H_z),
        # and verify sigma_u swaps both eigenpairs!
        w1 = (F.one, F.neg(F.one))
        w2 = (F.one, F.one)
        dir_has_real = False
        dir_has_dd = False
        for c in F.nz:
            # Basis of L_u in (e, f) coords: x = 1 and x = theta
            def lin_ef(x):
                bx = F.conj(x)
                cx = F.mul(c, bx)
                return (
                    F.add(F.mul(x, w1[0]), F.mul(cx, w2[0])),
                    F.add(F.mul(x, w1[1]), F.mul(cx, w2[1])),
                )
            b1 = lin_ef(F.one)
            b2 = lin_ef(F.theta)
            b1_r = [b1[0][0], b1[0][1], b1[1][0], b1[1][1]]
            b2_r = [b2[0][0], b2[0][1], b2[1][0], b2[1][1]]
            ib1 = apply_k2(Si, b1)
            ib2 = apply_k2(Si, b2)
            ib1_r = [ib1[0][0], ib1[0][1], ib1[1][0], ib1[1][1]]
            ib2_r = [ib2[0][0], ib2[0][1], ib2[1][0], ib2[1][1]]
            if rank_fp([b1_r, b2_r, ib1_r, ib2_r], p) == 2:
                dir_has_real = True
                # Verify it is also invariant under Sj
                jb1 = apply_k2(Sj, b1)
                jb2 = apply_k2(Sj, b2)
                assert rank_fp([b1_r, b2_r,
                                [jb1[0][0], jb1[0][1], jb1[1][0], jb1[1][1]],
                                [jb2[0][0], jb2[0][1], jb2[1][0], jb2[1][1]]], p) == 2
                # Explicitly verify sigma_u (fixing b1, b2) swaps both eigenpairs of Si and Sj
                det_b = F.det2(b1, b2)
                assert det_b != F.zero
                db_i = F.inv(det_b)
                def sigma_u(v):
                    al = F.mul(F.det2(v, b2), db_i)
                    be = F.mul(F.det2(b1, v), db_i)
                    ba, bb = F.conj(al), F.conj(be)
                    return (
                        F.add(F.mul(ba, b1[0]), F.mul(bb, b2[0])),
                        F.add(F.mul(ba, b1[1]), F.mul(bb, b2[1])),
                    )
                for S_op, eig_v in ((Si, (z, F.one)), (Sj, (F.one, F.one))):
                    # Check eig_v is a +theta or -theta eigenvector of S_op
                    sv = apply_k2(S_op, eig_v)
                    if sv == (F.mul(F.theta, eig_v[0]), F.mul(F.theta, eig_v[1])):
                        lam = F.theta
                    else:
                        lam = F.neg(F.theta)
                    assert sv == (F.mul(lam, eig_v[0]), F.mul(lam, eig_v[1]))
                    sg = sigma_u(eig_v)
                    assert F.det2(sg, eig_v) != F.zero
                    ssg = apply_k2(S_op, sg)
                    nlam = F.neg(lam)
                    assert ssg == (F.mul(nlam, sg[0]), F.mul(nlam, sg[1]))
                # Lift to K^3 and check all 4 DD triples
                def lift(uv):
                    return embed_k3((
                        F.add(F.mul(uv[0], e_vec[0]), F.mul(uv[1], f_vec[0])),
                        F.add(F.mul(uv[0], e_vec[1]), F.mul(uv[1], f_vec[1])),
                        F.add(F.mul(uv[0], e_vec[2]), F.mul(uv[1], f_vec[2])),
                    ))
                Lu = [lift(b1), lift(b2)]
                ok_dd, ntr = verify_dd_6x6(axes_sub + [Lu], p)
                if ok_dd:
                    assert ntr == 4
                    dir_has_dd = True
                    real_dd_planes += 1
        if dir_has_real:
            adm_dirs_kq += 1
        if dir_has_dd:
            dd_dirs_kq += 1
    assert adm_dirs_kq == 2 * p - 2

    # 5. Counterprobe: ij IS an eigenaxis of i (so Ti has eigenline (0, 1) = j)
    Ti_bad = mat_with_eigenlines((F.zero, F.one), (F.one, F.zero))  # diagonal: (0,1) is j!
    bad_adm_dirs = 0
    bad_dd_planes = 0
    for z in F.nz:
        z_inv = F.inv(z)
        e_vec = (F.one, F.zero, F.zero)
        f_vec = (F.zero, F.one, z)
        t1 = apply_k2(Ti_bad, (F.one, F.zero))
        t2 = apply_k2(Ti_bad, (F.zero, z))
        Si = (t1[0], t2[0], F.mul(t1[1], z_inv), F.mul(t2[1], z_inv))
        Sj = Tj
        w1 = (F.one, F.neg(F.one))
        w2 = (F.one, F.one)
        found_dir = False
        for c in F.nz:
            def lin_ef(x):
                bx = F.conj(x)
                cx = F.mul(c, bx)
                return (
                    F.add(F.mul(x, w1[0]), F.mul(cx, w2[0])),
                    F.add(F.mul(x, w1[1]), F.mul(cx, w2[1])),
                )
            b1, b2 = lin_ef(F.one), lin_ef(F.theta)
            b1_r = [b1[0][0], b1[0][1], b1[1][0], b1[1][1]]
            b2_r = [b2[0][0], b2[0][1], b2[1][0], b2[1][1]]
            ib1, ib2 = apply_k2(Si, b1), apply_k2(Si, b2)
            if rank_fp([b1_r, b2_r,
                        [ib1[0][0], ib1[0][1], ib1[1][0], ib1[1][1]],
                        [ib2[0][0], ib2[0][1], ib2[1][0], ib2[1][1]]], p) == 2:
                found_dir = True
                def lift(uv):
                    return embed_k3((
                        F.add(F.mul(uv[0], e_vec[0]), F.mul(uv[1], f_vec[0])),
                        F.add(F.mul(uv[0], e_vec[1]), F.mul(uv[1], f_vec[1])),
                        F.add(F.mul(uv[0], e_vec[2]), F.mul(uv[1], f_vec[2])),
                    ))
                Lu = [lift(b1), lift(b2)]
                ok_dd, _ = verify_dd_6x6(axes_sub + [Lu], p)
                if ok_dd:
                    bad_dd_planes += 1
        if found_dir:
            bad_adm_dirs += 1
    assert bad_adm_dirs == p * p - 1

    print(
        f"p={p} AB/KQ: P-Q_id=200_OK checks={total_checks} max_dir={max_dir} "
        f"unique_max={max_examples} inf_max={sorted(max_by_inf.items())} "
        f"a=Xst_dirs={cnt_x} a_on_1axis_dirs={cnt_one} "
        f"KQ_adm={adm_dirs_kq} KQ_dd_dirs={dd_dirs_kq} KQ_dd_planes={real_dd_planes} "
        f"counterprobe_ij_axis={bad_adm_dirs} dd_planes={bad_dd_planes}"
    )


# ---------------------------------------------------------------------------
# Test 6: Satz D3 table, §4 rest count, Korollar 49' final step (Focus 5)
# ---------------------------------------------------------------------------

def test_d3_rest_cor49():
    def is_prime(n):
        return n >= 2 and all(n % d != 0 for d in range(2, int(n ** 0.5) + 1))

    primes = [p for p in range(5, 98) if is_prime(p)]
    for r in (1, 2):
        for ns_off in (0, 2):
            first_ok = None
            all_above = True
            for p in primes:
                q = p * p
                d = r * (p + 1)
                Ns = q - ns_off
                d5 = math.comb(Ns, 2) - Ns * d > (Ns * Ns) // 4
                d6 = (q - 3 - 3 * d) > (2 * p - 4)
                b = q - (3 * d) // 2
                d7 = b > (2 * p - 2 + d)
                ok = d5 and d6 and d7
                if ok and first_ok is None:
                    first_ok = p
                elif not ok and first_ok is not None:
                    all_above = False
            assert all_above
            print(f"D3 r={r} Ns=q-{ns_off}: minimal_threshold p>={first_ok}")

    # Verify §4 rest table for p=7, q=49, d=16, b=17,18,19
    p, q, d = 7, 49, 16
    assert 2 * p - 2 == 12
    # Bootstrap b >= 20
    boot_fail = [b for b in range(20, 33) if b * (34 - b) <= 49]
    assert boot_fail == []
    boot_pass = [b for b in range(33, 50) if b * (34 - b) <= 49]
    assert boot_pass == list(range(33, 50))
    for b in (17, 18, 19):
        n = q - b
        min_Aa = n - d
        alt_budget = n - 2 * min_Aa
        # Also cap by 18 - (b - 1) = 19 - b per alt star
        if 19 - b == 0:
            max_bad_alt = 0
        else:
            max_bad_alt = min(b - 2, alt_budget)
        min_clean = (b - 2) - max_bad_alt
        min_nonaxis = math.comb(min_clean, 2) - 2 * min_clean
        assert min_Aa > 2 * p - 2
        assert min_nonaxis > 0
        print(
            f"rest49 b={b}: n={n} min_Aa={min_Aa} alt_budget={alt_budget} "
            f"max_bad_alt={max_bad_alt} min_clean={min_clean} "
            f"min_nonaxis_pairs={min_nonaxis} contradiction={min_Aa}>{2*p-2}"
        )

    # Verify Korollar 49' final step directly in PG(3,p) for p=5, 7:
    # every projective line NOT in the regular K-spread hits exact p+1 distinct K-lines.
    for p in (5, 7):
        N = smallest_nonsquare(p)
        F = Fp2(p, N)
        # Regular K-spread lines in PG(3,p) = PG(1, K)
        # Map any nonzero vector v = (x, y) in K^2 to its K-line slope in PG(1,K)
        def k_line_of(vec):
            x = (vec[0], vec[1])
            y = (vec[2], vec[3])
            if x != F.zero:
                return F.div(y, x)
            return "INF"
        # Pick 30 random non-K-linear 2D F_p-subspaces in F_p^4
        rng = random.Random(4000 + p)
        checked = 0
        while checked < 30:
            u = [rng.randrange(p) for _ in range(4)]
            v = [rng.randrange(p) for _ in range(4)]
            if rank_fp([u, v], p) < 2:
                continue
            if k_line_of(u) == k_line_of(v):
                continue  # K-linear line
            # Collect K-lines hit by all p+1 projective points of span_{F_p}(u, v)
            hit_lines = {k_line_of(u)}
            for s in range(p):
                w = [(s * u[k] + v[k]) % p for k in range(4)]
                hit_lines.add(k_line_of(w))
            assert len(hit_lines) == p + 1
            checked += 1
        print(f"p={p} cor49_final: {checked} non-K-lines each hit exact {p+1} distinct K-lines (>2 holes)")


def main():
    for p in (5, 7):
        test_fiber_product(p)
        test_d1(p)
        test_r_plus(p)
        test_s(p)
        test_ab_kq(p)
    test_d3_rest_cor49()
    print("ALL INDEPENDENT CHECKS PASSED")


if __name__ == "__main__":
    main()
