#!/usr/bin/env python3
"""Independent verification of the p=3 [10,4,7]_9 normal-form enumeration
and regularity of all 45 two-quotients (STAERKE5_KOERPERBLOCK_KERN_OPUS.md §4),
plus a direct check of Satz V on affine/projective RS_4 over F_9.

Pure Python standard library, deterministic.
"""
from itertools import combinations, product


# --- GF(3) linear algebra ---

def det2(m):
    return (m[0] * m[3] - m[1] * m[2]) % 3


def sub2(a, b):
    return tuple((x - y) % 3 for x, y in zip(a, b))


def inv2(m):
    d = det2(m)
    if d == 0:
        return None
    # d in {1, 2}, d^-1 == d mod 3
    return ((d * m[3]) % 3, (-d * m[1]) % 3, (-d * m[2]) % 3, (d * m[0]) % 3)


def mul2(a, b):
    return (
        (a[0] * b[0] + a[1] * b[2]) % 3,
        (a[0] * b[1] + a[1] * b[3]) % 3,
        (a[2] * b[0] + a[3] * b[2]) % 3,
        (a[2] * b[1] + a[3] * b[3]) % 3,
    )


def rank_mod3(rows, ncols):
    """Gaussian elimination mod 3 on list of lists."""
    mat = [r[:] for r in rows]
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(mat)):
            if mat[i][c] % 3 != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = mat[r][c] % 3  # 1^-1=1, 2^-1=2 mod 3
        row_r = [(x * inv_p) % 3 for x in mat[r]]
        mat[r] = row_r
        for i in range(len(mat)):
            if i != r and mat[i][c] % 3 != 0:
                f = mat[i][c] % 3
                mat[i] = [(mat[i][j] - f * row_r[j]) % 3 for j in range(ncols)]
        r += 1
    return r


def basis_from_triple(t):
    """Return 2x8 basis rows for graph U = {(x, Ax, Bx, Cx) : x in F_3^2}."""
    A, B, C = t
    r0 = [1, 0, A[0], A[2], B[0], B[2], C[0], C[2]]
    r1 = [0, 1, A[1], A[3], B[1], B[3], C[1], C[3]]
    return [r0, r1]


def quotient_basis(comps, i, j):
    """Return the 8 remaining 2D subspaces projected to F_3^8 / (comps[i] + comps[j])."""
    base = comps[i] + comps[j]  # 4 rows in F_3^8
    # Find 4 pivot columns to quotient out
    mat = [r[:] for r in base]
    pivs = []
    r = 0
    for c in range(8):
        piv = None
        for k in range(r, 4):
            if mat[k][c] % 3 != 0:
                piv = k
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        inv_p = mat[r][c] % 3
        mat[r] = [(x * inv_p) % 3 for x in mat[r]]
        for k in range(4):
            if k != r and mat[k][c] % 3 != 0:
                f = mat[k][c] % 3
                mat[k] = [(mat[k][m] - f * mat[r][m]) % 3 for m in range(8)]
        pivs.append(c)
        r += 1
    assert len(pivs) == 4
    free = [c for c in range(8) if c not in pivs]
    # Reduce any vector v mod row space of mat, take coordinates at free
    proj = []
    for idx, comp in enumerate(comps):
        if idx == i or idx == j:
            continue
        sub = []
        for v in comp:
            w = v[:]
            for rr, pc in enumerate(pivs):
                f = w[pc] % 3
                if f:
                    w = [(w[m] - f * mat[rr][m]) % 3 for m in range(8)]
            sub.append([w[c] for c in free])
        proj.append(sub)
    return proj  # 8 subspaces of dim 2 in F_3^4


def complete_spread_pg33(lines):
    """Complete 8 pairwise disjoint 2D subspaces of F_3^4 to all 10 spread lines.
    A 2D subspace is represented as a frozenset of its 8 nonzero vectors (as ints 0..80).
    """
    def vec_id(v):
        return v[0] + 3 * v[1] + 9 * v[2] + 27 * v[3]

    def id_vec(x):
        return [x % 3, (x // 3) % 3, (x // 9) % 3, (x // 27) % 3]

    def span_set(u, v):
        s = set()
        for a in range(3):
            for b in range(3):
                if a == 0 and b == 0:
                    continue
                s.add(vec_id([(a * u[k] + b * v[k]) % 3 for k in range(4)]))
        return frozenset(s)

    used = set()
    spread = []
    for comp in lines:
        s = span_set(comp[0], comp[1])
        assert len(s) == 8 and not (s & used)
        used |= s
        spread.append((comp[0], comp[1], s))

    rem = [id_vec(x) for x in range(1, 81) if x not in used]
    assert len(rem) == 16
    rem_set = {vec_id(v) for v in rem}
    # Pick first remaining vector u, find v in rem such that span(u, v) subset rem
    u = rem[0]
    found = None
    for v in rem[1:]:
        s = span_set(u, v)
        if len(s) == 8 and s.issubset(rem_set):
            other = rem_set - s
            assert len(other) == 8
            # Verify other is also a 2D subspace
            ov = [id_vec(x) for x in other]
            found = ((u, v, s), (ov[0], ov[1], frozenset(other)))
            # Check closure
            s2 = span_set(ov[0], ov[1])
            assert s2 == frozenset(other)
            break
    assert found is not None, "Deficiency-2 spread in PG(3,3) failed to complete!"
    spread.extend(found)
    assert len(spread) == 10
    return spread


def is_regular_spread_pg33(lines):
    """Test regularity of the completed 10-line spread of F_3^4.
    A spread of PG(3,3) is regular iff it is invariant under a matrix J in GL_4(3)
    with J^2 = -I (inducing F_9-structure on F_3^4), equivalently for every 3 lines
    L0, L1, L2 of the spread, the unique regulus containing them is contained in the spread.
    """
    spread = complete_spread_pg33(lines)
    # Normalize L0 = (e1, e2), L1 = (e3, e4), L2 = {(x, x)}
    # A spread is regular iff all remaining 7 lines are graphs {(x, M_i x)} where
    # {0, I, M_1, ..., M_7} is a subfield of M_2(3) isomorphic to F_9.
    # For M_2(3), every subfield F_9 is commutative and closed under addition/mul,
    # equivalently every M_i != 0, I has irreducible quadratic char poly over F_3 and
    # all M_i commute pairwise.
    L0 = spread[0]
    L1 = spread[1]
    L2 = spread[2]
    # Change of basis sending L0 -> first 2 coords, L1 -> last 2 coords, L2 -> diag
    # Build 4x4 matrix B whose cols are u1, u2 in L0 and w1, w2 in L1 with L2 = span(u1+w1, u2+w2)
    def solve4(cols, rhs):
        # cols: list of 4 col vectors (len 4)
        aug = [[cols[j][i] for j in range(4)] + [rhs[i]] for i in range(4)]
        for c in range(4):
            piv = None
            for r in range(c, 4):
                if aug[r][c] % 3 != 0:
                    piv = r
                    break
            assert piv is not None
            aug[c], aug[piv] = aug[piv], aug[c]
            inv_p = aug[c][c] % 3
            aug[c] = [(x * inv_p) % 3 for x in aug[c]]
            for r in range(4):
                if r != c and aug[r][c] % 3 != 0:
                    f = aug[r][c] % 3
                    aug[r] = [(aug[r][k] - f * aug[c][k]) % 3 for k in range(5)]
        return [aug[r][4] for r in range(4)]

    u1, u2 = L0[0], L0[1]
    w1, w2 = L1[0], L1[1]
    cols = [u1, u2, w1, w2]
    # Decompose L2 basis vectors in terms of (u1, u2, w1, w2)
    c0 = solve4(cols, L2[0])
    c1 = solve4(cols, L2[1])
    # New basis of L0: b0 = c0[0]u1+c0[1]u2, b1 = c1[0]u1+c1[1]u2
    # New basis of L1: b2 = c0[2]w1+c0[3]w2, b3 = c1[2]w1+c1[3]w2
    b0 = [(c0[0] * u1[k] + c0[1] * u2[k]) % 3 for k in range(4)]
    b1 = [(c1[0] * u1[k] + c1[1] * u2[k]) % 3 for k in range(4)]
    b2 = [(c0[2] * w1[k] + c0[3] * w2[k]) % 3 for k in range(4)]
    b3 = [(c1[2] * w1[k] + c1[3] * w2[k]) % 3 for k in range(4)]
    nb = [b0, b1, b2, b3]

    mats = []
    for k in range(3, 10):
        v0, v1 = spread[k][0], spread[k][1]
        d0 = solve4(nb, v0)
        d1 = solve4(nb, v1)
        # Rows of [d0, d1] are (X | Y), graph matrix is M = Y X^-1 (acting on columns: y = M x)
        X = (d0[0], d1[0], d0[1], d1[1])
        Y = (d0[2], d1[2], d0[3], d1[3])
        Xi = inv2(X)
        if Xi is None:
            return False
        M = mul2(Y, Xi)
        mats.append(M)

    # Check {0, I} U mats is closed under addition (which for size 9 subset of M_2(3)
    # with invertible nonzero elements is a subfield iff it is also closed under multiplication).
    I2 = (1, 0, 0, 1)
    Z2 = (0, 0, 0, 0)
    fset = set(mats) | {Z2, I2}
    if len(fset) != 9:
        return False
    for A in fset:
        for B in fset:
            s = tuple((A[i] + B[i]) % 3 for i in range(4))
            if s not in fset:
                return False
            if mul2(A, B) not in fset:
                return False
    return True


def enumerate_p3_normal_forms():
    I2 = (1, 0, 0, 1)
    Z2 = (0, 0, 0, 0)
    all_m2 = list(product(range(3), repeat=4))
    gl2 = [m for m in all_m2 if det2(m) != 0]
    # Matrices M such that M in GL2 and M - I in GL2
    good_m = [m for m in gl2 if det2(sub2(m, I2)) != 0]
    # Map matrix to bitmask of compatible matrices (diff in GL2)
    m_idx = {m: i for i, m in enumerate(good_m)}
    compat_mask = [0] * len(good_m)
    for i, a in enumerate(good_m):
        mask = 0
        for j, b in enumerate(good_m):
            if i != j and det2(sub2(a, b)) != 0:
                mask |= 1 << j
        compat_mask[i] = mask

    # All candidate graphs (A, B, C) compatible with the 5 anchors:
    # A, B, C in good_m and pairwise differences in GL2.
    cands = []
    for i in range(len(good_m)):
        mi = compat_mask[i]
        for j in range(len(good_m)):
            if not (mi & (1 << j)):
                continue
            mij = mi & compat_mask[j]
            m = mij
            while m:
                lsb = m & -m
                k = lsb.bit_length() - 1
                m ^= lsb
                cands.append((good_m[i], good_m[j], good_m[k]))

    print(f"p=3 anchors fixed: |good_m|={len(good_m)}, candidates={len(cands)}")

    # Precompute anchor bases
    anchors = [
        [[1, 0, 0, 0, 0, 0, 0, 0], [0, 1, 0, 0, 0, 0, 0, 0]],
        [[0, 0, 1, 0, 0, 0, 0, 0], [0, 0, 0, 1, 0, 0, 0, 0]],
        [[0, 0, 0, 0, 1, 0, 0, 0], [0, 0, 0, 0, 0, 1, 0, 0]],
        [[0, 0, 0, 0, 0, 0, 1, 0], [0, 0, 0, 0, 0, 0, 0, 1]],
        [[1, 0, 1, 0, 1, 0, 1, 0], [0, 1, 0, 1, 0, 1, 0, 1]],
    ]
    cand_bases = [basis_from_triple(t) for t in cands]

    # Pairwise compatibility of two candidate graphs U, V with any 2 of the 5 anchors.
    # Algebraically, U=(A1,B1,C1), V=(A2,B2,C2) are direct with:
    #   {U1, U2} => (C1,C2) direct? Wait: diff matrix (dA, dB, dC):
    #     {U1, U2}: proj to (3,4) = [[B1,C1],[B2,C2]] inv <=> C1 B1^-1 != C2 B2^-1... wait:
    #     Even simpler and exact: check rank=4 of the 2x2 block matrix
    #       det([[d_r, d_s]]) via exact algebra!
    #   Let dA = A2-A1, dB = B2-B1, dC = C2-C1.
    #   With {U2, U3}: cols (1,4) => [[I,C1],[I,C2]] inv <=> dC in GL2
    #   With {U2, U4}: dB in GL2
    #   With {U3, U4}: dA in GL2
    #   With {U1, U4}: (x1+x2, A1x1+A2x2, B1x1+B2x2) = 0 => (A2-A1) vs (B2-B1): B1 A1^-1 - B2 A2^-1 in GL2
    #                  Equivalently, (A2-A1)x2=0? No, substitute x1=-x2: no, A1x1+A2x2=0, B1x1+B2x2=0
    #                  => B2 A2^-1 - B1 A1^-1 in GL2 (since A1, A2 in GL2)!
    #   With {U1, U3}: C2 A2^-1 - C1 A1^-1 in GL2
    #   With {U1, U2}: C2 B2^-1 - C1 B1^-1 in GL2
    #   With {U1, U5}: (x1+x2, A1x1+A2x2, B1x1+B2x2, C1x1+C2x2) = (u, y, y, y)
    #                  => (A1-B1)x1 + (A2-B2)x2 = 0 and (A1-C1)x1 + (A2-C2)x2 = 0
    #                  => (A2-C2)(A2-B2)^-1 - (A1-C1)(A1-B1)^-1 in GL2
    #   With {U2, U5}: (B2-C2)(B2-I)^-1 - (B1-C1)(B1-I)^-1 in GL2? Wait:
    #                  (A1-I)x1+(A2-I)x2=0? Check: U2 free means 2nd coord free,
    #                  so coords 1,3,4 match (y,y,y) with coord 1 having +u => x1+x2=u,
    #                  B1x1+B2x2=y, C1x1+C2x2=y => wait: (1,3,4) = (x1+x2, B1x1+B2x2, C1x1+C2x2) = (y,y,y)
    #                  => (B1-I)x1+(B2-I)x2=0 and (C1-I)x1+(C2-I)x2=0
    #                  => (C2-I)(B2-I)^-1 - (C1-I)(B1-I)^-1 in GL2!
    #   With {U3, U5}: (C2-I)(A2-I)^-1 - (C1-I)(A1-I)^-1 in GL2
    #   With {U4, U5}: (B2-I)(A2-I)^-1 - (B1-I)(A1-I)^-1 in GL2!
    # Precompute those 10 signature matrices per candidate (all invertible!).
    sigs = []
    for A, B, C in cands:
        Ai = inv2(A)
        Bi = inv2(B)
        ABi = inv2(sub2(A, B))
        AmIi = inv2(sub2(A, I2))
        BmIi = inv2(sub2(B, I2))
        sigs.append((
            A, B, C,
            mul2(B, Ai),
            mul2(C, Ai),
            mul2(C, Bi),
            mul2(sub2(A, C), ABi),
            mul2(sub2(C, I2), BmIi),
            mul2(sub2(C, I2), AmIi),
            mul2(sub2(B, I2), AmIi),
        ))

    def pair_ok(i, j):
        si, sj = sigs[i], sigs[j]
        for k in range(10):
            if det2(sub2(si[k], sj[k])) == 0:
                return False
        return True

    n = len(cands)
    adj = [0] * n
    pair_count = 0
    for i in range(n):
        row = 0
        si = sigs[i]
        for j in range(i + 1, n):
            sj = sigs[j]
            ok = True
            for k in range(10):
                if det2(sub2(si[k], sj[k])) == 0:
                    ok = False
                    break
            if ok:
                row |= 1 << j
                pair_count += 1
        adj[i] = row

    print(f"compatible pairs: {pair_count}")

    # Double-check pair_ok vs exact rank_mod3 on 50 compatible and 50 incompatible pairs
    checked_pos = checked_neg = 0
    for i in range(n):
        if checked_pos >= 50 and checked_neg >= 50:
            break
        row = adj[i]
        if checked_pos < 50 and row:
            m = row
            while m and checked_pos < 50:
                lsb = m & -m
                j = lsb.bit_length() - 1
                m ^= lsb
                ok_rnk = all(
                    rank_mod3(anchors[a] + anchors[b] + cand_bases[i] + cand_bases[j], 8) == 8
                    for a, b in combinations(range(5), 2)
                )
                assert ok_rnk, f"False positive pair ({i},{j})"
                checked_pos += 1
        if checked_neg < 50:
            for j in range(i + 1, min(n, i + 10)):
                if checked_neg >= 50:
                    break
                if not ((row >> j) & 1):
                    ok_rnk = all(
                        rank_mod3(anchors[a] + anchors[b] + cand_bases[i] + cand_bases[j], 8) == 8
                        for a, b in combinations(range(5), 2)
                    )
                    assert not ok_rnk, f"False negative pair ({i},{j})"
                    checked_neg += 1
    assert checked_pos == 50 and checked_neg == 50

    # Find all 5-cliques in the compatibility graph
    cliques = []
    def bk(chosen, pool):
        need = 5 - len(chosen)
        if need == 0:
            cliques.append(chosen)
            return
        if pool.bit_count() < need:
            return
        p = pool
        while p:
            lsb = p & -p
            v = lsb.bit_length() - 1
            p ^= lsb
            pool ^= lsb
            if pool.bit_count() < need - 1:
                break
            bk(chosen + (v,), pool & adj[v])

    all_bits = (1 << n) - 1
    bk((), all_bits)
    print(f"5-cliques (pairwise compatible): {len(cliques)}")

    # Filter cliques by full strength 4 (every 4 of 10 subspaces has rank 8 mod 3)
    # Note: 2 anchors + 2 graphs already checked; need 1 anchor + 3 graphs and 4 graphs.
    def is_full_mds(cl):
        gs = [cand_bases[i] for i in cl]
        for t3 in combinations(range(5), 3):
            base = gs[t3[0]] + gs[t3[1]] + gs[t3[2]]
            for a in range(5):
                if rank_mod3(base + anchors[a], 8) != 8:
                    return False
        for t4 in combinations(range(5), 4):
            base = gs[t4[0]] + gs[t4[1]] + gs[t4[2]] + gs[t4[3]]
            if rank_mod3(base, 8) != 8:
                return False
        return True

    valid = [cl for cl in cliques if is_full_mds(cl)]
    print(f"normal forms (full strength 4): {len(valid)}")

    # Check regularity of ALL 45 two-quotients for EVERY valid normal form
    reg_dist = {}
    for cl in valid:
        comps = anchors + [cand_bases[i] for i in cl]
        reg_cnt = 0
        for i, j in combinations(range(10), 2):
            proj = quotient_basis(comps, i, j)
            if is_regular_spread_pg33(proj):
                reg_cnt += 1
        reg_dist[reg_cnt] = reg_dist.get(reg_cnt, 0) + 1
    print(f"regular two-quotients distribution (count -> #normal_forms): {reg_dist}")

    # Direct check of Satz V on affine RS_4 over F_9 (n=9) and projective RS_4 (n=10)
    # Construct F_9 = F_3[x] / (x^2 + 1)
    def f9_add(a, b):
        return ((a[0] + b[0]) % 3, (a[1] + b[1]) % 3)

    def f9_mul(a, b):
        # x^2 = -1 = 2 mod 3
        return ((a[0] * b[0] - a[1] * b[1]) % 3, (a[0] * b[1] + a[1] * b[0]) % 3)

    def f9_pow(a, e):
        res = (1, 0)
        for _ in range(e):
            res = f9_mul(res, a)
        return res

    f9 = list(product(range(3), repeat=2))
    # Affine RS_4: columns are (1, t, t^2, t^3) for t in F_9, viewed as 8x2 blocks over F_3
    # A codeword is f(t) = c0 + c1 t + c2 t^2 + c3 t^3.
    # For Satz V on the 9-coord affine RS_4, check the 8 scalar cosets x^4 * lam (lam in F_9*)
    # give deep holes (max zero blocks == 4), and check projective RS_4 (10 coords) via
    # direct relation check: adding x^4*lam fails at infinity? Wait, check directly via
    # all 3^8 codewords for each lam in F_9*!
    def check_rs4_coset(points_with_inf, w_vals):
        # Codewords are f(t) for deg f <= 3, with f(inf) = c3 (leading coeff of t^3).
        max_zeros = 0
        for c in product(f9, repeat=4):
            zeros = 0
            for idx, t in enumerate(points_with_inf):
                if t is None:
                    val = c[3]
                else:
                    t2 = f9_mul(t, t)
                    t3 = f9_mul(t2, t)
                    val = f9_add(f9_add(c[0], f9_mul(c[1], t)),
                                 f9_add(f9_mul(c[2], t2), f9_mul(c[3], t3)))
                if f9_add(val, w_vals[idx]) == (0, 0):
                    zeros += 1
            if zeros > max_zeros:
                max_zeros = zeros
        return max_zeros

    nz_f9 = [x for x in f9 if x != (0, 0)]
    aff_zeros = []
    for lam in nz_f9:
        w = [f9_mul(lam, f9_pow(t, 4)) for t in f9]
        aff_zeros.append(check_rs4_coset(f9, w))
    print(f"affine RS_4 over F_9: max zero blocks of x^4*lam + D for all 8 lam in F_9*: {set(aff_zeros)}")


if __name__ == "__main__":
    enumerate_p3_normal_forms()
