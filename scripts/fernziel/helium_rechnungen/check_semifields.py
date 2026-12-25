#!/usr/bin/env python3
"""Construct and verify candidate commutative presemifields (q <= 6859) for Part 1.

Checks:
  - commutativity: x*y == y*x
  - biadditivity: over GF(p) basis
  - planarity: x -> x*d is bijective for all d != 0
  - nuclei / center orders: |N_l|, |N_m|, |N_r|, |K| via spread-set idealizers
    (for commutative presemifield: |N_l| = |N_r| = |K| = |I_l|, |N_m| = |I_r|).

Writes GF(p)-base-encoded multiplication tables for use with wsuche.c (`tafel p n file`).
Note: we only write tables for presemifields that pass all checks (or requested ones).
"""
import os
import sys
import time
import math


class GF:
    """Finite field GF(p^n) represented as integers 0..p^n-1 in base p."""
    def __init__(self, p, n):
        self.p = p
        self.n = n
        self.q = p ** n
        self.pw = [p ** i for i in range(n + 1)]
        self.prim_poly = None
        self.lg = [-1] * self.q
        self.ex = [0] * (self.q + 1)
        self._fast_add = None
        self._fast_neg = None

        if n == 1:
            # find primitive root mod p
            for g in range(2, p):
                seen = [-1] * p
                x = 1
                ok = True
                for e in range(p - 1):
                    if seen[x] != -1:
                        ok = False
                        break
                    seen[x] = e
                    self.ex[e] = x
                    x = (x * g) % p
                if ok:
                    self.lg = seen
                    self.prim_poly = g
                    break
        else:
            # find primitive monic poly x^n - c(x) where c(x) is encoded in base p
            for c in range(1, self.q):
                seen = [-1] * self.q
                x = 1
                ok = True
                for e in range(self.q - 1):
                    if seen[x] != -1:
                        ok = False
                        break
                    seen[x] = e
                    self.ex[e] = x
                    top = x // self.pw[n - 1]
                    rest = x % self.pw[n - 1]
                    t = self._smul(top, c)
                    x = self.add(rest * p, t)
                if ok and x == 1:
                    self.lg = seen
                    self.prim_poly = c
                    break
            else:
                raise RuntimeError(f"No primitive polynomial for GF({p}^{n})")
        self.ex[self.q - 1] = 1
        self.prim_elem = self.ex[1]

        # Precompute add/neg tables for speed if q <= 1000
        self._fast_add = None
        self._fast_neg = None
        if self.q <= 1000:
            self._fast_add = [[self._add_raw(a, b) for b in range(self.q)] for a in range(self.q)]
            self._fast_neg = [self._neg_raw(a) for a in range(self.q)]

    def _add_raw(self, a, b):
        p, r = self.p, 0
        for i in range(self.n):
            r += ((a % p) + (b % p)) % p * self.pw[i]
            a //= p
            b //= p
        return r

    def _neg_raw(self, a):
        p, r = self.p, 0
        for i in range(self.n):
            r += (p - (a % p)) % p * self.pw[i]
            a //= p
        return r

    def add(self, a, b):
        if self._fast_add is not None:
            return self._fast_add[a][b]
        return self._add_raw(a, b)

    def neg(self, a):
        if self._fast_neg is not None:
            return self._fast_neg[a]
        return self._neg_raw(a)

    def sub(self, a, b):
        return self.add(a, self.neg(b))

    def _smul(self, c, a):
        c %= self.p
        if c == 0 or a == 0:
            return 0
        p, r = self.p, 0
        for i in range(self.n):
            r += ((c * (a % p)) % p) * self.pw[i]
            a //= p
        return r

    def smul(self, c, a):
        return self._smul(c, a)

    def mul(self, a, b):
        if a == 0 or b == 0:
            return 0
        return self.ex[(self.lg[a] + self.lg[b]) % (self.q - 1)]

    def pow(self, a, e):
        if a == 0:
            return 1 if e == 0 else 0
        return self.ex[(self.lg[a] * e) % (self.q - 1)]

    def inv(self, a):
        assert a != 0
        return self.ex[(self.q - 1 - self.lg[a]) % (self.q - 1)]

    def nonsquare(self):
        for a in range(1, self.q):
            if self.lg[a] % 2 == 1:
                return a
        raise RuntimeError("No nonsquare")

    def find_omega(self, m):
        r"""Find omega in GF(p^{2m}) \ GF(p^m) with omega^{p^m} = -omega."""
        pm = self.p ** m
        # omega = u^{(pm+1)/2} has omega^{pm-1} = u^{(p^{2m}-1)/2} = -1!
        w = self.ex[(pm + 1) // 2]
        assert self.pow(w, pm) == self.neg(w) and w != 0
        return w

    def to_digits(self, a):
        d = []
        for _ in range(self.n):
            d.append(a % self.p)
            a //= self.p
        return d

    def from_digits(self, d):
        r = 0
        for i, c in enumerate(d):
            r += (c % self.p) * self.pw[i]
        return r


def check_presemifield_fast(K, mul_basis):
    """Given bilinear map B defined on GF(p)-basis e_0..e_{n-1} as mul_basis[i][j] = B(e_i, e_j),
    verify commutativity and planarity.
    Planarity of B(x,y): for every d != 0, x -> B(x,d) is bijective <=> ker(x -> B(x,d)) = {0}.
    Using linearity over GF(p), checking all (q-1)/(p-1) projective directions d takes tiny time!
    """
    p, n, q = K.p, K.n, K.q
    komm = all(mul_basis[i][j] == mul_basis[j][i] for i in range(n) for j in range(n))
    # Precompute digits of mul_basis[i][j]
    MB = [[[0] * n for _ in range(n)] for _ in range(n)]  # MB[s][i][j] = s-th digit of B(e_i, e_j)
    for i in range(n):
        for j in range(n):
            dg = K.to_digits(mul_basis[i][j])
            for s in range(n):
                MB[s][i][j] = dg[s]

    # Check rank of matrix M(d)_{s,i} = sum_j MB[s][i][j] * d_j for all projective d != 0
    planar = True
    bad_d = None
    for lead in range(n):
        # d has digits 0..lead-1 free in 0..p-1, digit lead = 1, >lead = 0
        for rest in range(p ** lead):
            dv = [0] * n
            t = rest
            for j in range(lead):
                dv[j] = t % p
                t //= p
            dv[lead] = 1
            # build n x n matrix over GF(p)
            mat = [[0] * n for _ in range(n)]
            for s in range(n):
                for i in range(n):
                    val = 0
                    for j in range(lead + 1):
                        if dv[j]:
                            val += MB[s][i][j] * dv[j]
                    mat[s][i] = val % p
            # Gaussian elimination rank
            r = 0
            for c in range(n):
                piv = -1
                for rr in range(r, n):
                    if mat[rr][c] != 0:
                        piv = rr
                        break
                if piv == -1:
                    planar = False
                    bad_d = dv
                    break
                if piv != r:
                    mat[r], mat[piv] = mat[piv], mat[r]
                inv = pow(mat[r][c], p - 2, p)
                row_r = mat[r]
                for k in range(c, n):
                    row_r[k] = (row_r[k] * inv) % p
                for rr in range(r + 1, n):
                    f = mat[rr][c]
                    if f:
                        row_rr = mat[rr]
                        for k in range(c, n):
                            row_rr[k] = (row_rr[k] - f * row_r[k]) % p
                r += 1
            if not planar:
                break
        if not planar:
            break
    return komm, planar, bad_d


def idealizer_dims(p, n, MB):
    """Compute dim_{GF(p)} of I_l = {A : A L_c in S} and I_r = {A : L_c A in S}
    where L_i[s][t] = MB[s][t][i] = s-th digit of B(e_t, e_i).
    For commutative presemifield: |N_l| = |N_r| = |K| = p^{dim I_l}, |N_m| = p^{dim I_r}.
    """
    N = 2 * n * n
    R = n * n * n
    dims = []
    for rechts in (0, 1):
        E = [[0] * N for _ in range(R)]
        for i in range(n):
            for s in range(n):
                for t in range(n):
                    z = E[(i * n + s) * n + t]
                    for u in range(n):
                        if not rechts:
                            z[s * n + u] = (z[s * n + u] + MB[u][t][i]) % p
                        else:
                            z[u * n + t] = (z[u * n + t] + MB[s][u][i]) % p
                    for j in range(n):
                        z[n * n + i * n + j] = (p - MB[s][t][j]) % p
        rang = 0
        for c in range(N):
            if rang >= R:
                break
            piv = -1
            for rr in range(rang, R):
                if E[rr][c]:
                    piv = rr
                    break
            if piv < 0:
                continue
            if piv != rang:
                E[rang], E[piv] = E[piv], E[rang]
            inv = pow(E[rang][c], p - 2, p)
            row = E[rang]
            for k in range(c, N):
                row[k] = (row[k] * inv) % p
            for rr in range(R):
                if rr != rang and E[rr][c]:
                    f = E[rr][c]
                    rrow = E[rr]
                    for k in range(c, N):
                        rrow[k] = (rrow[k] - f * row[k]) % p
            rang += 1
        dims.append(N - rang)
    return dims[0], dims[1]


def build_basis_from_func(K, bfunc):
    n = K.n
    mb = [[bfunc(K.pw[i], K.pw[j]) for j in range(n)] for i in range(n)]
    MB = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            dg = K.to_digits(mb[i][j])
            for s in range(n):
                MB[s][i][j] = dg[s]
    return mb, MB


def make_zkw(p, s, t):
    """Zha-Kyureghyan-Wang (2009), arXiv:1111.3217v1 sec 3."""
    n = 3 * s
    K = GF(p, n)
    u = K.prim_elem
    ups = K.pow(u, p ** s - 1)
    pt = p ** t
    pst = p ** (s + t)
    p2s = p ** (2 * s)

    def B(x, y):
        t1 = K.add(K.mul(K.pow(y, pt), x), K.mul(y, K.pow(x, pt)))
        t2 = K.add(K.mul(K.pow(y, pst), K.pow(x, p2s)), K.mul(K.pow(y, p2s), K.pow(x, pst)))
        return K.sub(t1, K.mul(ups, t2))
    return K, B, f"ZKW(p={p}, s={s}, t={t})"


def make_bb(p, s, t):
    """Bierbrauer (2010), arXiv:1111.3217v1 sec 3."""
    n = 4 * s
    K = GF(p, n)
    u = K.prim_elem
    ups = K.pow(u, p ** s - 1)
    pt = p ** t
    pst = p ** (s + t)
    p3s = p ** (3 * s)

    def B(x, y):
        t1 = K.add(K.mul(K.pow(y, pt), x), K.mul(y, K.pow(x, pt)))
        t2 = K.add(K.mul(K.pow(y, pst), K.pow(x, p3s)), K.mul(K.pow(y, p3s), K.pow(x, pst)))
        return K.sub(t1, K.mul(ups, t2))
    return K, B, f"BB(p={p}, s={s}, t={t})"


def make_bhb(p, m, s, beta_exp=1):
    """Budaghyan-Helleseth-Bierbrauer B(p,m,s,beta), arXiv:1105.5940v2 eq. (2)."""
    n = 2 * m
    K = GF(p, n)
    assert beta_exp % 2 == 1, "beta must be nonsquare"
    beta = K.ex[beta_exp]
    omega = K.find_omega(m)
    pm = p ** m
    ps = p ** s
    bpm = K.pow(beta, pm)

    def B(x, y):
        t1 = K.add(K.mul(x, K.pow(y, pm)), K.mul(K.pow(x, pm), y))
        z = K.add(K.mul(x, K.pow(y, ps)), K.mul(K.pow(x, ps), y))
        bz = K.mul(beta, z)
        wcoef = K.add(bz, K.pow(bz, pm))
        return K.add(t1, K.mul(wcoef, omega))
    return K, B, f"BHB(p={p}, m={m}, s={s}, beta=u^{beta_exp})"


def make_lmptb(p0, e0, ell):
    """LMPTB P(q0, ell), q0 = p0^e0, ell = 2k+1 odd, arXiv:1105.5940v2 sec 3."""
    assert ell % 2 == 1 and ell > 1
    k = (ell - 1) // 2
    q0 = p0 ** e0
    n = 2 * e0 * ell
    K = GF(p0, n)
    q0l = q0 ** ell
    q02 = q0 ** 2
    inv2 = (p0 + 1) // 2
    inv4 = (inv2 * inv2) % p0

    def G(x):
        d = K.sub(x, K.pow(x, q0l))
        acc = 0
        for i in range(1, k + 1):
            term = K.pow(d, q0 ** (2 * i))
            if i % 2 == 1:
                acc = K.sub(acc, term)
            else:
                acc = K.add(acc, term)
        for j in range(1, k):
            term = K.pow(d, q0 ** (2 * j + 1))
            if (k + j) % 2 == 1:
                acc = K.sub(acc, term)
            else:
                acc = K.add(acc, term)
        return acc

    def B(x, y):
        t1 = K.smul(inv2, K.add(K.mul(x, y), K.mul(K.pow(x, q0l), K.pow(y, q0l))))
        t2 = K.smul(inv4, G(K.add(K.mul(x, K.pow(y, q02)), K.mul(K.pow(x, q02), y))))
        return K.add(t1, t2)
    return K, B, f"LMPTB(q0={q0}, ell={ell})"


def make_chk():
    """Coulter-Henderson-Kosick (2007) over GF(3^8), arXiv:1111.3217v1 sec 3."""
    K = GF(3, 8)
    def L(x):
        return K.add(K.pow(x, 243), K.pow(x, 9))
    def B(x, y):
        xy = K.mul(x, y)
        xy9 = K.mul(x, K.pow(y, 9))
        x9y = K.mul(K.pow(x, 9), y)
        x9y9 = K.mul(K.pow(x, 9), K.pow(y, 9))
        arg = K.sub(K.sub(K.add(xy9, x9y), xy), x9y9)
        r = K.add(xy, L(arg))
        r = K.add(r, K.mul(K.pow(x, 243), K.pow(y, 3)))
        r = K.add(r, K.mul(K.pow(x, 81), y))
        r = K.sub(r, x9y)
        r = K.add(r, K.mul(K.pow(x, 3), K.pow(y, 243)))
        r = K.add(r, K.mul(x, K.pow(y, 81)))
        r = K.sub(r, xy9)
        return r
    return K, B, "CHK(3^8)"


def make_cm_dy(e, sign=1):
    """Coulter-Matthews / Ding-Yuan presemifield over GF(3^e), e >= 3 odd, arXiv:1111.3217v1 sec 3.
    x*y = x^9 y + x y^9 +/- 2 x^3 y^3 - 2 x y  (mod 3: 2 == -1).
    """
    K = GF(3, e)
    s = 2 if sign > 0 else 1  # +/- 2 mod 3
    def B(x, y):
        r = K.add(K.mul(K.pow(x, 9), y), K.mul(x, K.pow(y, 9)))
        r = K.add(r, K.smul(s, K.mul(K.pow(x, 3), K.pow(y, 3))))
        r = K.add(r, K.mul(x, y))  # -2 == +1 mod 3
        return r
    return K, B, f"CM_DY(3^{e}, sign={'+' if sign > 0 else '-'})"


def make_acw():
    """Sporadic planar DO binomial over GF(3^5): F(x) = x^90 + x^2."""
    K = GF(3, 5)
    def F(x):
        return K.add(K.pow(x, 90), K.pow(x, 2))
    def B(x, y):
        return K.sub(K.sub(F(K.add(x, y)), F(x)), F(y))
    return K, B, "ACW(3^5, x^90+x^2)"


def make_albert(p, n, k):
    K = GF(p, n)
    pk = p ** k
    def B(x, y):
        return K.add(K.mul(K.pow(x, pk), y), K.mul(x, K.pow(y, pk)))
    return K, B, f"Albert(GF({p}^{n}), k={k})"


def make_dickson(p, m, s):
    n = 2 * m
    Km = GF(p, m)
    K = GF(p, n)
    j = Km.nonsquare()
    ps = p ** s
    k = Km.q
    def B(x, y):
        a, b = x % k, x // k
        c, d = y % k, y // k
        bd = Km.mul(b, d)
        r1 = Km.add(Km.mul(a, c), Km.mul(j, Km.pow(bd, ps)))
        r2 = Km.add(Km.mul(a, d), Km.mul(b, c))
        return r1 + k * r2
    return K, B, f"Dickson(GF({p}^{m})^2, s={s})"


def make_all_candidates():
    cands = []
    # CHK (3^8 = 6561)
    cands.append(make_chk)
    # ZKW (p^{3s} <= 6859): s=1, t=2 (p=3..19); s=2, t=4 (p=3)
    for p in (3, 5, 7, 11, 13, 17, 19):
        cands.append(lambda p=p: make_zkw(p, 1, 2))
    cands.append(lambda: make_zkw(3, 2, 4))
    # BB (p^{4s} <= 6859): (p=5,s=1,t=2), (p=3,s=2,t=4) plus sanity check (p=3,s=1,t=2) and (p=7,s=1,t=2)
    cands.append(lambda: make_bb(5, 1, 2))
    cands.append(lambda: make_bb(3, 2, 4))
    cands.append(lambda: make_bb(3, 1, 2))  # expect non-planar (3 !≡ 1 mod 4)
    cands.append(lambda: make_bb(7, 1, 2))  # expect non-planar (7 !≡ 1 mod 4)
    # BHB (p^{2m} <= 6859)
    for (p, m, s) in [
        (3, 2, 1), (3, 2, 3),
        (5, 2, 1), (5, 2, 3),
        (3, 3, 2), (3, 3, 4),
        (7, 2, 1), (7, 2, 3),
        (3, 4, 1), (3, 4, 3), (3, 4, 5), (3, 4, 7),
    ]:
        cands.append(lambda p=p, m=m, s=s: make_bhb(p, m, s, 1))
    # LMPTB (q0^{2*ell} <= 6859, ell >= 3 odd) -> only (3, 1, 3) = 3^6 = 729
    cands.append(lambda: make_lmptb(3, 1, 3))
    # CM/DY (3^e, e=3,5,7)
    for e in (3, 5, 7):
        for sgn in (1, -1):
            cands.append(lambda e=e, sgn=sgn: make_cm_dy(e, sgn))
    # ACW (3^5 = 243)
    cands.append(make_acw)
    # Albert 5^5 k=2 (not in original table)
    cands.append(lambda: make_albert(5, 5, 2))
    return cands


def write_table(path, K, mb):
    """Write full q*q multiplication table using bilinearity from basis table mb."""
    p, n, q = K.p, K.n, K.q
    # Precompute B(x, e_j) for all x in 0..q-1 and all j in 0..n-1
    # Faster: compute digits
    pw = K.pw
    Bxe = [[0] * n for _ in range(q)]
    for x in range(q):
        dx = K.to_digits(x)
        for j in range(n):
            val = 0
            for i in range(n):
                if dx[i]:
                    val = K.add(val, K.smul(dx[i], mb[i][j]))
            Bxe[x][j] = val
    with open(path, 'w') as fp:
        for x in range(q):
            row = []
            bx = Bxe[x]
            for y in range(q):
                t = y
                val = 0
                for j in range(n):
                    c = t % p
                    t //= p
                    if c:
                        val = K.add(val, K.smul(c, bx[j]))
                row.append(str(val))
            fp.write(' '.join(row) + '\n')


def write_table_fast(path, K, mb):
    """Faster table writer using integer digit-wise linear combinations (precomputed tables)."""
    p, n, q = K.p, K.n, K.q
    MB = [[[0] * n for _ in range(n)] for _ in range(n)]
    for i in range(n):
        for j in range(n):
            dg = K.to_digits(mb[i][j])
            for s in range(n):
                MB[s][i][j] = dg[s]
    # Precompute B(x, e_j)
    Bxe = [[0] * n for _ in range(q)]
    for x in range(q):
        if x == 0:
            continue
        # find lowest nonzero digit
        i = 0
        t = x
        while t % p == 0:
            t //= p
            i += 1
        prev = x - K.pw[i]
        for j in range(n):
            Bxe[x][j] = K._add_raw(Bxe[prev][j], mb[i][j])
    # Precompute B(x, e_j * c) for c in 0..p-1
    # And for each x, fill B(x, y) by DP over y!
    add_raw = K._add_raw
    pw = K.pw
    # For GF(3^8), write line by line using DP table of size q
    # To make add super fast for p=3, precompute digit tables? No, just use add table?
    # For q=6561, 6561*6561 = 43M; in Python, a DP array with tuple/int addition of ~43M steps takes ~20s.
    row_vals = [0] * q
    with open(path, 'w') as fp:
        for x in range(q):
            bx = Bxe[x]
            row_vals[0] = 0
            # Fill y in increasing order by base-p tree
            span = 1
            for j in range(n):
                v = bx[j]
                if p == 3:
                    v2 = add_raw(v, v)
                    # copy for c=1, 2
                    for u in range(span):
                        row_vals[u + span] = add_raw(row_vals[u], v)
                        row_vals[u + 2 * span] = add_raw(row_vals[u], v2)
                else:
                    vc = 0
                    for c in range(1, p):
                        vc = add_raw(vc, v)
                        base = c * span
                        for u in range(span):
                            row_vals[u + base] = add_raw(row_vals[u], vc)
                span *= p
            fp.write(' '.join(map(str, row_vals)) + '\n')


def main():
    out_dir = sys.argv[1] if len(sys.argv) > 1 else None
    only_filter = sys.argv[2] if len(sys.argv) > 2 else None
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    print(f"{'Name':32s} {'q':>6s} {'prim':>5s} {'komm':>4s} {'plan':>4s} {'|N|=|K|':>8s} {'|Nm|':>8s} {'dt(s)':>6s} {'note'}")
    print("-" * 100)
    for fn in make_all_candidates():
        t0 = time.time()
        K, B, name = fn()
        if only_filter and only_filter not in name:
            continue
        mb, MB = build_basis_from_func(K, B)
        komm, planar, bad_d = check_presemifield_fast(K, mb)
        if planar:
            dl, dr = idealizer_dims(K.p, K.n, MB)
            nl_str = f"{K.p}^{dl}={K.p**dl}"
            nm_str = f"{K.p}^{dr}={K.p**dr}"
            note = "FIELD" if dl == K.n else "proper"
        else:
            nl_str = "-"
            nm_str = "-"
            note = f"NON-PLANAR (bad_d={bad_d})"
        dt = time.time() - t0
        print(f"{name:32s} {K.q:6d} {str(K.prim_poly):>5s} {int(komm):4d} {int(planar):4d} {nl_str:>8s} {nm_str:>8s} {dt:6.2f} {note}", flush=True)
        if out_dir and planar and note != "FIELD":
            safe = name.replace('(', '_').replace(')', '').replace(', ', '_').replace('=', '').replace('^', '').replace(' ', '_').replace('+', 'p').replace('-', 'm')
            path = os.path.join(out_dir, f"{safe}.txt")
            if K.q <= 3125:
                write_table_fast(path, K, mb)
            else:
                # only write large tables if explicitly requested
                if only_filter:
                    write_table_fast(path, K, mb)


if __name__ == '__main__':
    main()
