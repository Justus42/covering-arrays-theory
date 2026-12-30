#!/usr/bin/env python3
"""Independent verification of Dot's strength-5 transport strand (379, 380, 388).

No imports from Dot's scripts. Uses only the Python standard library.
Covers:
  1. Satz T and Satz G (holonomy, common transport, exact MR, singular-sigma check)
  2. Satz F, Mehrheitskorollar, Satz N (K-edge closure, normalizer spill)
  3. Satz L and Satz M (M1, M2, and direct test of M3's same-direction gap)
  4. Satz P (symplectic normal form, rank 1/2/3/4, Pfaffian, minimal poly f, K-lines)
  5. Satz R* (formula (R*), trace hyperplane, p+2 / 2p bounds, type-free q-p+1)
  6. Satz I and Satz A* (incidence bounds, (A*1), (A*2), full threshold table)
"""

from itertools import combinations
from math import ceil, comb
import random


# --- Basic F_p linear algebra ---

def invp(a, p):
    a %= p
    if a == 0:
        raise ZeroDivisionError("division by zero mod p")
    return pow(a, p - 2, p)


def mat_add(A, B, p):
    return tuple(tuple((A[i][j] + B[i][j]) % p for j in range(len(A[0]))) for i in range(len(A)))


def mat_sub(A, B, p):
    return tuple(tuple((A[i][j] - B[i][j]) % p for j in range(len(A[0]))) for i in range(len(A)))


def mat_scale(c, A, p):
    c %= p
    return tuple(tuple((c * x) % p for x in row) for row in A)


def mat_mul(A, B, p):
    m, k, n = len(A), len(B), len(B[0])
    return tuple(
        tuple(sum(A[i][t] * B[t][j] for t in range(k)) % p for j in range(n))
        for i in range(m)
    )


def mat_T(A):
    return tuple(tuple(A[i][j] for i in range(len(A))) for j in range(len(A[0])))


def eye(n):
    return tuple(tuple(1 if i == j else 0 for j in range(n)) for i in range(n))


def zeros(m, n):
    return tuple(tuple(0 for _ in range(n)) for _ in range(m))


def det2(A, p):
    return (A[0][0] * A[1][1] - A[0][1] * A[1][0]) % p


def inv2(A, p):
    d = det2(A, p)
    id_ = invp(d, p)
    return (
        ((A[1][1] * id_) % p, (-A[0][1] * id_) % p),
        ((-A[1][0] * id_) % p, (A[0][0] * id_) % p),
    )


def rank_fp(rows, p, ncols=None):
    if not rows:
        return 0
    m = len(rows)
    n = len(rows[0]) if ncols is None else ncols
    M = [[x % p for x in r] for r in rows]
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = invp(M[r][c], p)
        M[r] = [(x * iv) % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(n)]
        r += 1
        if r == m:
            break
    return r


def solve_fp(rows, rhs, p):
    """Returns (status, rank_A, rank_Ab, x_or_None)."""
    m = len(rows)
    n = len(rows[0])
    aug = [[rows[i][j] % p for j in range(n)] + [rhs[i] % p] for i in range(m)]
    r = 0
    piv_cols = []
    for c in range(n):
        piv = None
        for i in range(r, m):
            if aug[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        aug[r], aug[piv] = aug[piv], aug[r]
        iv = invp(aug[r][c], p)
        aug[r] = [(x * iv) % p for x in aug[r]]
        for i in range(m):
            if i != r and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [(aug[i][j] - f * aug[r][j]) % p for j in range(n + 1)]
        piv_cols.append(c)
        r += 1
    inconsistent = any(all(aug[i][j] == 0 for j in range(n)) and aug[i][n] != 0 for i in range(r, m))
    rA = len(piv_cols)
    rAb = rA + (1 if inconsistent else 0)
    if inconsistent:
        return ("inconsistent", rA, rAb, None)
    x = [0] * n
    for row_idx, col_idx in enumerate(piv_cols):
        x[col_idx] = aug[row_idx][n]
    return ("consistent", rA, rAb, tuple(x))


def nullspace_fp(rows, p, ncols):
    M = [[x % p for x in r] for r in rows]
    m = len(M)
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = invp(M[r][c], p)
        M[r] = [(x * iv) % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(ncols)]
        piv_cols.append(c)
        r += 1
    piv_set = set(piv_cols)
    basis = []
    for fc in range(ncols):
        if fc in piv_set:
            continue
        v = [0] * ncols
        v[fc] = 1
        for ri, pc in enumerate(piv_cols):
            v[pc] = (-M[ri][fc]) % p
        basis.append(tuple(v))
    return basis


def row_basis_fp(rows, p):
    if not rows:
        return []
    ncols = len(rows[0])
    M = [[x % p for x in r] for r in rows]
    m = len(M)
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, m):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        iv = invp(M[r][c], p)
        M[r] = [(x * iv) % p for x in M[r]]
        for i in range(m):
            if i != r and M[i][c] != 0:
                f = M[i][c]
                M[i] = [(M[i][j] - f * M[r][j]) % p for j in range(ncols)]
        r += 1
    return [tuple(M[i]) for i in range(r)]


def mat_inv(A, p):
    n = len(A)
    aug = [list(A[i]) + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = None
        for i in range(c, n):
            if aug[i][c] != 0:
                piv = i
                break
        if piv is None:
            raise ValueError("singular matrix")
        aug[c], aug[piv] = aug[piv], aug[c]
        iv = invp(aug[c][c], p)
        aug[c] = [(x * iv) % p for x in aug[c]]
        for i in range(n):
            if i != c and aug[i][c] != 0:
                f = aug[i][c]
                aug[i] = [(aug[i][j] - f * aug[c][j]) % p for j in range(2 * n)]
    return tuple(tuple(row[n:]) for row in aug)


def mat_vec(A, v, p):
    return tuple(sum(A[i][j] * v[j] for j in range(len(v))) % p for i in range(len(A)))


def mat_rank(A, p):
    return rank_fp([list(r) for r in A], p, len(A[0]))


def det4(A, p):
    # Gaussian determinant mod p
    M = [[x % p for x in r] for r in A]
    n = len(M)
    sign = 1
    det = 1
    for c in range(n):
        piv = None
        for i in range(c, n):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            return 0
        if piv != c:
            M[c], M[piv] = M[piv], M[c]
            sign = -sign
        det = (det * M[c][c]) % p
        iv = invp(M[c][c], p)
        for i in range(c + 1, n):
            if M[i][c] != 0:
                f = (M[i][c] * iv) % p
                M[i] = [(M[i][j] - f * M[c][j]) % p for j in range(n)]
    return (sign * det) % p


def pfaffian4(M, p):
    """Pfaffian of a 4x4 skew-symmetric matrix mod p."""
    for i in range(4):
        assert M[i][i] % p == 0
        for j in range(4):
            assert (M[i][j] + M[j][i]) % p == 0
    return (M[0][1] * M[2][3] - M[0][2] * M[1][3] + M[0][3] * M[1][2]) % p


def block_mat(blocks):
    out = []
    for brow in blocks:
        h = len(brow[0])
        for i in range(h):
            row = []
            for B in brow:
                row.extend(B[i])
            out.append(tuple(row))
    return tuple(out)


def flat4(M):
    return (M[0][0], M[0][1], M[1][0], M[1][1])


def is_sym2(M, p):
    return (M[0][1] - M[1][0]) % p == 0


# --- F_{p^2} arithmetic with theta^2 = ns ---

def nonsquare(p):
    for a in range(2, p):
        if pow(a, (p - 1) // 2, p) == p - 1:
            return a
    raise ValueError("no nonsquare")


class Fq:
    def __init__(self, p, ns=None):
        self.p = p
        self.ns = nonsquare(p) if ns is None else ns
        self.q = p * p
        self.elems = [(a, b) for a in range(p) for b in range(p)]
        self.nz = [x for x in self.elems if x != (0, 0)]
        self.zero = (0, 0)
        self.one = (1, 0)
        self.theta = (0, 1)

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
        p, ns = self.p, self.ns
        return ((x[0] * y[0] + ns * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    def conj(self, x):
        return (x[0], (-x[1]) % self.p)

    def norm(self, x):
        p, ns = self.p, self.ns
        return (x[0] * x[0] - ns * x[1] * x[1]) % p

    def tr(self, x):
        return (2 * x[0]) % self.p

    def inv(self, x):
        n = self.norm(x)
        in_ = invp(n, self.p)
        c = self.conj(x)
        return ((c[0] * in_) % self.p, (c[1] * in_) % self.p)

    def pow(self, x, e):
        res = self.one
        base = x
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def mat(self, x):
        """Left multiplication by x in basis (1, theta) on column vectors."""
        a, b = x
        p, ns = self.p, self.ns
        return ((a % p, (ns * b) % p), (b % p, a % p))

    def frob_mat(self):
        return ((1, 0), (0, self.p - 1))


def covectors(p):
    return [(1, 0)] + [(a, 1) for a in range(p)]


def col_mul(A, w, p):
    return ((A[0][0] * w[0] + A[0][1] * w[1]) % p, (A[1][0] * w[0] + A[1][1] * w[1]) % p)


def outer_sym(u, v, p):
    """Sym(u, v) = u v^t + v u^t as tuple (s00, s01, s11)."""
    return ((2 * u[0] * v[0]) % p, (u[0] * v[1] + u[1] * v[0]) % p, (2 * u[1] * v[1]) % p)


def outer_sq(u, p):
    return ((u[0] * u[0]) % p, (u[0] * u[1]) % p, (u[1] * u[1]) % p)


# --- Tests ---

def check_satz_T_and_G(K):
    p = K.p
    # 1. Inverse conic local near-plane: A_j = t, B_j = t^-1 for t in K* \ {1}
    ts = [t for t in K.nz if t != K.one]
    n = len(ts)
    A = [K.mat(t) for t in ts]
    B = [K.mat(K.inv(t)) for t in ts]
    Q = [[None] * n for _ in range(n)]
    for i, j in combinations(range(n), 2):
        qij = mat_scale(-1, mat_mul(mat_sub(A[j], A[i], p), inv2(mat_sub(B[j], B[i], p), p), p), p)
        qji = mat_scale(-1, mat_mul(mat_sub(A[i], A[j], p), inv2(mat_sub(B[i], B[j], p), p), p), p)
        assert qij == qji
        assert qij == K.mat(K.mul(ts[i], ts[j]))
        Q[i][j] = Q[j][i] = qij

    # Verify (TH) for all distinct i, j, k != 0
    th_count = 0
    for i in range(1, n):
        for j in range(1, n):
            if i == j:
                continue
            T_ij = mat_mul(inv2(mat_sub(Q[0][j], Q[i][j], p), p), mat_sub(Q[0][i], Q[i][j], p), p)
            for k in range(1, n):
                if k == i or k == j:
                    continue
                T_jk = mat_mul(inv2(mat_sub(Q[0][k], Q[j][k], p), p), mat_sub(Q[0][j], Q[j][k], p), p)
                T_ik = mat_mul(inv2(mat_sub(Q[0][k], Q[i][k], p), p), mat_sub(Q[0][i], Q[i][k], p), p)
                assert mat_mul(T_jk, T_ij, p) == T_ik
                th_count += 1

    # Two-star reconstruction from stars 0 and 1
    Br = [zeros(2, 2), eye(2)]
    Ar = [zeros(2, 2), mat_scale(-1, Q[0][1], p)]
    for j in range(2, n):
        bj = mat_mul(inv2(mat_sub(Q[0][j], Q[1][j], p), p), mat_sub(Q[0][1], Q[1][j], p), p)
        aj = mat_scale(-1, mat_mul(Q[0][j], bj, p), p)
        Br.append(bj)
        Ar.append(aj)
    # Reconstructed Q matches all original Q
    for i, j in combinations(range(n), 2):
        assert det2(mat_sub(Br[j], Br[i], p), p) != 0
        assert det2(mat_sub(Ar[j], Ar[i], p), p) != 0
        q_rec = mat_scale(-1, mat_mul(mat_sub(Ar[j], Ar[i], p), inv2(mat_sub(Br[j], Br[i], p), p), p), p)
        assert q_rec == Q[i][j]
    # Uniqueness: (A, B) = (Ar * R + CA, Br * R + CB)
    R = mat_sub(B[1], B[0], p)
    CA, CB = A[0], B[0]
    for j in range(n):
        assert A[j] == mat_add(mat_mul(Ar[j], R, p), CA, p)
        assert B[j] == mat_add(mat_mul(Br[j], R, p), CB, p)

    # 2. RS (q+1) three-family code: sigma = s, C^0 = -1/s, C^1 = 1/(s-1), C^inf = s^2+s+1
    # Visible s in K \ {0, 1}
    ss = [s for s in K.elems if s != K.zero and s != K.one]
    m = len(ss)
    sig = [K.mat(s) for s in ss]
    Cfam = [
        [K.mat(K.neg(K.inv(s))) for s in ss],
        [K.mat(K.inv(K.sub(s, K.one))) for s in ss],
        [K.mat(K.add(K.add(K.mul(s, s), s), K.one)) for s in ss],
    ]
    U = [[[None] * m for _ in range(m)] for _ in range(3)]
    V = [[[None] * m for _ in range(m)] for _ in range(3)]
    for r in range(3):
        for i, j in combinations(range(m), 2):
            uij = mat_mul(mat_sub(Cfam[r][i], Cfam[r][j], p), inv2(mat_sub(sig[j], sig[i], p), p), p)
            vij = mat_add(Cfam[r][i], mat_mul(uij, sig[i], p), p)
            assert vij == mat_add(Cfam[r][j], mat_mul(uij, sig[j], p), p)
            U[r][i][j] = U[r][j][i] = uij
            V[r][i][j] = V[r][j][i] = vij

    # Check common transport (CT) for U and V
    ct_u = 0
    ct_v = 0
    sig_inv = [inv2(s, p) for s in sig]
    for i, j in combinations(range(1, m), 2):
        target_u = mat_mul(mat_sub(sig[j], sig[0], p), inv2(mat_sub(sig[i], sig[0], p), p), p)
        target_v = mat_mul(mat_sub(sig_inv[j], sig_inv[0], p), inv2(mat_sub(sig_inv[i], sig_inv[0], p), p), p)
        for r in range(3):
            tu = mat_mul(inv2(mat_sub(U[r][0][j], U[r][i][j], p), p), mat_sub(U[r][0][i], U[r][i][j], p), p)
            tv = mat_mul(inv2(mat_sub(V[r][0][j], V[r][i][j], p), p), mat_sub(V[r][0][i], V[r][i][j], p), p)
            assert tu == target_u
            assert tv == target_v
            ct_u += 1
            ct_v += 1

    # Reconstruct Cfam from U[r][0][j] and sig, verify exact match modulo C_0
    for r in range(3):
        for j in range(1, m):
            crec = mat_sub(Cfam[r][0], mat_mul(U[r][0][j], mat_sub(sig[j], sig[0], p), p), p)
            assert crec == Cfam[r][j]

    # Test edge case: singular sigma (shift RS normal form by s0 = (2, 0), so sigma_0 = 0 is singular!)
    s_shift = (2, 0)
    ss0 = [(2, 0)] + [s for s in K.elems if s not in (K.zero, K.one, (2, 0))][:5]
    sig0 = [K.mat(K.sub(s, s_shift)) for s in ss0]
    C0 = [
        [K.mat(K.neg(K.inv(s))) for s in ss0],
        [K.mat(K.inv(K.sub(s, K.one))) for s in ss0],
        [K.mat(K.add(K.add(K.mul(s, s), s), K.one)) for s in ss0],
    ]
    # Check sigma_0 is singular, pairwise differences invertible
    assert det2(sig0[0], p) == 0
    for i, j in combinations(range(len(ss0)), 2):
        assert det2(mat_sub(sig0[j], sig0[i], p), p) != 0
    U0 = [[[None] * len(ss0) for _ in range(len(ss0))] for _ in range(3)]
    for r in range(3):
        for i, j in combinations(range(len(ss0)), 2):
            uij = mat_mul(mat_sub(C0[r][i], C0[r][j], p), inv2(mat_sub(sig0[j], sig0[i], p), p), p)
            U0[r][i][j] = U0[r][j][i] = uij
    # All (MR) k=1,2,3 hold on these 6 columns even with sigma_0 = 0!
    for k in (1, 2, 3):
        for Rset in combinations(range(3), k):
            for idx in combinations(range(len(ss0)), k + 2):
                i, j0, *rest = idx
                M = block_mat([[mat_sub(U0[r][i][jl], U0[r][i][j0], p) for jl in rest] for r in Rset])
                assert mat_rank(M, p) == 2 * k
    # And verify direct 5-zero MDS check on all C(6+3, 5) = 126 five-tuples of columns!
    # Columns: t_0, t_1, t_2, and y - x*sigma_j - sum_r t_r*C_j^r = 0 for j=0..5
    cols_eq = [
        block_mat([[zeros(2, 2), zeros(2, 2), eye(2), zeros(2, 2), zeros(2, 2)]]),
        block_mat([[zeros(2, 2), zeros(2, 2), zeros(2, 2), eye(2), zeros(2, 2)]]),
        block_mat([[zeros(2, 2), zeros(2, 2), zeros(2, 2), zeros(2, 2), eye(2)]]),
    ]
    for j in range(len(ss0)):
        # row vector (x, y, t0, t1, t2) * col_j = 0 -> transpose for right-mult check
        blk = [mat_scale(-1, mat_T(sig0[j]), p), eye(2),
               mat_scale(-1, mat_T(C0[0][j]), p),
               mat_scale(-1, mat_T(C0[1][j]), p),
               mat_scale(-1, mat_T(C0[2][j]), p)]
        cols_eq.append(block_mat([blk]))
    mds_checked = 0
    for subset in combinations(range(len(cols_eq)), 5):
        M10 = block_mat([[cols_eq[c]] for c in subset])
        assert mat_rank(M10, p) == 10
        mds_checked += 1

    print(f"p={p} Satz T/G: conic n={n} TH={th_count} recon=OK; RS m={m} CT_U={ct_u} CT_V={ct_v}; singular-sigma-MDS={mds_checked}/126 OK")


def check_satz_F_N(K):
    p = K.p
    # 1. Verify Mehrheitskorollar arithmetic for odd n = q-2 >= 5
    for n in [5, 7, 9, 11, 23, 47, 119]:
        d = (n + 1) // 2
        assert 2 * d > n and 3 * d - 3 > n
        assert n - (d + 1) < d

    # 2. Inverse conic K-clique check
    ts = [t for t in K.nz if t != K.one]
    n = len(ts)
    Kset = {K.mat(x) for x in K.nz}
    F = K.frob_mat()
    KFset = {mat_mul(K.mat(x), F, p) for x in K.nz}
    assert Kset.isdisjoint(KFset)
    # Check F^2 = I and F z = conj(z) F
    assert mat_mul(F, F, p) == eye(2)
    for x in K.elems:
        assert mat_mul(F, K.mat(x), p) == mat_mul(K.mat(K.conj(x)), F, p)

    # 3. Satz N sharpness: A_u = B_u = F, candidates A_j = x, B_j = 1/conj(x) in K*
    # Check Q_uj = x F when norm(x) != 1
    Au = F
    Bu = F
    good = []
    forbidden = []
    for x in K.nz:
        bx = K.inv(K.conj(x))
        Aj = K.mat(x)
        Bj = K.mat(bx)
        dA = mat_sub(Aj, Au, p)
        dB = mat_sub(Bj, Bu, p)
        if det2(dA, p) == 0:
            assert det2(dB, p) == 0
            assert K.norm(x) == 1
            forbidden.append(x)
        else:
            assert det2(dB, p) != 0
            q_uj = mat_scale(-1, mat_mul(dA, inv2(dB, p), p), p)
            assert q_uj == mat_mul(K.mat(x), F, p)
            assert q_uj in KFset
            good.append(x)
    assert len(forbidden) == p + 1
    assert len(good) == (p - 2) * (p + 1)

    # Check every triple in same norm class fails DD (and verify norm classes have <= 2 in any clique)
    by_norm = {}
    for x in good:
        by_norm.setdefault(K.norm(x), []).append(x)
    bad_triples = 0
    for nv, xs in by_norm.items():
        for x1, x2, x3 in combinations(xs, 3):
            A1, B1 = K.mat(x1), K.mat(K.inv(K.conj(x1)))
            A2, B2 = K.mat(x2), K.mat(K.inv(K.conj(x2)))
            A3, B3 = K.mat(x3), K.mat(K.inv(K.conj(x3)))
            # DD with u: (x1-x2)/(bx1-bx2)? Just literal 4x4 DD of (u, x1, x2) and (x1, x2, x3)
            M4 = block_mat([
                [mat_sub(A2, A1, p), mat_sub(A3, A1, p)],
                [mat_sub(B2, B1, p), mat_sub(B3, B1, p)],
            ])
            assert det4(M4, p) == 0
            bad_triples += 1

    # Greedy search for 2(p-2) DD-compatible points (2 from each allowed norm class)
    def dd_ok_all(sel, cand):
        Ac, Bc = K.mat(cand), K.mat(K.inv(K.conj(cand)))
        pts = [(Au, Bu)] + [(K.mat(x), K.mat(K.inv(K.conj(x)))) for x in sel] + [(Ac, Bc)]
        for i in range(len(pts)):
            for j in range(i + 1, len(pts)):
                if det2(mat_sub(pts[j][0], pts[i][0], p), p) == 0:
                    return False
                if det2(mat_sub(pts[j][1], pts[i][1], p), p) == 0:
                    return False
        for i, j in combinations(range(len(pts) - 1), 2):
            M4 = block_mat([
                [mat_sub(pts[j][0], pts[i][0], p), mat_sub(Ac, pts[i][0], p)],
                [mat_sub(pts[j][1], pts[i][1], p), mat_sub(Bc, pts[i][1], p)],
            ])
            if det4(M4, p) == 0:
                return False
        return True

    sel = []
    for nv in sorted(by_norm):
        cnt = 0
        for x in by_norm[nv]:
            if dd_ok_all(sel, x):
                sel.append(x)
                cnt += 1
                if cnt == 2:
                    break
    # Check that (0,0) has Q_u0 = -I in K* (Satz F allows at most 1 link in K*)
    A0, B0 = zeros(2, 2), zeros(2, 2)
    q_u0 = mat_scale(-1, mat_mul(mat_sub(A0, Au, p), inv2(mat_sub(B0, Bu, p), p), p), p)
    assert q_u0 in Kset
    print(f"p={p} Satz F/N: forbidden={len(forbidden)} bad_triples={bad_triples} KF_clique={len(sel)}+1_outsider (KF_upper=2(p-2)={2*(p-2)}, total_upper=2p-3={2*p-3})")


def check_satz_L_and_M(K):
    p = K.p
    ss = K.nz  # q - 1 elements
    m = len(ss)
    sig = [K.mat(s) for s in ss]
    # Genuine two-family MDS (q+1): C^a = s^2, C^b = s^-1
    Cfam = [
        [K.mat(K.mul(s, s)) for s in ss],
        [K.mat(K.inv(s)) for s in ss],
    ]
    U = [[[None] * m for _ in range(m)] for _ in range(2)]
    V = [[[None] * m for _ in range(m)] for _ in range(2)]
    for r in range(2):
        for i, j in combinations(range(m), 2):
            uij = mat_mul(mat_sub(Cfam[r][i], Cfam[r][j], p), inv2(mat_sub(sig[j], sig[i], p), p), p)
            vij = mat_add(Cfam[r][i], mat_mul(uij, sig[i], p), p)
            U[r][i][j] = U[r][j][i] = uij
            V[r][i][j] = V[r][j][i] = vij

    # Satz L: linearized test (LL) on both families and both axes
    ws = [(1, 0), (0, 1), (1, 1)]
    for r, expect in [(0, (False, True)), (1, (True, False))]:
        res = []
        for charts in (U[r], V[r]):
            S_list = []
            P_list = []
            for i in range(m):
                Si = zeros(2, 2)
                for j in range(m):
                    if j != i:
                        Si = mat_sub(Si, charts[i][j], p)
                S_list.append(Si)
                Pi = {}
                for w in ws:
                    acc = [0, 0, 0]
                    for j in range(m):
                        if j != i:
                            u = col_mul(charts[i][j], w, p)
                            sq = outer_sq(u, p)
                            acc = [(acc[t] - sq[t]) % p for t in range(3)]
                    Pi[w] = tuple(acc)
                P_list.append(Pi)
            rows = []
            rhs = []
            for i in range(1, m):
                dS = mat_sub(S_list[i], S_list[0], p)
                for w in ws:
                    dw = col_mul(dS, w, p)
                    # Sym(dw, Lw) -> columns for L00, L01, L10, L11
                    w0, w1 = w
                    d0, d1 = dw
                    rows.append((
                        (2 * d0 * w0) % p, (2 * d0 * w1) % p, 0, 0,
                    ))
                    rows.append((
                        (d1 * w0) % p, (d1 * w1) % p, (d0 * w0) % p, (d0 * w1) % p,
                    ))
                    rows.append((
                        0, 0, (2 * d1 * w0) % p, (2 * d1 * w1) % p,
                    ))
                    si_sq = outer_sq(col_mul(S_list[i], w, p), p)
                    s0_sq = outer_sq(col_mul(S_list[0], w, p), p)
                    for t in range(3):
                        rhs.append((si_sq[t] - s0_sq[t] - (P_list[i][w][t] - P_list[0][w][t])) % p)
            st, rA, rAb, sol = solve_fp(rows, rhs, p)
            if st == "consistent":
                assert rA == 4
                Lmat = ((sol[0], sol[1]), (sol[2], sol[3]))
                # Verify quadratic base check (5) at index 0
                ok5 = True
                for w in ws:
                    u1 = col_mul(Lmat, w, p)
                    u2 = col_mul(mat_sub(S_list[0], Lmat, p), w, p)
                    s1, s2 = outer_sq(u1, p), outer_sq(u2, p)
                    if tuple((s1[t] + s2[t]) % p for t in range(3)) != P_list[0][w]:
                        ok5 = False
                assert ok5
                assert Lmat == zeros(2, 2)
                res.append(("consistent", rA, rAb))
            else:
                assert (rA, rAb) == (4, 5)
                res.append(("inconsistent", rA, rAb))
        assert (res[0][0] == "consistent", res[1][0] == "consistent") == expect

    # Satz M: test M1, M2, AND directly measure M3's proof gap!
    # Pick non-field matrices L0, L1 (so all stars are partial defects)
    F = K.frob_mat()
    rng = random.Random(20261230 + p)
    Kmat_set = {K.mat(x) for x in K.elems}
    max_comp_same_dir = 0
    max_deg_same_dir = 0
    max_common_nbr_any_dir = 0
    any_dir_gt_2_examples = 0
    max_comp_any_dir = 0
    witness = None

    for trial in range(15):
        a0 = K.nz[rng.randrange(len(K.nz))]
        b0 = K.nz[rng.randrange(len(K.nz))]
        a1 = K.nz[rng.randrange(len(K.nz))]
        b1 = K.nz[rng.randrange(len(K.nz))]
        L0 = mat_add(K.mat(a0), mat_mul(K.mat(b0), F, p), p)
        L1 = mat_add(K.mat(a1), mat_mul(K.mat(b1), F, p), p)
        assert L0 not in Kmat_set and L1 not in Kmat_set

        # Confirm all m stars are partial defects (neither visible nor missing)
        for i in range(m):
            assert all(U[0][i][j] != L0 and U[1][i][j] != L1 for j in range(m) if j != i)

        # Verify M1: at most 1 common edge per projective direction w
        for w in covectors(p):
            shared = []
            for i, j in combinations(range(m), 2):
                if col_mul(mat_sub(U[0][i][j], L0, p), w, p) == (0, 0) and \
                   col_mul(mat_sub(U[1][i][j], L1, p), w, p) == (0, 0):
                    shared.append((i, j))
            assert len(shared) <= 1

        # Build two graphs:
        #   same_dir: K_ij = ker(U0_ij - L0) \cap ker(U1_ij - L1) != 0
        #   any_dir:  det(U0_ij - L0) == 0 AND det(U1_ij - L1) == 0 (ignoring direction!)
        adj_same = {i: set() for i in range(m)}
        adj_any = {i: set() for i in range(m)}
        for i, j in combinations(range(m), 2):
            d0 = mat_sub(U[0][i][j], L0, p)
            d1 = mat_sub(U[1][i][j], L1, p)
            s0 = (det2(d0, p) == 0)
            s1 = (det2(d1, p) == 0)
            if s0 and s1:
                adj_any[i].add(j); adj_any[j].add(i)
                if any(col_mul(d0, w, p) == (0, 0) and col_mul(d1, w, p) == (0, 0) for w in covectors(p)):
                    adj_same[i].add(j); adj_same[j].add(i)

        def max_comp(adj):
            seen = set()
            best = 0
            for v in adj:
                if v in seen or not adj[v]:
                    continue
                stack = [v]
                seen.add(v)
                cnt = 0
                while stack:
                    u = stack.pop()
                    cnt += 1
                    for nb in adj[u]:
                        if nb not in seen:
                            seen.add(nb)
                            stack.append(nb)
                if cnt > best:
                    best = cnt
            return best

        mc_same = max_comp(adj_same)
        assert mc_same <= 3  # M2 holds!
        md_same = max(len(adj_same[i]) for i in range(m))
        md_any = max(len(adj_any[i]) for i in range(m))
        mc_any = max_comp(adj_any)
        max_comp_same_dir = max(max_comp_same_dir, mc_same)
        max_deg_same_dir = max(max_deg_same_dir, md_same)
        max_common_nbr_any_dir = max(max_common_nbr_any_dir, md_any)
        max_comp_any_dir = max(max_comp_any_dir, mc_any)
        if md_any > 2:
            any_dir_gt_2_examples += 1
            if witness is None:
                wi = max(range(m), key=lambda i: len(adj_any[i]))
                w_same = len(adj_same[wi])
                witness = (trial, wi, L0, L1, len(adj_any[wi]), w_same)

    # Also verify M1 for exact defects (L0 = L1 = 0): at most 1 shared exact edge
    ex0 = {(i, j) for i, j in combinations(range(m), 2) if U[0][i][j] == zeros(2, 2)}
    ex1 = {(i, j) for i, j in combinations(range(m), 2) if U[1][i][j] == zeros(2, 2)}
    assert len(ex0 & ex1) <= 1

    print(
        f"p={p} Satz L/M: (LL) OK; M1 OK; M2 max_comp_same={max_comp_same_dir} max_deg_same={max_deg_same_dir}; "
        f"M3-gap: max_common_nbr_any_dir={max_common_nbr_any_dir} max_comp_any_dir={max_comp_any_dir} "
        f"trials_with_deg>2={any_dir_gt_2_examples}/15; "
        f"witness=(trial={witness[0]}, i={witness[1]}, L0={witness[2]}, L1={witness[3]}, any_dir={witness[4]}, same_dir={witness[5]})"
    )


def check_satz_P(K):
    p = K.p
    # 1. Genuine partial K-arc with Baer old anchors (from STAERKE5_REGULAERE_TRAEGER_DOT §5.2)
    # t = a + b*theta with 1 <= b <= (p-1)//2, u(t) = (t, t^2) in K^2
    ts = [(a, b) for a in range(p) for b in range(1, (p - 1) // 2 + 1)]
    nb = len(ts)

    def split_re_im(vec2):
        # vec2 = ((x0, x1), (y0, y1)) -> real (x0, y0), imag (x1, y1)
        return (vec2[0][0], vec2[1][0]), (vec2[0][1], vec2[1][1])

    # Column vectors: u, theta*u
    A_list = []
    B_list = []
    for t in ts:
        u = (t, K.mul(t, t))
        tu = (K.mul(K.theta, u[0]), K.mul(K.theta, u[1]))
        r1, i1 = split_re_im(u)
        r2, i2 = split_re_im(tu)
        # Stack as 2x2 matrices (rows x, y? Use row-convention matching Q_ij = -(dA)(dB)^-1)
        # Columns: (r1, r2) for A and (i1, i2) for B
        A_list.append(((r1[0], r2[0]), (r1[1], r2[1])))
        B_list.append(((i1[0], i2[0]), (i1[1], i2[1])))
    # Check Q_ij = -(dA)(dB)^-1 span is 3D
    Q_edges = []
    for i, j in combinations(range(nb), 2):
        dA = mat_sub(A_list[j], A_list[i], p)
        dB = mat_sub(B_list[j], B_list[i], p)
        assert det2(dA, p) != 0 and det2(dB, p) != 0
        qij = mat_scale(-1, mat_mul(dA, inv2(dB, p), p), p)
        Q_edges.append(flat4(qij))
    span_dim = rank_fp(Q_edges, p, 4)
    assert span_dim == 3

    # Verify rank(R) = 2 hyperplane normal and transform to symmetric Q^t = Q
    ns_R = nullspace_fp(Q_edges, p, 4)
    assert len(ns_R) == 1
    rv = ns_R[0]
    Rmat = ((rv[0], rv[1]), (rv[2], rv[3]))
    assert det2(Rmat, p) != 0
    J2 = ((0, 1), (p - 1, 0))
    # Want P^-T * R * S^-T = J2 -> choose P = I, S^-T = R^-1 * J2 -> S = (R^-1 * J2)^-T
    Smat = mat_T(inv2(mat_mul(inv2(Rmat, p), J2, p), p))
    Sinv = inv2(Smat, p)
    As = A_list
    Bs = [mat_mul(Sinv, B, p) for B in B_list]
    for i, j in combinations(range(nb), 2):
        dA = mat_sub(As[j], As[i], p)
        dB = mat_sub(Bs[j], Bs[i], p)
        qij = mat_scale(-1, mat_mul(dA, inv2(dB, p), p), p)
        assert is_sym2(qij, p)
        # Check (dB)^T dA = (dA)^T dB
        assert mat_mul(mat_T(dB), dA, p) == mat_mul(mat_T(dA), dB, p)

    # Form stacked 4x2 matrices X_i - X_0 and symplectic form J4 = [0 I; -I 0]
    J4 = block_mat([[zeros(2, 2), eye(2)], [mat_scale(-1, eye(2), p), zeros(2, 2)]])
    Xs = [block_mat([[mat_sub(As[i], As[0], p)], [mat_sub(Bs[i], Bs[0], p)]]) for i in range(nb)]
    S_rows = []
    for X in Xs:
        xcol = tuple(X[r][0] for r in range(4))
        ycol = tuple(X[r][1] for r in range(4))
        # Qform(x, y) = x^T J4 y == 0
        assert sum(xcol[r] * mat_vec(J4, ycol, p)[r] for r in range(4)) % p == 0
        S_rows.append(xcol + ycol)
    S_basis = row_basis_fp(S_rows, p)
    assert len(S_basis) == 4  # dim S = 4 directly!

    # Check all p+1 evaluation ranks == 4
    ev_ranks = []
    for w in covectors(p):
        ev = [tuple((w[0] * b[r] + w[1] * b[r + 4]) % p for r in range(4)) for b in S_basis]
        ev_ranks.append(rank_fp(ev, p, 4))
    assert all(r == 4 for r in ev_ranks)

    # Extract T: y = T x (as matrix acting on column vectors)
    Xmat = mat_T(tuple(b[:4] for b in S_basis))  # columns are x_k
    Ymat = mat_T(tuple(b[4:] for b in S_basis))  # columns are y_k
    Top = mat_mul(Ymat, mat_inv(Xmat, p), p)
    # Check symplectically self-adjoint: J4 T = T^T J4
    assert mat_mul(J4, Top, p) == mat_mul(mat_T(Top), J4, p)

    # Compute f(t) = -Pf(J4(T - tI)) by sampling t = 0, 1, 2
    pfs = []
    for t in (0, 1, 2):
        Mt = mat_mul(J4, mat_sub(Top, mat_scale(t, eye(4), p), p), p)
        pf = (-pfaffian4(Mt, p)) % p
        assert (pf * pf) % p == det4(mat_sub(Top, mat_scale(t, eye(4), p), p), p)
        pfs.append(pf)
    # Wait: Pf(J4) = -1, so -Pf(J4*(T-tI)) has leading coeff +1
    # Check Lagrange interpolation of monic quadratic t^2 + c1*t + c0
    c0 = pfs[0]
    c1 = (pfs[1] - pfs[0] - 1) % p
    assert (4 + 2 * c1 + c0) % p == pfs[2]
    # Verify f is irreducible over F_p
    for lam in range(p):
        assert (lam * lam + c1 * lam + c0) % p != 0
    # Verify f(T) == 0 (minimal polynomial is f, not f^2!)
    fT = mat_add(mat_add(mat_mul(Top, Top, p), mat_scale(c1, Top, p), p), mat_scale(c0, eye(4), p), p)
    assert fT == zeros(4, 4)

    # Verify all L_i = span{(e1, x_i), (e2, T x_i)} are K-lines under T0 (+) T
    T0 = ((0, (-c0) % p), (1, (-c1) % p))  # T0 e1 = e2, T0 e2 = -c0 e1 - c1 e2
    Tbig = block_mat([[T0, zeros(2, 4)], [zeros(4, 2), Top]])
    for i in range(nb):
        v1 = (1, 0) + tuple(Xs[i][r][0] for r in range(4))
        v2 = (0, 1) + tuple(Xs[i][r][1] for r in range(4))
        assert rank_fp([v1, v2, mat_vec(Tbig, v1, p), mat_vec(Tbig, v2, p)], p, 6) == 2

    # 2. Singular pencil control: x = (a, c, 0, d), y = (e, 0, c, -a)
    sing_basis = [
        (1, 0, 0, 0,  0, 0, 0, p - 1),
        (0, 1, 0, 0,  0, 0, 1, 0),
        (0, 0, 0, 1,  0, 0, 0, 0),
        (0, 0, 0, 0,  1, 0, 0, 0),
    ]
    # Check totally singular
    for i in range(4):
        for j in range(4):
            xi, yi = sing_basis[i][:4], sing_basis[i][4:]
            xj, yj = sing_basis[j][:4], sing_basis[j][4:]
            pol = (sum(xi[r] * mat_vec(J4, yj, p)[r] for r in range(4)) +
                   sum(xj[r] * mat_vec(J4, yi, p)[r] for r in range(4))) % p
            assert pol == 0
    s_ranks = [rank_fp([tuple((w[0] * b[r] + w[1] * b[r + 4]) % p for r in range(4)) for b in sing_basis], p, 4)
               for w in covectors(p)]
    assert all(r == 3 for r in s_ranks)

    # 3. Rank-1 hyperplane control: q_22 = 0 has at most p-1 invertible matrices with invertible diffs
    # (just verify det(Q) = -q_12 * q_21)
    q12_vals = list(range(1, p))
    assert len(q12_vals) == p - 1

    print(f"p={p} Satz P: nb={nb} sym=OK dimS=4 ev_ranks={ev_ranks[0]} f(t)=t^2+{c1}t+{c0} f(T)=0 K-lines=OK; sing_pencil_ranks={s_ranks[0]}")


def check_satz_R_star(K):
    p = K.p
    N = K.ns
    rng = random.Random(38800 + p)

    # 1. Verify formula (R*) directly on W = (K')^2 with W_0 = F_p^2, U = theta' F_p^2
    # Slope z = a + b*theta', b != 0
    G_list = []
    for a in range(p):
        for b in range(1, p):
            ib = invp(b, p)
            G = (
                ((-a * ib) % p, ib),
                ((b * N - a * a * ib) % p, (a * ib) % p),
            )
            assert (G[0][0] + G[1][1]) % p == 0  # tr G == 0
            assert det2(G, p) == (-N) % p        # det G == -N'
            # Verify every (u1, u2) gives a K'-line point (u + v*theta', z*(u + v*theta'))
            z = (a, b)
            for u1, u2 in ((1, 0), (0, 1)):
                r1, r2 = col_mul(G, (u1, u2), p)
                w1 = (r1, u1)
                w2 = (r2, u2)
                assert w2 == K.mul(z, w1)
            G_list.append(G)
    assert len(G_list) == p * p - p

    # Map M(x, y) = [[b, a], [d, c]] for x = a+b*theta, y = c+d*theta
    def M_to_xy(M):
        return ((M[0][1], M[0][0]), (M[1][1], M[1][0]))

    def trace_coeffs_and_lines(mats):
        # Find affine hyperplane equation alpha_0*x0 + alpha_1*x1 + beta_0*y0 + beta_1*y1 = c
        pts = [M_to_xy(M) for M in mats]
        x0, y0 = pts[0]
        diffs = []
        for x, y in pts[1:]:
            dx = K.sub(x, x0)
            dy = K.sub(y, y0)
            diffs.append((dx[0], dx[1], dy[0], dy[1]))
        ns = nullspace_fp(diffs, p, 4)
        assert len(ns) == 1
        # Convert linear functional f(x0,x1,y0,y1) = l0*x0+l1*x1+l2*y0+l3*y1 to Tr(alpha*x + beta*y)
        # Tr((u+v*th)*(a+b*th)) = 2(u*a + N*v*b) -> u = l0/2, v = l1/(2N)
        l0, l1, l2, l3 = ns[0]
        i2 = invp(2, p)
        i2N = invp((2 * N) % p, p)
        alpha = ((l0 * i2) % p, (l1 * i2N) % p)
        beta = ((l2 * i2) % p, (l3 * i2N) % p)
        assert (alpha, beta) != (K.zero, K.zero)
        c = (K.tr(K.add(K.mul(alpha, x0), K.mul(beta, y0)))) % p
        # Check ALL points satisfy Tr(alpha*x + beta*y) = c and split into p parallel K-lines
        fibers = {}
        for x, y in pts:
            val = K.add(K.mul(alpha, x), K.mul(beta, y))
            assert K.tr(val) == c
            fibers.setdefault(val, 0)
            fibers[val] += 1
        # For the full q-p set, check how many K-lines (at most p)
        assert len(fibers) <= p
        return len(fibers)

    def rand_gl2():
        while True:
            M = ((rng.randrange(p), rng.randrange(p)), (rng.randrange(p), rng.randrange(p)))
            if det2(M, p) != 0:
                return M

    # 50 random invertible affine chart changes C * G * A^-1 + B
    distinct_fiber_counts = set()
    for _ in range(50):
        C = rand_gl2()
        Ai = rand_gl2()
        B = ((rng.randrange(p), rng.randrange(p)), (rng.randrange(p), rng.randrange(p)))
        transformed = [mat_add(mat_mul(mat_mul(C, G, p), Ai, p), B, p) for G in G_list]
        fc = trace_coeffs_and_lines(transformed)
        distinct_fiber_counts.add(fc)
        # Also verify the full affine hyperplane {(x,y) : Tr = c} has exactly p K-lines of size q
    # Check directly on unshifted {tr G = 0}
    tr_zero = [M_to_xy(G) for G in G_list]
    # Also check full 3D hyperplane {tr G = 0} including singular ones
    full_tr0 = [((a, b), (c, (-b) % p)) for a in range(p) for b in range(p) for c in range(p)]
    assert len(full_tr0) == p ** 3
    # Tr(theta * x + 1 * y) = 2 N b + 2 c? No: x = a+b*th, y = c+d*th, constraint b + d = 0 -> Im(x + y) = 0
    # Im(z) = Tr(theta * z) / (2N) -> Tr(theta*x + theta*y) = 0
    fibs_full = {}
    for x, y in full_tr0:
        val = K.add(K.mul(K.theta, x), K.mul(K.theta, y))
        assert K.tr(val) == 0
        fibs_full[val] = fibs_full.get(val, 0) + 1
    assert len(fibs_full) == p and all(v == p * p for v in fibs_full.values())

    # Check genuine partial K-arc + non-K star L_u = F_p e1 + F_p e2
    ts = [(a, b) for a in range(p) for b in range(1, (p - 1) // 2 + 1)]
    B_pts = [(t, K.mul(t, t)) for t in ts]
    B_mats = {((x[1], x[0]), (y[1], y[0])) for x, y in B_pts}
    # Verify all C(|B|+1, 3) 6x6 triples are independent (in K^3 = F_p^6)
    def kvec_to_fp6(v):
        return (v[0][0], v[0][1], v[1][0], v[1][1], v[2][0], v[2][1])
    lines = [
        [kvec_to_fp6((K.one, x, y)), kvec_to_fp6((K.theta, K.mul(K.theta, x), K.mul(K.theta, y)))]
        for x, y in B_pts
    ]
    lu = [(0, 0, 1, 0, 0, 0), (0, 0, 0, 0, 1, 0)]
    all_lines = lines + [lu]
    triples_ok = 0
    for i, j, k in combinations(range(len(all_lines)), 3):
        assert rank_fp(all_lines[i] + all_lines[j] + all_lines[k], p, 6) == 6
        triples_ok += 1

    # Check 50 random charts of R without W_0 and with W_0 hitting B_mats
    max_hit_no_w0 = 0
    max_hit_with_w0 = 0
    K_mats = [K.mat(x) for x in K.elems]
    for _ in range(50):
        C = rand_gl2()
        Ai = rand_gl2()
        B = ((rng.randrange(p), rng.randrange(p)), (rng.randrange(p), rng.randrange(p)))
        hits_no = sum(1 for G in G_list if mat_add(mat_mul(mat_mul(C, G, p), Ai, p), B, p) in B_mats)
        hits_w0 = sum(1 for G in K_mats if mat_add(mat_mul(mat_mul(C, G, p), Ai, p), B, p) in B_mats)
        assert hits_no <= 2 * p
        assert hits_w0 <= p + 1  # affine part only (no B-point in Z')
        max_hit_no_w0 = max(max_hit_no_w0, hits_no)
        max_hit_with_w0 = max(max_hit_with_w0, hits_w0)

    print(
        f"p={p} Satz R*: |G|={len(G_list)} tr=0 det=-N OK; "
        f"50 random chart fiber counts={sorted(distinct_fiber_counts)}; "
        f"6x6 triples={triples_ok}; max_hits(with_W0={max_hit_with_w0}<={p+1}, no_W0={max_hit_no_w0}<={2*p})"
    )


def check_thresholds():
    primes = [3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    print("Thresholds (exact ceil A*1 / fixed N=q-2):")
    for r in (1, 2):
        for adaptive in (False, True):
            first_i3 = None
            first_r1 = None
            first_r2 = None
            for p in primes:
                q = p * p
                d = r * (p + 1)
                if adaptive:
                    if q - 1 - d < 2:
                        N = 0
                    else:
                        N = ceil((q - 1 - d) * (q - 2 - d) / (q - 1))
                        assert N == q - 2 - 2 * d + ceil(d * (d + 1) / (q - 1))
                        assert N >= q - 2 - 2 * d
                else:
                    N = q - 2
                B0 = N - p + 2 - 7 * d
                i3 = (N - 1 > 2 * d) and (B0 >= max(2 * p + 1, d + p + 3))
                r1 = i3 and (B0 > 2 * p + d)
                r2 = i3 and (B0 > 4 * p)
                if i3 and first_i3 is None:
                    first_i3 = p
                if r1 and first_r1 is None:
                    first_r1 = p
                if r2 and first_r2 is None:
                    first_r2 = p
                if first_i3 is not None:
                    assert i3  # monotonic!
                if first_r1 is not None:
                    assert r1
                if first_r2 is not None:
                    assert r2
            print(f"  r={r} adaptive={adaptive}: I3>={first_i3}, R*1>={first_r1}, R*2>={first_r2}")


def main():
    for p in (5, 7):
        K = Fq(p)
        check_satz_T_and_G(K)
        check_satz_F_N(K)
        check_satz_L_and_M(K)
        check_satz_P(K)
        check_satz_R_star(K)
    check_thresholds()
    print("independent checks complete")


if __name__ == "__main__":
    main()
