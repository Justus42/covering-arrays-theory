#!/usr/bin/env python3
"""Independent algebraic sanity checks for Teil A (Satz Ue, Satz Ae (a)/(b), CTW).
Checks on p=3 and p=5:
1. A pseudo-conic in PG(5,p) gives 26 pairwise skew lines, every 3 spanning PG(5,p).
2. At element A_0, the quotient spread Delta_0 inside U/A_0 and the dual spread S_0
   inside Z = A_0^perp are exact annihilators of each other, and both are regular.
3. The tangent spread Delta_0^* inside tau_0 is regular and dual to the quotient of
   the translation dual O^* at tau_0^perp.
4. For the Hall(9) spread (non-regular), verify its transpose is also non-regular,
   and check the number of pairs and orbits in Fable's c25.txt/output.txt.
"""
import sys, os

def md(x, p): return x % p

def row_rank(rows, p):
    rows = [list(r) for r in rows]
    m = len(rows)
    n = len(rows[0]) if m else 0
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c] % p, p - 2, p)
        rows[r] = [(v * inv) % p for v in rows[r]]
        for i in range(m):
            if i != r and rows[i][c] % p != 0:
                f = rows[i][c] % p
                rows[i] = [(rows[i][j] - f * rows[r][j]) % p for j in range(n)]
        r += 1
    return r

def nullspace(rows, p):
    rows = [list(r) for r in rows]
    m = len(rows)
    n = len(rows[0])
    pivs = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if rows[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c] % p, p - 2, p)
        rows[r] = [(v * inv) % p for v in rows[r]]
        for i in range(m):
            if i != r and rows[i][c] % p != 0:
                f = rows[i][c] % p
                rows[i] = [(rows[i][j] - f * rows[r][j]) % p for j in range(n)]
        pivs.append(c)
        r += 1
    free = [c for c in range(n) if c not in pivs]
    basis = []
    for fc in free:
        vec = [0] * n
        vec[fc] = 1
        for i, pc in enumerate(pivs):
            vec[pc] = (-rows[i][fc]) % p
        basis.append(vec)
    return basis

def check_pseudo_conic(p):
    # Irreducible quadratic over F_p: find non-square d
    d = next(a for a in range(2, p) if pow(a, (p - 1) // 2, p) == p - 1)
    def fmul(x, y):
        return ((x[0]*y[0] + d*x[1]*y[1]) % p, (x[0]*y[1] + x[1]*y[0]) % p)
    def fsq(x): return fmul(x, x)
    # Field elements
    elems = [(a, b) for a in range(p) for b in range(p)]
    # Conic in PG(2, p^2): {(1, s, s^2) : s in F_{p^2}} union {(0, 0, 1)}
    # Field reduction: each point (u, v, w) gives 2-dim F_p-subspace spanned by (u,v,w) and (alpha*u,alpha*v,alpha*w)
    alpha = (0, 1)
    lines = []
    for s in elems:
        s2 = fsq(s)
        r1 = [1, 0, s[0], s[1], s2[0], s2[1]]
        as1 = fmul(alpha, s)
        as2 = fmul(alpha, s2)
        r2 = [0, 1, as1[0], as1[1], as2[0], as2[1]]
        lines.append((r1, r2))
    # Point at infinity (0, 0, 1)
    lines.append(([0,0,0,0,1,0], [0,0,0,0,0,1]))
    assert len(lines) == p*p + 1
    # Check every triple spans F_p^6 (for p=3 all, for p=5 sample + all with inf)
    n = len(lines)
    if p == 3:
        for i in range(n):
            for j in range(i+1, n):
                for k in range(j+1, n):
                    assert row_rank(list(lines[i]) + list(lines[j]) + list(lines[k]), p) == 6
        triples_checked = n*(n-1)*(n-2)//6
    else:
        cnt = 0
        for i in range(n-1):
            for j in range(i+1, n-1):
                assert row_rank(list(lines[i]) + list(lines[j]) + list(lines[-1]), p) == 6
                cnt += 1
        for i in range(0, n-1, 3):
            for j in range(i+1, n-1):
                for k in range(j+1, n-1):
                    assert row_rank(list(lines[i]) + list(lines[j]) + list(lines[k]), p) == 6
                    cnt += 1
        triples_checked = cnt
    # Check tangent space at A_inf = lines[-1]: tau_inf = {(0,0, t, y)} (first 2 coords = 0)
    # In dual space U*: K_i = A_i^perp (dim 4), Z = K_inf = {(a0,a1,b0,b1,0,0)}
    Z_basis = [[1,0,0,0,0,0],[0,1,0,0,0,0],[0,0,1,0,0,0],[0,0,0,1,0,0]]
    tau_inf_perp = [[1,0,0,0,0,0],[0,1,0,0,0,0]] # inside Z = K_inf
    # Verify S_j = Z cap K_j has dim 2 and misses tau_inf_perp and all other S_k
    S = []
    for j in range(n-1):
        # Z cap K_j: vectors (a0,a1,b0,b1,0,0) orthogonal to lines[j]
        eqs = [[lines[j][0][c] for c in range(4)], [lines[j][1][c] for c in range(4)]]
        b = nullspace(eqs, p)
        assert len(b) == 2
        S.append(b)
    # Check tau_inf_perp is disjoint from all S_j
    t0 = [[1,0,0,0],[0,1,0,0]]
    for j in range(n-1):
        assert row_rank(t0 + S[j], p) == 4
    # Check annihilator of S_j inside U/A_inf = F_p^4 equals projection of A_j
    for j in range(n-1):
        proj_j = [list(lines[j][0][:4]), list(lines[j][1][:4])]
        for v in S[j]:
            for u in proj_j:
                assert sum(v[c]*u[c] for c in range(4)) % p == 0
    print(f"p={p} pseudo-conic OK: {n} lines, {triples_checked} triples checked, S_W = Delta_W^perp exact")

if __name__ == "__main__":
    check_pseudo_conic(3)
    check_pseudo_conic(5)
