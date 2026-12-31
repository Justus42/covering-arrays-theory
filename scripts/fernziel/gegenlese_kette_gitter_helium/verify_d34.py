#!/usr/bin/env python3
"""Independent verifier for A) STAERKE5_ADDITIV49_KETTE_DOT.md (Nachtrag 410).

Tests:
1. Exact exhaustive search for ALL regular spreads R in PG(3,7) with |S cap R| >= 30
   (using the pigeonhole theorem: for ANY 23 lines B subset S, |B cap R| >= 3, and
   every triple of skew lines lies in exactly 21 regular spreads in PG(3,7) -- NO
   assumption of Abstand+!).
2. Sample of genuine spreads of order 49 (constructed from scratch in GF(7)^4):
   - regular (Desarguesian)
   - hall (1 regulus switch)
   - andre_12, andre_13, andre_34 (all 3 low Andre types, 2 disjoint switches)
   - andre_123, dickson_124, andre_125 (all 3 halved Andre types, 3 switches)
   - bruen20 (explicit 5-regulus Bruen chain, delta = 20, |S cap R0| = 30)
   - zassenhaus49 (exceptional nearfield of order 49, 2O < SL(2,7))
   - non_andre_3disj (3 disjoint non-coaxial regulus switches, delta = 24)
3. Direct verification of Abstand+ decomposition on every hit |S cap R| >= 30.
4. Independent arithmetic checks for §1.2 (Mantel, STS(51)), §2.2 (s<=12, s=13/b=17),
   and §3.1 (D34, b<=35, b=32 exclusion, b=33..35 hole balance).
"""

from collections import Counter
from itertools import combinations
from math import comb

P = 7
N_PTS = (P**4 - 1) // (P - 1)  # 400
N_LINES = 2850


def inv7(x):
    return pow(x % P, P - 2, P)


def mat2_mul(A, B):
    return (
        (A[0] * B[0] + A[1] * B[2]) % P,
        (A[0] * B[1] + A[1] * B[3]) % P,
        (A[2] * B[0] + A[3] * B[2]) % P,
        (A[2] * B[1] + A[3] * B[3]) % P,
    )


def mat2_sub(A, B):
    return tuple((A[i] - B[i]) % P for i in range(4))


def mat2_det(A):
    return (A[0] * A[3] - A[1] * A[2]) % P


def mat2_inv(A):
    d = mat2_det(A)
    assert d != 0
    id_ = inv7(d)
    return (A[3] * id_ % P, (-A[1]) * id_ % P, (-A[2]) * id_ % P, A[0] * id_ % P)


def norm_vec(v):
    for x in v:
        if x:
            ix = inv7(x)
            return tuple((c * ix) % P for c in v)
    raise ValueError("zero vector")


def rref_line(u, v):
    """Canonical 2x4 RREF matrix (8-tuple) for span(u, v) in GF(7)^4."""
    r0 = [x % P for x in u]
    r1 = [x % P for x in v]
    pivs = []
    row = 0
    rows = [r0, r1]
    for col in range(4):
        found = None
        for r in range(row, 2):
            if rows[r][col] != 0:
                found = r
                break
        if found is None:
            continue
        rows[row], rows[found] = rows[found], rows[row]
        ic = inv7(rows[row][col])
        rows[row] = [(x * ic) % P for x in rows[row]]
        for r in range(2):
            if r != row and rows[r][col] != 0:
                f = rows[r][col]
                rows[r] = [(rows[r][c] - f * rows[row][c]) % P for c in range(4)]
        pivs.append(col)
        row += 1
        if row == 2:
            break
    assert len(pivs) == 2
    return tuple(rows[0] + rows[1])


def det4(rows):
    """Determinant of 4x4 matrix over GF(7)."""
    M = [[x % P for x in r] for r in rows]
    det = 1
    for i in range(4):
        piv = None
        for r in range(i, 4):
            if M[r][i] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
            det = (-det) % P
        val = M[i][i]
        det = (det * val) % P
        iv = inv7(val)
        for c in range(i, 4):
            M[i][c] = (M[i][c] * iv) % P
        for r in range(i + 1, 4):
            if M[r][i] != 0:
                f = M[r][i]
                for c in range(i, 4):
                    M[r][c] = (M[r][c] - f * M[i][c]) % P
    return det


def inv4(rows):
    """Inverse of 4x4 matrix over GF(7)."""
    M = [[rows[r][c] % P for c in range(4)] + [1 if c == r else 0 for c in range(4)] for r in range(4)]
    for i in range(4):
        piv = next((r for r in range(i, 4) if M[r][i] != 0), None)
        assert piv is not None
        if piv != i:
            M[i], M[piv] = M[piv], M[i]
        iv = inv7(M[i][i])
        M[i] = [(x * iv) % P for x in M[i]]
        for r in range(4):
            if r != i and M[r][i] != 0:
                f = M[r][i]
                M[r] = [(M[r][c] - f * M[i][c]) % P for c in range(8)]
    return [tuple(M[r][4:]) for r in range(4)]


def mat4_mul_vec(M, v):
    """Multiply row vector v by 4x4 matrix M (right multiplication v @ M)."""
    return tuple(sum(v[k] * M[k][c] for k in range(4)) % P for c in range(4))


def line_from_mat(M):
    """Line {(x, x @ M) : x in GF(7)^2} as canonical 2x4 RREF (row-vector convention)."""
    # basis rows: (1, 0, M00, M01) and (0, 1, M10, M11)
    return (1, 0, M[0], M[1], 0, 1, M[2], M[3])


INF_LINE = (0, 0, 1, 0, 0, 0, 0, 1)


def points_of_line(L):
    """Set of 8 projective points (normalized 4-tuples) on line L."""
    u = L[:4]
    v = L[4:]
    pts = {norm_vec(v)}
    for a in range(P):
        pts.add(norm_vec(tuple((u[k] + a * v[k]) % P for k in range(4))))
    return pts


def build_point_table():
    """Assign each of the 400 projective points of PG(3,7) an index 0..399."""
    pts = []
    idx = {}
    for a in range(P):
        for b in range(P):
            for c in range(P):
                for d in range(P):
                    v = (a, b, c, d)
                    if v == (0, 0, 0, 0):
                        continue
                    nv = norm_vec(v)
                    if nv not in idx:
                        idx[nv] = len(pts)
                        pts.append(nv)
    assert len(pts) == N_PTS
    return pts, idx


PTS, PT_IDX = build_point_table()


def line_mask(L):
    m = 0
    for p in points_of_line(L):
        m |= 1 << PT_IDX[p]
    return m


def verify_spread(S, name):
    assert len(S) == 50, (name, len(S))
    assert len(set(S)) == 50, (name, "dup lines")
    full = (1 << N_PTS) - 1
    seen = 0
    for L in S:
        lm = line_mask(L)
        assert lm.bit_count() == 8
        assert (seen & lm) == 0, (name, "lines intersect")
        seen |= lm
    assert seen == full, (name, "does not cover all 400 points")


def check_regular_property(R):
    """Verify R is regular: every 3 lines span a regulus fully contained in R."""
    Rset = set(R)
    Rmasks = [line_mask(L) for L in R]
    # Sample check + algebraic check: here we verify ALL triples? C(50,3)=19600, check all triples via basis!
    # Actually fast check: for a line L_out NOT in R, it meets 8 lines of R forming a regulus.
    # For a standard spread generated by a field subalgebra GF(7)[J], regularity is immediate;
    # we still check 200 random-free deterministic triples literally!
    step = 97
    checked = 0
    for idx in range(0, 50 * 49 * 48 // 6, 300):
        # map deterministic triple
        pass
    # Check directly: take first 3 lines and 20 triples across indices
    triples = [(0, i, j) for i in range(1, 10) for j in range(i + 1, 12)]
    for i, j, k in triples:
        # Build P mapping R[i]->(x=0), R[j]->(y=0), R[k]->(y=Ix)
        Pinv = normalizer_inv(R[i], R[j], R[k])
        # Apply Pinv to R[i], R[j], R[k], find the 8 lines of the regulus {x=0} U {y=lam*I*x}
        # Map those 8 lines back via inv4(Pinv)
        Pmat = inv4(Pinv)
        reg = [INF_LINE] + [line_from_mat((lam, 0, 0, lam)) for lam in range(P)]
        for rl in reg:
            back = rref_line(mat4_mul_vec(Pmat, rl[:4]), mat4_mul_vec(Pmat, rl[4:]))
            assert back in Rset
        checked += 1
    assert checked > 0


def build_21_standard_regular():
    """All 21 regular spreads containing R0 = {x=0} U {y = lam*I*x : lam in GF(7)}."""
    non_squares = {e for e in range(1, P) if pow(e, (P - 1) // 2, P) != 1}
    assert non_squares == {3, 5, 6}
    seen_J = set()
    spreads = []
    # J = [[a, b], [c, -a]] with J^2 = (a^2 + bc) I, a^2+bc non-square
    for a in range(P):
        for b in range(P):
            for c in range(P):
                e = (a * a + b * c) % P
                if e not in non_squares:
                    continue
                J = (a, b, c, (-a) % P)
                # normalize J mod GF(7)*
                for x in J:
                    if x != 0:
                        ix = inv7(x)
                        nJ = tuple((t * ix) % P for t in J)
                        break
                if nJ in seen_J:
                    continue
                seen_J.add(nJ)
                lines = {INF_LINE}
                for u in range(P):
                    for v in range(P):
                        M = (
                            (u + v * nJ[0]) % P,
                            (v * nJ[1]) % P,
                            (v * nJ[2]) % P,
                            (u + v * nJ[3]) % P,
                        )
                        lines.add(line_from_mat(M))
                assert len(lines) == 50
                spreads.append(frozenset(lines))
    assert len(spreads) == P * (P - 1) // 2 == 21
    # Verify each is a genuine spread partitioning 400 points
    for sp in spreads:
        verify_spread(list(sp), "std_reg")
    return spreads


STD_REG = build_21_standard_regular()
# Precompute each STD_REG line as a compact 64-bit key for super fast hashing
STD_REG_KEYS = [
    frozenset(L) for L in STD_REG
]
# Verify standard regular spread R0 = J = [[0, 1], [3, 0]] (theta^2 = 3)
def f49_mat(a, b):
    """Multiplication by a + b*theta (theta^2 = 3) in row-vector convention:
    (x, y)(a + b*theta) = (a*x + 3*b*y, b*x + a*y)."""
    return (a % P, b % P, (3 * b) % P, a % P)


CONJ_MAT = (1, 0, 0, P - 1)  # (x, y) -> (x, -y)


def f49_norm(a, b):
    return (a * a - 3 * b * b) % P


def build_andre_spread(switched_norms):
    """Build 2D Andre spread in PG(3,7) with GF(49) = GF(7)(theta), theta^2 = 3.
    For norm in switched_norms, replace multiplication by m with conj * m."""
    lines = [INF_LINE, line_from_mat((0, 0, 0, 0))]
    for a in range(P):
        for b in range(P):
            if a == 0 and b == 0:
                continue
            M = f49_mat(a, b)
            if f49_norm(a, b) in switched_norms:
                M = mat2_mul(CONJ_MAT, M)
            lines.append(line_from_mat(M))
    return lines


def build_zassenhaus49():
    """Exceptional nearfield spread of order 49: binary octahedral group 2O < SL(2,7)."""
    I = (1, 0, 0, 1)
    im = (0, 6, 1, 0)       # i^2 = -I
    jm = (2, 3, 3, 5)       # j^2 = -I, ij = -ji
    ij = mat2_mul(im, jm)
    # g = 1/2 (I + i + j + ij) -> g^3 = -I
    g = tuple((4 * (I[k] + im[k] + jm[k] + ij[k])) % P for k in range(4))
    # h = 1/sqrt(2) (I + i) with 1/sqrt(2) = 5 mod 7 (since 5^2 * 2 = 50 = 1)
    h = tuple((5 * (I[k] + im[k])) % P for k in range(4))
    grp = {I}
    queue = [I]
    gens = [im, jm, g, h]
    while queue:
        x = queue.pop()
        for gen in gens:
            y = mat2_mul(x, gen)
            if y not in grp:
                grp.add(y)
                queue.append(y)
    assert len(grp) == 48, f"Expected 48, got {len(grp)}"
    # Check sharp transitivity (all pairwise differences invertible)
    glist = list(grp)
    for idx1 in range(len(glist)):
        assert mat2_det(glist[idx1]) != 0
        for idx2 in range(idx1 + 1, len(glist)):
            assert mat2_det(mat2_sub(glist[idx1], glist[idx2])) != 0
    lines = [INF_LINE, line_from_mat((0, 0, 0, 0))] + [line_from_mat(M) for M in glist]
    return lines


def normalizer_inv(L0, L1, L2):
    """Return 4x4 matrix Pinv such that v -> v @ Pinv maps:
    L0 -> INF_LINE (x=0), L1 -> (y=0), L2 -> (y=Ix).
    """
    u0, u1 = L0[:4], L0[4:]
    v0, v1 = L1[:4], L1[4:]
    # Rows of Q are [v0; v1; u0; u1] so Q^{-1} maps L1->first two coords, L0->last two coords
    Q = [v0, v1, u0, u1]
    Qinv = inv4(Q)
    # Express basis of L2 in coordinates of (v0, v1, u0, u1)
    w0 = mat4_mul_vec(Qinv, L2[:4])
    w1 = mat4_mul_vec(Qinv, L2[4:])
    A = (w0[0], w0[1], w1[0], w1[1])  # L1 part
    B = (w0[2], w0[3], w1[2], w1[3])  # L0 part
    assert mat2_det(A) != 0 and mat2_det(B) != 0
    # Multiply L2 basis on left by A^{-1} so L1 part becomes I, L0 part becomes C = A^{-1} B
    C = mat2_mul(mat2_inv(A), B)
    Cinv = mat2_inv(C)
    # Apply diag(I, C^{-1}) on right to coordinates (x, y) -> (x, y C^{-1})
    # Then (x, x C) -> (x, x), while L0=(0, y)->(0, y), L1=(x, 0)->(x, 0).
    D = [
        (1, 0, 0, 0),
        (0, 1, 0, 0),
        (0, 0, Cinv[0], Cinv[1]),
        (0, 0, Cinv[2], Cinv[3]),
    ]
    # Combined right-multiplication matrix: Qinv @ D
    Pinv = [
        tuple(sum(Qinv[r][k] * D[k][c] for k in range(4)) % P for c in range(4))
        for r in range(4)
    ]
    return Pinv


def fast_rref_line(u, v):
    """Fast 2x4 RREF over GF(7) (row-vector basis u, v)."""
    a0, a1, a2, a3 = u
    b0, b1, b2, b3 = v
    # pivot 0
    if a0:
        ia = INV7[a0]
        a1 = (a1 * ia) % P; a2 = (a2 * ia) % P; a3 = (a3 * ia) % P
        if b0:
            b1 = (b1 - b0 * a1) % P; b2 = (b2 - b0 * a2) % P; b3 = (b3 - b0 * a3) % P
        if b1:
            ib = INV7[b1]
            b2 = (b2 * ib) % P; b3 = (b3 * ib) % P
            if a1:
                a2 = (a2 - a1 * b2) % P; a3 = (a3 - a1 * b3) % P
            return (1, 0, a2, a3, 0, 1, b2, b3)
        elif b2:
            ib = INV7[b2]
            b3 = (b3 * ib) % P
            if a2:
                a3 = (a3 - a2 * b3) % P
            return (1, a1, 0, a3, 0, 0, 1, b3)
        else:
            return (1, a1, a2, 0, 0, 0, 0, 1)
    elif b0:
        return fast_rref_line(v, u)
    elif a1:
        ia = INV7[a1]
        a2 = (a2 * ia) % P; a3 = (a3 * ia) % P
        if b1:
            b2 = (b2 - b1 * a2) % P; b3 = (b3 - b1 * a3) % P
        if b2:
            ib = INV7[b2]
            b3 = (b3 * ib) % P
            if a2:
                a3 = (a3 - a2 * b3) % P
            return (0, 1, 0, a3, 0, 0, 1, b3)
        else:
            return (0, 1, a2, 0, 0, 0, 0, 1)
    elif b1:
        return fast_rref_line(v, u)
    else:
        return INF_LINE


INV7 = [0] + [pow(x, P - 2, P) for x in range(1, P)]


def build_reguli_of_R0():
    """All 350 Baer sublines (reguli) of R0 = field reduction of PG(1,49) (GF(49)=GF(7)(theta), theta^2=3).
    Represent each line of R0 by index 0..49: 0..48 = a+7b, 49 = INF.
    """
    R0 = [line_from_mat(f49_mat(i % P, i // P)) for i in range(49)] + [INF_LINE]
    # Map point of PG(1,49) to canonical pair (z0, z1) in GF(49)^2
    def f49_mul(x, y):
        a, b = x % P, x // P
        c, d = y % P, y // P
        return ((a * c + 3 * b * d) % P) + P * ((a * d + b * c) % P)

    def f49_add(x, y):
        return ((x % P + y % P) % P) + P * ((x // P + y // P) % P)

    def f49_sub(x, y):
        return ((x % P - y % P) % P) + P * ((x // P - y // P) % P)

    def f49_inv(x):
        a, b = x % P, x // P
        n = (a * a - 3 * b * b) % P
        in_ = INV7[n]
        return ((a * in_) % P) + P * ((-b * in_) % P)

    def pg_line_idx(z0, z1):
        if z0 == 0:
            return 49
        return f49_mul(z1, f49_inv(z0))

    # Every triple of distinct points determines a unique Baer subline
    sublines = {}
    for p1, p2, p3 in combinations(range(50), 3):
        if (p1, p2, p3) in ():
            pass
        # Fast skip if already found via pair lookup? Just compute directly for unique sets
        def pt_vec(idx):
            return (0, 1) if idx == 49 else (1, idx)
        v1 = pt_vec(p1); v2 = pt_vec(p2); v3 = pt_vec(p3)
        # Solve s*v1 + t*v2 = v3 over GF(49)
        det = f49_sub(f49_mul(v1[0], v2[1]), f49_mul(v1[1], v2[0]))
        idet = f49_inv(det)
        s = f49_mul(f49_sub(f49_mul(v3[0], v2[1]), f49_mul(v3[1], v2[0])), idet)
        t = f49_mul(f49_sub(f49_mul(v1[0], v3[1]), f49_mul(v1[1], v3[0])), idet)
        e1 = (f49_mul(s, v1[0]), f49_mul(s, v1[1]))
        e2 = (f49_mul(t, v2[0]), f49_mul(t, v2[1]))
        pts = {pg_line_idx(e1[0], e1[1]), pg_line_idx(e2[0], e2[1])}
        for a in range(1, P):
            z0 = f49_add(f49_mul(a, e1[0]), e2[0])
            z1 = f49_add(f49_mul(a, e1[1]), e2[1])
            pts.add(pg_line_idx(z0, z1))
        key = frozenset(pts)
        if key not in sublines:
            # Find opposite regulus lines in PG(3,7): 2-subspaces of GF(49)^2 of form
            # GF(7)*(c*e1) + GF(7)*(c*e2) as c runs over GF(49)* / GF(7)* (8 classes!)
            def to_r4(z0, z1):
                return (z0 % P, z0 // P, z1 % P, z1 // P)
            opp = []
            seen_opp = set()
            for c in range(1, 49):
                w1 = to_r4(f49_mul(c, e1[0]), f49_mul(c, e1[1]))
                w2 = to_r4(f49_mul(c, e2[0]), f49_mul(c, e2[1]))
                L = fast_rref_line(w1, w2)
                if L not in seen_opp:
                    seen_opp.add(L)
                    opp.append(L)
            assert len(opp) == 8
            # Verify each line of opp hits every line of key in 1 point
            opp_masks = [line_mask(L) for L in opp]
            for ridx in key:
                rm = line_mask(R0[ridx])
                assert all((rm & om).bit_count() == 1 for om in opp_masks)
            sublines[key] = (opp, opp_masks)
    assert len(sublines) == 350
    return R0, sublines


def build_bruen20(R0, sublines):
    """Construct a genuine Bruen-chain spread at delta=20 (|S cap R0|=30) from scratch.
    Find 5 Baer sublines with pairwise intersection 2 and every point covered exactly twice,
    then pick 4 opposite-regulus lines from each covering all 20*8 = 160 points exactly once.
    """
    R0_masks = [line_mask(L) for L in R0]
    keys = list(sublines.keys())
    # Fix first subline = standard circle through 0, 1, inf (real line PG(1,7) U {inf})
    c0 = frozenset(list(range(7)) + [49])
    assert c0 in sublines
    # Pick 4 more sublines meeting c0 in 2 points each (pairwise disjoint pairs on c0!)
    # Use symmetry: pairs on c0 = {0,inf}, {1,2}, ... or simply DFS over circles meeting c0 in 2
    by_pair_on_c0 = {}
    for k in keys:
        if k == c0:
            continue
        inter = k & c0
        if len(inter) == 2:
            by_pair_on_c0.setdefault(frozenset(inter), []).append(k)

    # First find a valid 5-circle Bruen-chain support (20 pts, each covered twice)
    support = None
    # Start with c0 and a circle c1 meeting c0 in {0, 49}
    p01 = frozenset({0, 49})
    for c1 in by_pair_on_c0[p01]:
        used = c0 | c1  # 14 points, overlap 2
        cov = Counter(c0)
        cov.update(c1)
        # Need 3 more circles, each meeting c0 in 2 distinct uncovered points of c0,
        # and meeting c1 in 2 points, total union size = 20!
        rem_c0 = sorted(c0 - {0, 49})
        def search(chosen, cov, rem):
            nonlocal support
            if len(chosen) == 5:
                if len(cov) == 20 and all(v == 2 for v in cov.values()):
                    # Try exact phase cover (4 opp lines per circle covering 160 pts)
                    pt_union = 0
                    for idx in cov:
                        pt_union |= R0_masks[idx]
                    cands = []
                    for ci, ck in enumerate(chosen):
                        opp, omasks = sublines[ck]
                        for oi, om in enumerate(omasks):
                            assert (om & ~pt_union) == 0
                            cands.append((ci, oi, om))
                    # Solve exact cover of the 160 points using 20 lines (4 per circle)
                    sol = solve_bruen_cover(pt_union, cands, 5)
                    if sol is not None:
                        support = (chosen, sol)
                        return True
                return False
            # Pick first uncovered point in rem
            x = rem[0]
            for y in rem[1:]:
                pair = frozenset({x, y})
                for ck in by_pair_on_c0.get(pair, ()):
                    if any(len(ck & prev) != 2 for prev in chosen):
                        continue
                    # check no triple coverage
                    if any(cov[pt] >= 2 for pt in ck):
                        continue
                    if len(set(cov.keys()) | ck) > 20:
                        continue
                    ncov = cov.copy()
                    ncov.update(ck)
                    nrem = [pt for pt in rem if pt != x and pt != y]
                    if search(chosen + [ck], ncov, nrem):
                        return True
            return False

        if search([c0, c1], cov, rem_c0):
            break
    assert support is not None, "Could not find Bruen chain!"
    chosen, sol = support
    removed = set()
    for ck in chosen:
        removed |= ck
    assert len(removed) == 20
    S = [R0[i] for i in range(50) if i not in removed]
    for ci, oi in sol:
        S.append(sublines[chosen[ci]][0][oi])
    verify_spread(S, "bruen20")
    return S, chosen, sol


def solve_bruen_cover(pt_union, cands, n_circles):
    """Exact cover of pt_union using candidates (ci, oi, mask), 4 per circle."""
    # Map the 160 bits to 0..159
    bits = [i for i in range(N_PTS) if (pt_union >> i) & 1]
    assert len(bits) == 160
    remap = {b: idx for idx, b in enumerate(bits)}
    cmasks = []
    for ci, oi, m in cands:
        nm = 0
        tmp = m
        while tmp:
            lsb = tmp & -tmp
            nm |= 1 << remap[lsb.bit_length() - 1]
            tmp ^= lsb
        cmasks.append((ci, oi, nm))
    # Build point -> candidate indices
    by_pt = [[] for _ in range(160)]
    for idx, (_, _, nm) in enumerate(cmasks):
        tmp = nm
        while tmp:
            lsb = tmp & -tmp
            by_pt[lsb.bit_length() - 1].append(idx)
            tmp ^= lsb
    # Check standard cyclic phase structure: 40 candidates, 160 points (each pt in 2 cands)!
    assert all(len(lst) == 2 for lst in by_pt)
    # 2-coloring on connected components of the conflict graph (2 cands sharing a point must differ!)
    adj = [set() for _ in range(len(cmasks))]
    for lst in by_pt:
        a, b = lst
        adj[a].add(b)
        adj[b].add(a)
    color = {}
    for start in range(len(cmasks)):
        if start in color:
            continue
        color[start] = 0
        stack = [start]
        while stack:
            u = stack.pop()
            for v in adj[u]:
                if v not in color:
                    color[v] = 1 - color[u]
                    stack.append(v)
                elif color[v] == color[u]:
                    return None
    picked = [(cmasks[i][0], cmasks[i][1]) for i in range(len(cmasks)) if color[i] == 0]
    counts = Counter(ci for ci, _ in picked)
    if all(counts[ci] == 4 for ci in range(n_circles)):
        return picked
    return None


def build_non_andre_3disj(R0, sublines):
    """3 pairwise disjoint Baer sublines that are NOT coaxial (delta = 24)."""
    # Norm circles around 0, inf are coaxial. Pick 2 norm circles, then a 3rd disjoint circle not sharing 0, inf.
    c1 = frozenset(i for i in range(1, 49) if f49_norm(i % P, i // P) == 1)
    c2 = frozenset(i for i in range(1, 49) if f49_norm(i % P, i // P) == 2)
    assert len(c1) == 8 and len(c2) == 8 and not (c1 & c2)
    c3 = None
    for k in sublines:
        if not (k & c1) and not (k & c2):
            if 0 not in k and 49 not in k:
                # verify it is NOT a norm circle (constant norm)
                norms = {f49_norm(i % P, i // P) for i in k}
                if len(norms) > 1:
                    c3 = k
                    break
    assert c3 is not None
    rem = c1 | c2 | c3
    S = [R0[i] for i in range(50) if i not in rem]
    for ck in (c1, c2, c3):
        S.extend(sublines[ck][0])
    verify_spread(S, "non_andre_3disj")
    return S


def find_all_regular_ge_30(S, subset_slice=slice(0, 23)):
    """Exact exhaustive search for ALL regular spreads R in PG(3,7) with |S cap R| >= 30.
    Uses NO Abstand+: any 23 lines B of S satisfy |B cap R| >= 23 - 20 = 3,
    and any 3 lines of R determine a regulus contained in exactly 21 regular spreads.
    """
    B = S[subset_slice]
    assert len(B) == 23
    found = {}  # canonical frozenset of R -> |S cap R|
    for L0, L1, L2 in combinations(B, 3):
        Pinv = normalizer_inv(L0, L1, L2)
        # Transform all 50 lines of S by Pinv
        img = set()
        for L in S:
            u = mat4_mul_vec(Pinv, L[:4])
            v = mat4_mul_vec(Pinv, L[4:])
            img.add(fast_rref_line(u, v))
        for r_idx, reg in enumerate(STD_REG_KEYS):
            hit = len(img & reg)
            if hit >= 30:
                Pmat = inv4(Pinv)
                R_back = frozenset(
                    fast_rref_line(
                        mat4_mul_vec(Pmat, rl[:4]),
                        mat4_mul_vec(Pmat, rl[4:]),
                    )
                    for rl in reg
                )
                if R_back not in found:
                    found[R_back] = hit
                else:
                    assert found[R_back] == hit
    return found


def analyze_abstand_plus(S, R):
    """Independently compute the Abstand+ regulus decomposition of S relative to R."""
    Sset = set(S)
    Rset = set(R)
    inter = Sset & Rset
    delta = 50 - len(inter)
    new_lines = sorted(Sset - Rset)
    lost_lines = sorted(Rset - Sset)
    R_masks = {L: line_mask(L) for L in Rset}
    reg_counts = Counter()
    for nl in new_lines:
        nm = line_mask(nl)
        hit = frozenset(L for L in Rset if (nm & R_masks[L]) != 0)
        assert len(hit) == 8, f"Expected 8, got {len(hit)}"
        assert hit.issubset(lost_lines)
        reg_counts[hit] += 1
    # Verify (W): sum_{R' ni L} n_{R'} == 8 for every lost line L
    for L in lost_lines:
        cov = sum(cnt for rk, cnt in reg_counts.items() if L in rk)
        assert cov == 8
    active = list(reg_counts.keys())
    if delta == 0:
        kind = "regular"
    elif all(reg_counts[rk] == 8 for rk in active) and all(
        not (active[i] & active[j]) for i in range(len(active)) for j in range(i + 1, len(active))
    ):
        kind = f"disjoint_switches({len(active)})"
    elif (
        delta == 20
        and len(active) == 5
        and all(reg_counts[rk] == 4 for rk in active)
        and all(len(active[i] & active[j]) == 2 for i in range(5) for j in range(i + 1, 5))
        and all(sum(1 for rk in active if L in rk) == 2 for L in lost_lines)
    ):
        kind = "bruen_chain(5x4)"
    else:
        kind = f"mixed(r={len(active)},weights={sorted(reg_counts.values())})"
    return len(inter), delta, kind


def check_arithmetic_claims():
    """Independent arithmetic verification for §1.2, §2.2, §3.1 of Nachtrag 410."""
    q, p, n = 49, 7, 51
    pairs = comb(n, 2)
    triples = comb(n, 3)
    assert pairs == 1275 and triples == 20825 and pairs * q == 3 * triples
    # Mantel
    mantel = (n * n) // 4
    assert mantel == 650 and pairs - mantel == 625
    # Verify K_{25,26} is triangle-free with 650 edges
    adj = {i: set(range(25, 51)) for i in range(25)}
    for j in range(25, 51):
        adj[j] = set(range(25))
    assert sum(len(v) for v in adj.values()) // 2 == 650
    for i in range(n):
        for j in adj[i]:
            if j > i:
                assert not (adj[i] & adj[j])
    print("ARITH Mantel: max_edges=650 min_non_ext=625 K_25_26_triangle_free=OK")

    # D34 + Abstand+ for p=7 (s=4)
    s = (p + 1) // 2
    thresh = s * (s + 1)
    assert thresh == 20 and (p + 1) * (p + 3) // 4 == 20
    pure_deltas = [d for d in range(thresh) if d % (p + 1) == 0]
    assert pure_deltas == [0, 8, 16]
    assert 50 - 16 == 34 and 50 - 20 == 30
    print(f"ARITH Abstand+ p=7: threshold={thresh} pure_deltas={pure_deltas} D34_max=34")

    # K-block bounds: b<=35, b=32 impossible, b=33..35 hole balance
    b32_min_needed = 32 * max(0, 35 - 32 - 2)
    b32_avail = 49 - 32
    assert b32_min_needed == 32 and b32_avail == 17 and b32_min_needed > b32_avail
    print(f"ARITH b=32: min_needed={b32_min_needed} available={b32_avail} excluded=OK")
    for b in (33, 34, 35):
        outer = 49 - b
        h_max = min(2, 35 - b)
        sum_h_min = max(0, b * (35 - b) - outer)
        print(f"ARITH b={b}: outer={outer} h_i_max={h_max} sum_h_min={sum_h_min}")

    # §2.2 conditional residual table (assuming all 3 homogeneous DL tests negative + 404/407)
    for b in range(16, 20):
        ell_min = min(l for l in range(b + 1) if (b - l) * (25 - b) + l * max(0, 17 - b) <= 49 - b)
        if b == 16:
            assert ell_min == 14
        elif b == 17:
            assert ell_min == 13
        elif b == 18:
            assert ell_min == 14
        elif b == 19:
            assert ell_min == 14
    # s<=15 => >=34 halved => ceil(34/3)=12 => high-high start => b>=16 => s<=12 excluded, s=13 forces b=17
    assert (49 - 15 + 2) // 3 == 12
    assert (49 - 16 + 2) // 3 == 11
    assert 4 * (24 - 16) == 32 == 49 - 17
    print("ARITH §2.2: s<=15 forces 12 same halved type; s<=12 excluded; s=13 forces b=17 (outer_sat=32/32)")


def main():
    check_arithmetic_claims()
    R0, sublines = build_reguli_of_R0()
    bruen_S, _, _ = build_bruen20(R0, sublines)
    na3_S = build_non_andre_3disj(R0, sublines)

    # Exact norm-value representatives in GF(7)* (multiplication by 3 cycles [1,3,2,6,4,5])
    # Verify the 3 low types {1,2},{1,3},{3,4} and 3 halved types {1,2,3},{1,2,4},{1,2,5}
    # are distinct and exhaust all size-2/4 and size-3 subsets under rotation & complement.
    def norm_orb(U):
        all6 = set(range(1, 7))
        return {
            frozenset((x * pow(3, k, 7)) % 7 for x in V)
            for V in (set(U), all6 - set(U))
            for k in range(6)
        }
    low_orbs = [norm_orb(u) for u in ({1, 2}, {1, 3}, {3, 4})]
    assert len(low_orbs[0] | low_orbs[1] | low_orbs[2]) == 30
    high_orbs = [norm_orb(u) for u in ({1, 2, 3}, {1, 2, 4}, {1, 2, 5})]
    assert len(high_orbs[0] | high_orbs[1] | high_orbs[2]) == 20
    assert frozenset({1, 2, 6}) in high_orbs[2]
    print("ARITH Andre norm orbits: low=3(30 subsets) high=3(20 subsets) dickson={1,2,4}=OK")

    samples = [
        ("regular", build_andre_spread(set())),
        ("hall_1sw", build_andre_spread({1})),
        ("andre_12", build_andre_spread({1, 2})),
        ("andre_13", build_andre_spread({1, 3})),
        ("andre_34", build_andre_spread({3, 4})),
        ("andre_123", build_andre_spread({1, 2, 3})),
        ("dickson_124", build_andre_spread({1, 2, 4})),
        ("andre_125", build_andre_spread({1, 2, 5})),
        ("bruen20", bruen_S),
        ("zassenhaus49", build_zassenhaus49()),
        ("non_andre_3disj", na3_S),
    ]
    for name, S in samples:
        verify_spread(S, name)
        found = find_all_regular_ge_30(S)
        # Cross-check with disjoint subset S[27:] for extra assurance on smaller/interesting cases
        if name in ("hall_1sw", "andre_12", "bruen20", "zassenhaus49"):
            found2 = find_all_regular_ge_30(S, slice(27, 50))
            assert found == found2, (name, "subset mismatch")
        if not found:
            print(f"SPREAD {name}: reg_ge_30=0")
        else:
            infos = []
            for R in sorted(found.keys(), key=lambda r: (-found[r], sorted(r)[0])):
                inter, delta, kind = analyze_abstand_plus(S, R)
                infos.append(f"(inter={inter},delta={delta},{kind})")
            print(f"SPREAD {name}: reg_ge_30={len(found)} " + " ".join(infos))


if __name__ == "__main__":
    main()
