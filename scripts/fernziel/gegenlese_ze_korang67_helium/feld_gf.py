"""Minimal finite field and linear algebra helpers (stdlib only)."""
from itertools import product


class PrimeField:
    """Prime field F_p."""

    def __init__(self, p: int):
        self.p = p
        self.q = p
        self.zero = 0
        self.one = 1
        self.elems = list(range(p))

    def add(self, a, b):
        return (a + b) % self.p

    def sub(self, a, b):
        return (a - b) % self.p

    def mul(self, a, b):
        return (a * b) % self.p

    def neg(self, a):
        return (-a) % self.p

    def inv(self, a):
        if a % self.p == 0:
            raise ZeroDivisionError("Inverse of 0 in F_p")
        return pow(a % self.p, -1, self.p)

    def div(self, a, b):
        return (a * self.inv(b)) % self.p

    def pow(self, a, e):
        return pow(a % self.p, e, self.p)


class BinaryExtField:
    """GF(2^m) with irreducible polynomial mod_poly (bitmask)."""

    def __init__(self, m: int, mod_poly: int):
        self.m = m
        self.q = 1 << m
        self.mod_poly = mod_poly
        self.zero = 0
        self.one = 1
        self.elems = list(range(self.q))

    def add(self, a, b):
        return a ^ b

    def sub(self, a, b):
        return a ^ b

    def neg(self, a):
        return a

    def mul(self, a, b):
        res = 0
        aa, bb = a, b
        while bb:
            if bb & 1:
                res ^= aa
            bb >>= 1
            aa <<= 1
            if aa & self.q:
                aa ^= self.mod_poly
        return res

    def pow(self, a, e):
        res = 1
        base = a
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, a):
        if a == 0:
            raise ZeroDivisionError("Inverse of 0 in GF(2^m)")
        return self.pow(a, self.q - 2)

    def div(self, a, b):
        return self.mul(a, self.inv(b))


class GF9:
    """GF(9) = F_3[x] / (x^2 + 1). Elements are (a0, a1)."""

    def __init__(self):
        self.q = 9
        self.zero = (0, 0)
        self.one = (1, 0)
        self.elems = [(a, b) for a in range(3) for b in range(3)]

    def add(self, u, v):
        return ((u[0] + v[0]) % 3, (u[1] + v[1]) % 3)

    def sub(self, u, v):
        return ((u[0] - v[0]) % 3, (u[1] - v[1]) % 3)

    def neg(self, u):
        return ((-u[0]) % 3, (-u[1]) % 3)

    def mul(self, u, v):
        # x^2 = -1 = 2 mod 3
        a0, a1 = u
        b0, b1 = v
        return ((a0 * b0 - a1 * b1) % 3, (a0 * b1 + a1 * b0) % 3)

    def pow(self, u, e):
        res = self.one
        base = u
        while e > 0:
            if e & 1:
                res = self.mul(res, base)
            base = self.mul(base, base)
            e >>= 1
        return res

    def inv(self, u):
        if u == self.zero:
            raise ZeroDivisionError("Inverse of 0 in GF(9)")
        return self.pow(u, 7)

    def div(self, u, v):
        return self.mul(u, self.inv(v))


def vec_add(F, u, v):
    return tuple(F.add(a, b) for a, b in zip(u, v))


def vec_sub(F, u, v):
    return tuple(F.sub(a, b) for a, b in zip(u, v))


def vec_scale(F, s, u):
    return tuple(F.mul(s, a) for a in u)


def vec_comb(F, s, u, t, v):
    return tuple(F.add(F.mul(s, a), F.mul(t, b)) for a, b in zip(u, v))


def rref(F, rows):
    """Return (rank, rref_rows, pivot_cols)."""
    m = [list(r) for r in rows]
    nrows = len(m)
    ncols = len(m[0]) if nrows else 0
    piv_cols = []
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, nrows):
            if m[i][c] != F.zero:
                piv = i
                break
        if piv is None:
            continue
        m[r], m[piv] = m[piv], m[r]
        inv_p = F.inv(m[r][c])
        m[r] = [F.mul(x, inv_p) for x in m[r]]
        for i in range(nrows):
            if i != r and m[i][c] != F.zero:
                factor = m[i][c]
                m[i] = [F.sub(m[i][j], F.mul(factor, m[r][j])) for j in range(ncols)]
        piv_cols.append(c)
        r += 1
        if r == nrows:
            break
    return r, m, piv_cols


def rank(F, rows):
    return rref(F, rows)[0]


def det(F, mat):
    """Determinant by Gaussian elimination (independent of Leibniz rule)."""
    n = len(mat)
    m = [list(r) for r in mat]
    sign = F.one
    res = F.one
    for c in range(n):
        piv = None
        for i in range(c, n):
            if m[i][c] != F.zero:
                piv = i
                break
        if piv is None:
            return F.zero
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            sign = F.neg(sign)
        p = m[c][c]
        res = F.mul(res, p)
        inv_p = F.inv(p)
        for i in range(c + 1, n):
            if m[i][c] != F.zero:
                factor = F.mul(m[i][c], inv_p)
                for j in range(c + 1, n):
                    m[i][j] = F.sub(m[i][j], F.mul(factor, m[c][j]))
    return F.mul(sign, res)


def solve_linear(F, A, b):
    """Solve A x = b for square invertible A over F."""
    n = len(A)
    aug = [list(A[i]) + [b[i]] for i in range(n)]
    rk, r, pivs = rref(F, aug)
    assert rk == n and pivs == list(range(n)), "Matrix is singular"
    return tuple(r[i][n] for i in range(n))


def nullspace_basis(F, rows):
    """Return basis vectors of ker(M) where rows are rows of M."""
    ncols = len(rows[0])
    rk, m, pivs = rref(F, rows)
    piv_set = set(pivs)
    free_cols = [c for c in range(ncols) if c not in piv_set]
    basis = []
    for fc in free_cols:
        v = [F.zero] * ncols
        v[fc] = F.one
        for r_idx, pc in enumerate(pivs):
            v[pc] = F.neg(m[r_idx][fc])
        basis.append(tuple(v))
    return basis


def quotient_key(F, basis_rows, vec):
    """Canonical coordinate of vec in F^r / span(basis_rows) via annihilator."""
    ann = nullspace_basis(F, basis_rows)
    return tuple(
        _dot(F, a, vec) for a in ann
    )


def _dot(F, u, v):
    acc = F.zero
    for a, b in zip(u, v):
        acc = F.add(acc, F.mul(a, b))
    return acc


def curve_pt(F, t, r):
    res = [F.one]
    for _ in range(r - 1):
        res.append(F.mul(res[-1], t))
    return tuple(res)


def binom(n, k):
    if k < 0 or k > n:
        return 0
    num = den = 1
    for i in range(1, min(k, n - k) + 1):
        num *= n - i + 1
        den *= i
    return num // den


def pgl2_monomial_basis_matrix(F, d, a, b, c, dd):
    """Matrix of action (s, t) -> (a*s + b*t, c*s + dd*t) on degree-d monomials.

    Returns (d+1)x(d+1) matrix M such that M @ (s^d, s^{d-1}t, ..., t^d)^T
    = ((as+bt)^d, (as+bt)^{d-1}(cs+dt), ..., (cs+dt)^d)^T.
    """
    assert F.sub(F.mul(a, dd), F.mul(b, c)) != F.zero
    mat = []
    # Represent polynomial in t (dehomogenized s=1) as list of length d+1
    for j in range(d + 1):
        # (a + b*t)^(d-j) * (c + dd*t)^j
        poly = [F.one]
        for _ in range(d - j):
            nxt = [F.zero] * (len(poly) + 1)
            for idx, coeff in enumerate(poly):
                nxt[idx] = F.add(nxt[idx], F.mul(coeff, a))
                nxt[idx + 1] = F.add(nxt[idx + 1], F.mul(coeff, b))
            poly = nxt
        for _ in range(j):
            nxt = [F.zero] * (len(poly) + 1)
            for idx, coeff in enumerate(poly):
                nxt[idx] = F.add(nxt[idx], F.mul(coeff, c))
                nxt[idx + 1] = F.add(nxt[idx + 1], F.mul(coeff, dd))
            poly = nxt
        assert len(poly) == d + 1
        mat.append(tuple(poly))
    return mat


def mat_vec(F, M, v):
    return tuple(_dot(F, row, v) for row in M)


def iter_proj_space(F, dim):
    """Yield one nonzero representative per 1-D subspace of F^dim."""
    for first_nz in range(dim):
        for tail in product(F.elems, repeat=dim - 1 - first_nz):
            yield (F.zero,) * first_nz + (F.one,) + tail
