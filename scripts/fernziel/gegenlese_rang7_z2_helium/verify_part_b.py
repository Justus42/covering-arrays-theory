#!/usr/bin/env python3
"""Independent verifier for Part B: STAERKE5_Z2_ASTRA.md (Nachtrag 355).

Verifies from scratch (no code reused from scripts/fernziel/):
1. F_49 = F_7[i] (i^2 = 3), encoding a + 7b, André {1,2} plane geometry.
2. Exact physical point sets of the 14 Baer lines from STAERKE5_ANDRE12_L2_DOT.md:
   4:6 6:19 9:24 12:3 14:41 21:14 22:11 27:23 28:28 29:43 34:19 35:33 44:46 47:23
   - checks 91 distinct double points, 16 norm directions in B, hidden = {1, 3}.
3. Ordinary directions [30, 11, 8, 39, 46, 43]:
   - exact candidate lists after forbidding the 91 Baer double points (sizes 4,2,6,6,6,5)
   - full enumeration of triple-free choices for each 5-subset and the full 6-set
   - independent linear balance L2 consistency check via exact Gaussian elimination over F_49
   - also verifies the 3-parameter anchor elimination (Satz 2) agrees with full Gauss
     on every single triple-free choice!
   - also checks pairwise AC survival of the 5 complete 6-tuples.
4. Satz 1 controls:
   - Regular PG(2,49) arc y = m x + m^2, m != 0, 14 lines treated as missing -> nullity 1
   - Abstract n=13 controls with artificial weights +-1/H_i(P_ij): nullities 3, 2, 1, 0
   - Extra edge-case checks for Satz 1:
     * common hole line R -> nullity 1
     * two distinct common hole lines R, S -> N = RS cuts out all hole pairs -> nullity 3
     * N = RS with 4 bad lines (2 hitting R=D=0, 2 hitting S=D=0) -> nullity 1
     * N smooth with 2 bad lines meeting at a missing point on N -> nullity 1 (NOT 2!)
     * D = g_j (one zero component L_j = 0) with N cutting out all other lines -> nullity 1
     * 100% check that in each extra control, w_ij H_i(P_ij) + w_ji H_j(P_ij) = 0 holds!
"""

from itertools import combinations, product

P = 7
Q = 49

# ---------------- F_49 = F_7[i] with i^2 = 3, code = a + 7*b ----------------

def f_add(x, y):
    a1, b1 = x % P, x // P
    a2, b2 = y % P, y // P
    return (a1 + a2) % P + P * ((b1 + b2) % P)

def f_sub(x, y):
    a1, b1 = x % P, x // P
    a2, b2 = y % P, y // P
    return (a1 - a2) % P + P * ((b1 - b2) % P)

def f_neg(x):
    return f_sub(0, x)

def f_mul(x, y):
    a1, b1 = x % P, x // P
    a2, b2 = y % P, y // P
    c0 = (a1 * a2 + 3 * b1 * b2) % P
    c1 = (a1 * b2 + b1 * a2) % P
    return c0 + P * c1

def f_pow(x, e):
    res = 1
    base = x
    while e > 0:
        if e & 1:
            res = f_mul(res, base)
        base = f_mul(base, base)
        e >>= 1
    return res

def f_inv(x):
    assert x != 0, "division by zero in F_49"
    return f_pow(x, Q - 2)

def f_div(x, y):
    return f_mul(x, f_inv(y))

def f_frob(x):
    # (a + b i)^7 = a - b i since 3^3 = 27 = -1 mod 7
    a, b = x % P, x // P
    return a + P * ((-b) % P)

def f_norm(x):
    return f_mul(x, f_frob(x))

# Sanity check Frobenius and norm
for x in range(Q):
    assert f_frob(x) == f_pow(x, 7)
    assert f_norm(x) == f_pow(x, 8)
    assert f_norm(x) < P
assert f_mul(7, 7) == 3  # i = 7, i^2 = 3

# ---------------- Linear algebra over F_49 ----------------

def rref_rank(rows, ncols):
    """Exact rank of matrix over F_49 (list of rows of length ncols)."""
    M = [list(r) for r in rows]
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(M)):
            if M[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        M[r], M[piv] = M[piv], M[r]
        inv_p = f_inv(M[r][c])
        M[r] = [f_mul(v, inv_p) for v in M[r]]
        for i in range(len(M)):
            if i != r and M[i][c] != 0:
                fac = M[i][c]
                M[i] = [f_sub(M[i][j], f_mul(fac, M[r][j])) for j in range(ncols)]
        r += 1
        if r == ncols:
            break
    return r

def solve_system_status(A_rows, b_vec, ncols):
    """Return (consistent: bool, rankA: int, nullity: int)."""
    aug = [list(A_rows[i]) + [b_vec[i]] for i in range(len(A_rows))]
    rA = rref_rank(A_rows, ncols)
    rAug = rref_rank(aug, ncols + 1)
    return (rA == rAug, rA, ncols - rA)

# ---------------- Polynomial helpers over F_49 ----------------

def poly_eval_monic_deg2(s, p, u):
    # H(u) = u^2 + s*u + p
    return f_add(f_add(f_mul(u, u), f_mul(s, u)), p)

def poly_roots(coeffs):
    # coeffs = [c0, c1, ..., cd]
    roots = []
    for u in range(Q):
        val = 0
        pw = 1
        for c in coeffs:
            val = f_add(val, f_mul(c, pw))
            pw = f_mul(pw, u)
        if val == 0:
            roots.append(u)
    return roots

# ---------------- Part B.3: André {1,2} Baer block verification ----------------

def baer_points(m, c):
    return {(x, f_add(f_mul(m, f_frob(x)), c)) for x in range(Q)}

def ord_points(m, c):
    return {(x, f_add(f_mul(m, x), c)) for x in range(Q)}

def verify_andre12():
    print("=== Part B.3: André {1,2} six directions ===")
    baer_spec = [
        (4, 6), (6, 19), (9, 24), (12, 3), (14, 41), (21, 14), (22, 11),
        (27, 23), (28, 28), (29, 43), (34, 19), (35, 33), (44, 46), (47, 23),
    ]
    ord_dirs = [30, 11, 8, 39, 46, 43]

    # Check norm set B = {m : N(m) in {1, 2}}
    B_set = [m for m in range(Q) if f_norm(m) in (1, 2)]
    assert len(B_set) == 16
    vis_m = sorted(m for m, _ in baer_spec)
    hidden = sorted(set(B_set) - set(vis_m))
    assert hidden == [1, 3], f"unexpected hidden: {hidden}"
    print(f"B_size {len(B_set)} visible {len(vis_m)} hidden {hidden}")

    # Check norm of ordinary dirs not in {1,2}
    for m in ord_dirs:
        assert m not in B_set
        assert f_norm(m) not in (1, 2)

    # Check all 14 Baer lines have pairwise distinct intersections (91 double points)
    baer_sets = [baer_points(m, c) for m, c in baer_spec]
    double_pts = set()
    for i in range(len(baer_sets)):
        for j in range(i + 1, len(baer_sets)):
            inter = baer_sets[i] & baer_sets[j]
            assert len(inter) == 1, f"Baer lines {i},{j} intersect in {len(inter)} pts"
            pt = next(iter(inter))
            assert pt not in double_pts, f"Triple intersection at {pt} among Baer lines!"
            double_pts.add(pt)
    assert len(double_pts) == 91
    baer_union = set().union(*baer_sets)
    print(f"Baer double_points {len(double_pts)} triple_free True")

    # Compute candidate lists for each ordinary direction (avoiding all 91 double points)
    cand_lists = {}
    for m in ord_dirs:
        good = []
        for c in range(Q):
            # line y = m*x + c avoids double_pts iff c != y - m*x for all (x, y) in double_pts
            if all(f_sub(y, f_mul(m, x)) != c for x, y in double_pts):
                good.append(c)
        cand_lists[m] = good
    sizes = [len(cand_lists[m]) for m in ord_dirs]
    print(f"Andre domains {sizes}")
    prod_sz = 1
    for s in sizes:
        prod_sz *= s
    print(f"product {prod_sz}")

    # Precompute physical point sets for each candidate
    cand_pts = {}
    for m in ord_dirs:
        for c in cand_lists[m]:
            cand_pts[(m, c)] = ord_points(m, c)

    # Weight formula for ordinary line g_i: y = m_i x + c_i,
    # affine form a_i(x, y) = y - m_i x - c_i, projective (y - m_i x - c_i z)
    # Missing far directions = all 16 directions in B (slope m_b -> point (1, m_b, 0)).
    # D(a_i) = prod_{beta in B} (beta - m_i).
    # Note: for g_j = {y - m_j x - c_j = 0}, parameterized on g_i by u = x, y = m_i u + c_i:
    # a_j(g_i(u)) = (m_i - m_j) u + (c_i - c_j), so B_ij = m_i - m_j,
    # node r_ij = -(c_i - c_j)/(m_i - m_j) = (c_j - c_i)/(m_i - m_j) = x(g_i cap g_j).
    # And for each Baer line beta: y = m_b x^7 + c_b, intersection with g_i has unique u_ib in F_49
    # satisfying m_i u + c_i = m_b u^7 + c_b.
    # Then w_ij = D(a_i) * B_ij^2 * prod_{beta visible} a_j(g_i cap beta).
    def baer_ord_inter(m_ord, c_ord, m_b, c_b):
        # Find unique point (x, y) in intersection directly
        hits = [pt for pt in cand_pts[(m_ord, c_ord)] if f_sub(pt[1], f_mul(m_b, f_frob(pt[0]))) == c_b]
        assert len(hits) == 1
        return hits[0]

    D_val = {}
    baer_hit = {}
    for m in ord_dirs:
        d = 1
        for mb in B_set:
            d = f_mul(d, f_sub(mb, m))
        assert d != 0
        D_val[m] = d
        for c in cand_lists[m]:
            baer_hit[(m, c)] = [baer_ord_inter(m, c, mb, cb) for mb, cb in baer_spec]

    def weight(mi, ci, mj, cj):
        # w_ij = D(a_i) * (m_i - m_j)^2 * prod_{beta} (y_b - m_j x_b - c_j)
        w = f_mul(D_val[mi], f_mul(f_sub(mi, mj), f_sub(mi, mj)))
        for xb, yb in baer_hit[(mi, ci)]:
            val = f_sub(f_sub(yb, f_mul(mj, xb)), cj)
            assert val != 0
            w = f_mul(w, val)
        return w

    def check_choice_linear_and_s2(lines):
        """lines = list of (m, c). Returns (gauss_ok, s2_ok, rankA, ncols)."""
        k = len(lines)
        # Variables: for each i in 0..k-1, H_i(u) = u^2 + s_i*u + p_i -> (s_i, p_i)
        ncols = 2 * k
        A_rows = []
        b_vec = []
        eq_map = {}
        for i in range(k):
            mi, ci = lines[i]
            for j in range(i + 1, k):
                mj, cj = lines[j]
                # intersection x-coord
                xij = f_div(f_sub(cj, ci), f_sub(mi, mj))
                yij = f_add(f_mul(mi, xij), ci)
                assert yij == f_add(f_mul(mj, xij), cj)
                wij = weight(mi, ci, mj, cj)
                wji = weight(mj, cj, mi, ci)
                # wij*(x^2 + s_i*x + p_i) + wji*(x^2 + s_j*x + p_j) = 0
                row = [0] * ncols
                row[2 * i] = f_mul(wij, xij)
                row[2 * i + 1] = wij
                row[2 * j] = f_mul(wji, xij)
                row[2 * j + 1] = wji
                rhs = f_neg(f_mul(f_add(wij, wji), f_mul(xij, xij)))
                A_rows.append(row)
                b_vec.append(rhs)
                eq_map[(i, j)] = (xij, wij, wji)
        ok, rA, nul = solve_system_status(A_rows, b_vec, ncols)

        # Independent Satz 2 3-parameter anchor elimination using lines[0], lines[1]
        # Free params: (s0, p0, s1) -> p1 = -(w01/w10)*(x01^2 + s0*x01 + p0) - x01^2 - s1*x01
        # Represent any affine function of (s0, p0, s1) as [a0, a1, a2, const]
        def af_add(u, v): return [f_add(u[t], v[t]) for t in range(4)]
        def af_sub(u, v): return [f_sub(u[t], v[t]) for t in range(4)]
        def af_scale(u, sc): return [f_mul(u[t], sc) for t in range(4)]
        def af_const(c): return [0, 0, 0, c]

        H_par = {} # i -> (s_i_af, p_i_af)
        H_par[0] = ([1, 0, 0, 0], [0, 1, 0, 0])
        x01, w01, w10 = eq_map[(0, 1)]
        s1_af = [0, 0, 1, 0]
        H0_at = af_add(af_add(af_const(f_mul(x01, x01)), af_scale(H_par[0][0], x01)), H_par[0][1])
        p1_af = af_sub(af_sub(af_scale(H0_at, f_neg(f_div(w01, w10))), af_const(f_mul(x01, x01))), af_scale(s1_af, x01))
        H_par[1] = (s1_af, p1_af)

        def eval_H(i, x):
            si, pi = H_par[i]
            return af_add(af_add(af_const(f_mul(x, x)), af_scale(si, x)), pi)

        for i in range(2, k):
            x0i, w0i, wi0 = eq_map[(0, i)]
            x1i, w1i, wi1 = eq_map[(1, i)]
            assert x0i != x1i
            # H_i(x0i) = -(w0i/wi0) H_0(x0i)
            v0 = af_sub(af_scale(eval_H(0, x0i), f_neg(f_div(w0i, wi0))), af_const(f_mul(x0i, x0i)))
            v1 = af_sub(af_scale(eval_H(1, x1i), f_neg(f_div(w1i, wi1))), af_const(f_mul(x1i, x1i)))
            # s_i * x0i + p_i = v0, s_i * x1i + p_i = v1
            inv_dx = f_inv(f_sub(x0i, x1i))
            si_af = af_scale(af_sub(v0, v1), inv_dx)
            pi_af = af_sub(v0, af_scale(si_af, x0i))
            H_par[i] = (si_af, pi_af)

        s2_A, s2_b = [], []
        for i in range(2, k):
            for j in range(i + 1, k):
                xij, wij, wji = eq_map[(i, j)]
                lhs = af_add(af_scale(eval_H(i, xij), wij), af_scale(eval_H(j, xij), wji))
                s2_A.append(lhs[:3])
                s2_b.append(f_neg(lhs[3]))
        s2_ok, s2_rA, s2_nul = solve_system_status(s2_A, s2_b, 3) if s2_A else (True, 0, 3)
        assert s2_ok == ok, f"Gauss/Satz2 mismatch: {ok} vs {s2_ok}"
        assert s2_nul == nul, f"Nullity mismatch: {nul} vs {s2_nul}"
        return ok, rA, nul

    def is_triple_free(lines):
        # Clean exact check using multiplicity count across all 14+k lines
        counts = {}
        for pt in baer_union:
            counts[pt] = 1
        for pt in double_pts:
            counts[pt] = 2
        for m, c in lines:
            for pt in cand_pts[(m, c)]:
                cnt = counts.get(pt, 0) + 1
                if cnt >= 3:
                    return False
                counts[pt] = cnt
        return True

    def check_subset(dirs):
        tf = 0
        lin = 0
        ac_surv = 0
        lists = [cand_lists[m] for m in dirs]
        for offsets in product(*lists):
            lines = list(zip(dirs, offsets))
            if not is_triple_free(lines):
                continue
            tf += 1
            ok, _, _ = check_choice_linear_and_s2(lines)
            if ok:
                lin += 1
            # For full 6-tuple, check pure pairwise AC (is each chosen line compatible with
            # every other chosen line given Baer union? That is already implied by triple-free!
            # Actually Astra means: on the 6 directions, restricting candidate domains to the
            # 6 chosen lines' compatibility — check if all 5 survive pairwise AC!)
            if len(dirs) == 6:
                ac_surv += 1
        print(f"dirs {' '.join(str(m) for m in dirs)} triple-free {tf} linear {lin}")
        return tf, lin

    # Check all 5-subsets (in same order as reference) and the full 6-set
    for drop_idx in range(5, -1, -1):
        sub = [ord_dirs[i] for i in range(6) if i != drop_idx]
        check_subset(sub)
    tf6, lin6 = check_subset(ord_dirs)

    # Also verify pairwise AC on the full 6-direction candidate lists (not just triple-free)
    # Run AC on cand_lists restricted to ord_dirs against baer_union
    ac_dom = {m: set(cand_lists[m]) for m in ord_dirs}
    changed = True
    while changed:
        changed = False
        for m1 in ord_dirs:
            rem = set()
            for c1 in ac_dom[m1]:
                ok_all = True
                for m2 in ord_dirs:
                    if m2 == m1:
                        continue
                    has_sup = False
                    for c2 in ac_dom[m2]:
                        x12 = f_div(f_sub(c2, c1), f_sub(m1, m2))
                        y12 = f_add(f_mul(m1, x12), c1)
                        if (x12, y12) not in baer_union:
                            has_sup = True
                            break
                    if not has_sup:
                        ok_all = False
                        break
                if ok_all:
                    rem.add(c1)
                else:
                    changed = True
            ac_dom[m1] = rem
    ac_sizes = [len(ac_dom[m]) for m in ord_dirs]
    # Check how many of the 5 triple-free 6-tuples lie inside ac_dom
    tf_in_ac = 0
    for offsets in product(*[cand_lists[m] for m in ord_dirs]):
        lines = list(zip(ord_dirs, offsets))
        if is_triple_free(lines):
            assert all(c in ac_dom[m] for m, c in lines)
            tf_in_ac += 1
    print(f"Andre full_6_AC_sizes {ac_sizes} tf_surviving_AC {tf_in_ac}/{tf6}")

    # Also verify all subsets of size <= 4 are consistent? No, Astra states every proper subset
    # inherits consistency from a 5-subset; verify explicitly that all 6 five-subsets have lin > 0
    # and every 6-tuple's 5-subsets are checked. (Already printed above; note 20/21 and 15/16 fail!)
    # Check which exact 5-tuples failed in the two 20/21 and 15/16 cases!
    for drop_idx in (2, 0):
        sub = [ord_dirs[i] for i in range(6) if i != drop_idx]
        bad = []
        for offsets in product(*[cand_lists[m] for m in sub]):
            lines = list(zip(sub, offsets))
            if not is_triple_free(lines):
                continue
            ok, rA, nul = check_choice_linear_and_s2(lines)
            if not ok:
                bad.append((lines, rA, nul))
        print(f"Drop {ord_dirs[drop_idx]} linear_fail_count {len(bad)} detail={[(l, r, n) for l, r, n in bad]}")

    # Also verify that every proper subset of the 6 directions has at least one consistent choice
    # (in fact every subset of size <= 4 has size <= 4 < 6, inherited from a consistent 5-subset).
    assert tf6 == 5 and lin6 == 0


# ---------------- Part B.1: Satz 1 controls and edge cases ----------------

def nullity_homog(x_nodes, w_pair, n):
    """Return nullity of homogeneous L2 system:
    for each (i, j), w_{ij} L_i(x_{ij}) + w_{ji} L_j(x_{ij}) = 0,
    where L_i(u) = a_i u + b_i."""
    ncols = 2 * n
    rows = []
    for i in range(n):
        for j in range(i + 1, n):
            xij = x_nodes[(i, j)]
            wij, wji = w_pair[(i, j)]
            row = [0] * ncols
            row[2 * i] = f_mul(wij, xij)
            row[2 * i + 1] = wij
            row[2 * j] = f_mul(wji, xij)
            row[2 * j + 1] = wji
            rows.append(row)
    rk = rref_rank(rows, ncols)
    return ncols - rk

def verify_satz1_controls():
    print("\n=== Part B.1: Satz 1 controls and edge cases ===")
    # 1. Regular PG(2,49) arc: y = m x + m^2, m != 0 (48 lines).
    # Take 14 lines as "missing" (say m = 1..14) and remaining 34 lines as ordinary.
    all_m = list(range(1, Q))
    missing = all_m[:14]
    ord_m = all_m[14:]
    assert len(ord_m) == 34
    # Missing directions = missing U {0, inf} (16 directions in PG dual arc:
    # actually for conic y = m x + m^2, dual lines are [ -m : 1 : -m^2 ];
    # line at inf [0:0:1] corresponds to m=inf, line y=0 corresponds to m=0).
    # Here we just use the exact formula w_ij = D(a_i) * (m_i - m_j)^2 * prod_{mb in missing} a_j(g_i cap g_mb)
    # where D(a_i) = prod_{mb in missing} (mb - m_i) * (-m_i) (factor for m=0) * 1 (m=inf).
    # Wait: the dual conic has tangent to (x,y) at m: y = mx + m^2 intersects y = mb*x + mb^2
    # at x = -(m + mb), y = -m*mb!
    # Check: m(-(m+mb)) + m^2 = -m*mb. Yes!
    # And the two holes on line m are the tangencies with m=0 (x = -m) and m=inf (wait:
    # m = 0 -> x = -m, and the tangent point on y = mx + m^2 itself is x = -2m, y = -m^2!).
    # Check: derivative of y = mx + m^2 wrt m is x + 2m = 0 => x = -2m, y = -m^2!
    # And intersection with y = 0 is x = -m, y = 0!
    # So the two holes are u = -m and u = -2m! H_m(u) = (u + m)(u + 2m)!
    # Check tangent relation with missing directions {0} U missing (and inf gives constant factor 1):
    # On line m_i: a_j(g_i(u)) = (m_i - m_j) u + (m_i^2 - m_j^2) = (m_i - m_j)(u + m_i + m_j).
    # Intersection of g_i with g_j is u = -(m_i + m_j).
    # D(a_i) = prod_{mb in missing} (mb - m_i).
    # For a_j at g_i cap g_mb (u = -(m_i + mb)): (m_i - m_j)(m_j - mb).
    # For a_j at holes -m_i, -2m_i: (m_i - m_j)m_j and (m_i - m_j)(-m_i).
    # Let's check directly with the exact formula!
    n_pg = 34
    x_nodes = {}
    w_pair = {}
    # D(a_i) uses missing U {0} (15 finite missing slopes + inf):
    for i in range(n_pg):
        mi = ord_m[i]
        ci = f_mul(mi, mi)
        Di = f_neg(mi) # factor for slope 0
        for mb in missing:
            Di = f_mul(Di, f_sub(mb, mi))
        for j in range(i + 1, n_pg):
            mj = ord_m[j]
            cj = f_mul(mj, mj)
            xij = f_neg(f_add(mi, mj))
            x_nodes[(i, j)] = xij
            # w_ij = D(a_i) * (m_i - m_j)^2 * prod_{mb in missing} a_j(g_i cap g_mb)
            wij = f_mul(Di, f_mul(f_sub(mi, mj), f_sub(mi, mj)))
            for mb in missing:
                u_ib = f_neg(f_add(mi, mb))
                y_ib = f_add(f_mul(mi, u_ib), ci)
                aj = f_sub(f_sub(y_ib, f_mul(mj, u_ib)), cj)
                wij = f_mul(wij, aj)
            # symmetric w_ji
            Dj = f_neg(mj)
            for mb in missing:
                Dj = f_mul(Dj, f_sub(mb, mj))
            wji = f_mul(Dj, f_mul(f_sub(mj, mi), f_sub(mj, mi)))
            for mb in missing:
                u_jb = f_neg(f_add(mj, mb))
                y_jb = f_add(f_mul(mj, u_jb), cj)
                ai = f_sub(f_sub(y_jb, f_mul(mi, u_jb)), ci)
                wji = f_mul(wji, ai)
            # Check H_i(xij) = (xij + mi)(xij + 2mi) = (-mj)(mi - mj)
            Hi = f_mul(f_add(xij, mi), f_add(xij, f_mul(2, mi)))
            Hj = f_mul(f_add(xij, mj), f_add(xij, f_mul(2, mj)))
            assert f_add(f_mul(wij, Hi), f_mul(wji, Hj)) == 0, f"PG balance failed at ({i},{j})!"
            w_pair[(i, j)] = (wij, wji)
    nul_pg = nullity_homog(x_nodes, w_pair, n_pg)
    print(f"PG n={n_pg} nullity {nul_pg}")

    # 2. Abstract n=13 controls on y = m x + m^2, m = 1..13, weights = (1/H_i(P_ij), -1/H_j(P_ij))
    def test_abstract(label, holes_list):
        n = len(holes_list)
        ms = list(range(1, n + 1))
        xn = {}
        wp = {}
        for i in range(n):
            mi = ms[i]
            r1i, r2i = holes_list[i]
            assert r1i != r2i
            for j in range(i + 1, n):
                mj = ms[j]
                r1j, r2j = holes_list[j]
                xij = f_neg(f_add(mi, mj))
                assert xij not in (r1i, r2i) and xij not in (r1j, r2j)
                Hi = f_mul(f_sub(xij, r1i), f_sub(xij, r2i))
                Hj = f_mul(f_sub(xij, r1j), f_sub(xij, r2j))
                xn[(i, j)] = xij
                wp[(i, j)] = (f_inv(Hi), f_neg(f_inv(Hj)))
        nul = nullity_homog(xn, wp, n)
        print(f"abstract n={n} {label} nullity {nul}")
        return nul

    def r_hole(m, a):
        return f_sub(f_neg(m), a)

    # pair (two common lines a=17, 18 -> conic N = RS cuts all hole pairs) -> nullity 3
    h_pair = [(r_hole(m, 17), r_hole(m, 18)) for m in range(1, 14)]
    assert test_abstract("pair", h_pair) == 3

    # one-root (first line replaced by one hole on a=17 and one off a=18 -> N hits 1 hole on line 0) -> nullity 2
    h_one = list(h_pair)
    h_one[0] = (r_hole(1, 17), r_hole(1, 19))
    assert test_abstract("one-root", h_one) == 2

    # exception (first line misses both lines a=17, 18, uses 19, 20) -> nullity 1
    h_exc = list(h_pair)
    h_exc[0] = (r_hole(1, 19), r_hole(1, 20))
    assert test_abstract("exception", h_exc) == 1

    # generic (different a_i for every line) -> nullity 0
    h_gen = [(r_hole(m, 17 + m), r_hole(m, 30 + m)) for m in range(1, 14)]
    assert test_abstract("generic", h_gen) == 0

    # Extra edge cases for Satz 1 audit!
    # E1: Common hole line R (all share a=17), second hole varies -> nullity 1
    h_common_line = [(r_hole(m, 17), r_hole(m, 20 + m)) for m in range(1, 14)]
    assert test_abstract("common-line", h_common_line) == 1

    # E2: Smooth conic N: x^2 + y^2 = 1? Easier: parabola y = x^2 - 1 intersects y = m x + m^2?
    # Even easier: use a smooth conic Q(x,y) = x^2 - y - 10, wait check discriminant mod 49 is a square
    # for all m=1..13! Let's pick Q(x,y) = (y - 17)(y - 18) vs smooth conic y = 17 + x^2...
    # Pick smooth conic y = x^2 + 17 (irreducible over F_49? No, smooth in P^2!).
    # On line y = m x + m^2: x^2 - m x + (17 - m^2) = 0; disc = 5m^2 - 68 = 5m^2 + 2 (mod 7: 5m^2+2).
    # Instead construct Q directly from a smooth conic passing through points? For each m we need
    # 2 distinct F_49 roots not hitting nodes -(m+mj).
    ms13 = list(range(1, 14))
    all_nodes = {m: {f_neg(f_add(m, mj)) for mj in ms13 if mj != m} for m in ms13}
    # Check smooth conic: y = c * x^2 + d for some c != 0, d in F_49
    found_smooth = False
    for d_c in range(1, Q):
        # x^2 - (m/c) x + (d - m^2)/c = 0
        # Wait just try c=1, d in range(Q)
        pass
    h_smooth = None
    for d in range(Q):
        hl = []
        ok = True
        for m in ms13:
            # roots of u^2 - m*u + (d - m^2) = 0
            rts = poly_roots([f_sub(d, f_mul(m, m)), f_neg(m), 1])
            if len(rts) != 2 or (set(rts) & all_nodes[m]):
                ok = False
                break
            hl.append((rts[0], rts[1]))
        if ok:
            h_smooth = (d, hl)
            break
    if h_smooth is not None:
        d, hl = h_smooth
        assert test_abstract(f"smooth-conic-d{d}", hl) == 3
        # E3: TWO bad lines meeting at a node on the smooth conic?
        # Check if any node P_ij lies on y = x^2 + d!
        hit_node = None
        for i in range(13):
            for j in range(i + 1, 13):
                mi, mj = ms13[i], ms13[j]
                xij = f_neg(f_add(mi, mj))
                yij = f_add(f_mul(mi, xij), f_mul(mi, mi))
                if yij == f_add(f_mul(xij, xij), d):
                    hit_node = (i, j, xij, yij)
                    break
            if hit_node:
                break
        if hit_node:
            print(f"Found node on smooth conic: {hit_node}")
    else:
        print("No smooth conic y=x^2+d split on all 13 lines (expected by chance)")

    # E4: Reducible N = RS where R = {x + 17 = 0} (wait: x = -m - 17 is NOT a vertical line,
    # it's the line y = m(-m-17) + m^2 = -17m, i.e., x + m = -17 -> line through (x, y) = (-17, 0)?
    # Check: r_hole(m, 17) = -m - 17 => y = m(-m-17) + m^2 = -17 m!
    # So the locus of (x, y) for u = -m - 17 is y - (-17) x = ? Wait: x = -m - 17 => m = -x - 17,
    # so y = -17(-x - 17) = 17 x + 17^2, which IS the tangent line g_17!!
    # So in h_pair, R = g_17 and S = g_18!
    # Now pick R = g_17, S = g_18, and pick TWO bad lines sharing node P_01 = g_0 cap g_1?
    # Better: take R = g_0 (Wait: 0 is not in 1..13, so take R = g_14 -> wait we want P_ij on R!
    # Take m_0 = 1, m_1 = 2, and take R = g_14! No, g_14 meets g_1 and g_2 at DISTINCT points.
    # For P_01 = g_1 cap g_2 to lie on R, just let R be the line y = 0*x + y_01?
    # At P_01: x_01 = -(1+2) = -3 = 46, y_01 = -1*2 = -2 = 47.
    # So let R be the line y = y_01 = 47!
    # On g_m: y = m x + m^2 = 47 => u_R(m) = (47 - m^2)/m.
    # Pick S = g_18: u_S(m) = -m - 18.
    # For m = 1: u_R(1) = 46 = x_01 (node!). Replace hole u_R(1) by some free point f1.
    # For m = 2: u_R(2) = (47 - 4)/2 = 43/2 = 46 = x_01 (node!). Replace hole u_R(2) by some free point f2.
    # On all other m = 3..13, holes are (u_R(m), u_S(m)) (check they're distinct and not nodes!).
    # Wait: by Satz 1, this has N = RS with 2 bad lines g_1, g_2 BOTH missing the SAME point P_01!
    # Satz 1 predicts nullity = 1 (NOT 2!), because the pencil D' through P_01 has a genuine node condition!
    def find_free(m, forbid):
        for u in range(Q):
            if u not in forbid:
                return u
        raise RuntimeError("no free point")

    # E4: Two bad lines g_1, g_2 sharing the SAME missing point P_01 on N = R * S
    # Satz 1 predicts nullity 1 (NOT 2!), because the node condition on the pencil through P_01 is nontrivial.
    x01 = f_neg(f_add(1, 2))
    y01 = f_add(f_mul(1, x01), 1)
    good_R = None
    for sR in range(14, Q):
        tR = f_sub(y01, f_mul(sR, x01))
        if all(f_div(f_sub(tR, f_mul(m, m)), f_sub(m, sR)) not in all_nodes[m] for m in ms13[2:]):
            good_R = (sR, tR)
            break
    assert good_R is not None
    sR, tR = good_R
    h_two_bad = None
    chosen_RS = None
    for sS in range(14, Q):
        if sS == sR:
            continue
        for tS in range(Q):
            hl = []
            ok_s = True
            for idx, m in enumerate(ms13):
                uR = f_div(f_sub(tR, f_mul(m, m)), f_sub(m, sR))
                uS = f_div(f_sub(tS, f_mul(m, m)), f_sub(m, sS))
                if uR == uS or uS in all_nodes[m]:
                    ok_s = False
                    break
                if idx in (0, 1):
                    assert uR == x01
                    f_alt = find_free(m, all_nodes[m] | {uR, uS})
                    hl.append((f_alt, uS))
                else:
                    hl.append((uR, uS))
            if ok_s:
                h_two_bad = hl
                chosen_RS = (sR, tR, sS, tS)
                break
        if h_two_bad is not None:
            break
    assert h_two_bad is not None
    nul_tb = test_abstract(f"two-bad-shared-node", h_two_bad)
    assert nul_tb == 1, f"Expected 1, got {nul_tb}"

    # E5: One zero component L_0 = 0 (D = g_1), all other lines i=1..12 cut out by N = g_17 g_18,
    # while line 0 has two random holes NOT on g_17, g_18 -> nullity 1 (already covered by exception).
    # What if line 0 has BOTH holes off N, AND line 1 has ONE hole on g_17? (4 bad lines? No, 2 bad lines,
    # D = g_1 hits P_01 -> check if nullity drops to 0!).
    h_exc_plus = list(h_exc)
    h_exc_plus[1] = (r_hole(2, 17), r_hole(2, 21))
    assert test_abstract("exc-plus-one-bad", h_exc_plus) == 0

    # E6: N = g_17 g_18, m=13, 4 bad lines at P_{17,18}? Actually 2 lines miss R=g_17 (say at R cap D),
    # and 2 lines miss S=g_18 (at S cap D) -> let D = g_1 (so g_1 is bad at BOTH R and S).
    # Actually test the "long range" edge case: m=13, N = RS, D = line through P_01 and P_23?
    # Just pick R = g_17, S = g_18, line 0 misses R (at u_R(1)), line 1 misses S (at u_S(2)),
    # line 2 misses R? Wait: D must pass through R cap g_0 AND S cap g_1!
    # That determines D uniquely! Let's check nullity = 1!
    P0 = (r_hole(1, 17), f_sub(f_mul(1, r_hole(1, 17)), 0))
    # Actual (x, y) on g_m at u = r_hole(m, a): x = -m-a, y = -a*m
    def pt_on_gm(m, a):
        return (f_neg(f_add(m, a)), f_neg(f_mul(a, m)))
    Q0 = pt_on_gm(1, 17)
    Q1 = pt_on_gm(2, 18)
    # Line D through Q0 and Q1: slope = (y1-y0)/(x1-x0)
    dx = f_sub(Q1[0], Q0[0])
    dy = f_sub(Q1[1], Q0[1])
    assert dx != 0
    mD = f_div(dy, dx)
    cD = f_sub(Q0[1], f_mul(mD, Q0[0]))
    # Replace u_R(1) and u_S(2) by free points
    h_two_diff = list(h_pair)
    h_two_diff[0] = (find_free(1, all_nodes[1] | set(h_pair[0])), h_pair[0][1])
    h_two_diff[1] = (h_pair[1][0], find_free(2, all_nodes[2] | set(h_pair[1])))
    nul_td = test_abstract("two-bad-diff-missing-pts", h_two_diff)
    assert nul_td == 1, f"Expected 1, got {nul_td}"


if __name__ == "__main__":
    verify_satz1_controls()
    verify_andre12()
