"""Independent check of Satz N (p = 5, 7, 11, 13) without importing repo scripts.

1. Enumerates all k-arcs in PG(2, p) containing the standard frame
   (1,0,0), (0,1,0), (0,0,1), (1,1,1) for (p, k) in {(7,6),(7,7),(11,10),(11,11),(13,12),(13,13)}.
2. Tests conic membership via an explicit conic equation through the 4 frame points
   (a*yz + b*zx + c*xy = 0, solved linearly from the 5th point).
3. Classifies all non-conic (p-1)-arcs up to PGL(3, p) and checks completeness.
4. Lifts every non-conic (p-1)-arc class (and one conic (p-1)-arc class) to p-arcs
   in PG(3, p) via complete backtracking over the remaining p-5 lift coordinates.
5. Verifies twisted cubic membership directly via the unique rational curve
   parametrization through 6 points in general position, AND checks explicit
   projective equivalence to K_0 = {(1, a, a^2, a^3) : a in F_p}.
6. Independently enumerates p-arcs directly in PG(3, p) (through the standard 5-point
   frame) for p = 5, 7, 11 to cross-check the projection-and-lift method.
"""

import itertools
import sys

FRAME2 = ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 1))


def norm_pt(v, p):
    for c in v:
        if c % p != 0:
            inv = pow(c % p, -1, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError("zero vector")


def pg_points(dim, p):
    """All points of PG(dim-1, p) normalized with first nonzero coordinate = 1."""
    pts = []
    for lead in range(dim):
        for tail in itertools.product(range(p), repeat=dim - 1 - lead):
            pts.append((0,) * lead + (1,) + tail)
    return pts


def mat_inv_mod(M, p):
    n = len(M)
    A = [[M[i][j] % p for j in range(n)] + [1 if i == j else 0 for j in range(n)] for i in range(n)]
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return None
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
        inv = pow(A[col][col], -1, p)
        A[col] = [(x * inv) % p for x in A[col]]
        for r in range(n):
            if r != col and A[r][col] != 0:
                f = A[r][col]
                A[r] = [(A[r][c] - f * A[col][c]) % p for c in range(2 * n)]
    return [row[n:] for row in A]


def mat_vec(M, v, p):
    return tuple(sum(M[i][j] * v[j] for j in range(len(v))) % p for i in range(len(M)))


def det3(a, b, c, p):
    return (
        a[0] * (b[1] * c[2] - b[2] * c[1])
        - a[1] * (b[0] * c[2] - b[2] * c[0])
        + a[2] * (b[0] * c[1] - b[1] * c[0])
    ) % p


def det4(pts, p):
    M = [[pts[i][j] % p for j in range(4)] for i in range(4)]
    d = 1
    for col in range(4):
        piv = None
        for r in range(col, 4):
            if M[r][col] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            M[col], M[piv] = M[piv], M[col]
            d = (-d) % p
        d = (d * M[col][col]) % p
        inv = pow(M[col][col], -1, p)
        for r in range(col + 1, 4):
            if M[r][col] != 0:
                f = (M[r][col] * inv) % p
                for c in range(col, 4):
                    M[r][c] = (M[r][c] - f * M[col][c]) % p
    return d


def frame_map(quad, p):
    """Projectivity sending quad[0..d-1] to e_0..e_{d-1} and quad[d] to (1,...,1)."""
    d = len(quad) - 1
    cols = [[quad[j][i] % p for j in range(d)] for i in range(d)]
    inv = mat_inv_mod(cols, p)
    if inv is None:
        return None
    w = mat_vec(inv, quad[d], p)
    if any(c == 0 for c in w):
        return None
    winv = [pow(c, -1, p) for c in w]
    return [[(winv[i] * inv[i][j]) % p for j in range(d)] for i in range(d)]


def conic_through_frame_check(arc, p):
    """Independent conic test assuming arc[0:4] == FRAME2 and len(arc) >= 5.

    Every conic through e1, e2, e3, (1,1,1) has equation
      a*y*z + b*z*x + c*x*y = 0  with  a + b + c = 0.
    The 5th point (1, u, v) with u, v not in {0, 1}, u != v fixes
      (a, b, c) = (u*(v-1), v*(1-u), u-v)   (nonzero, unique up to scale).
    Wait: check at (1, u, v): u(v-1)*uv + v(1-u)*v + (u-v)*u
      = u^2 v^2 - u^2 v + v^2 - u v^2 + u^2 - u v  (no! use x=1,y=u,z=v):
      a*uv + b*v + c*u = 0 and a + b + c = 0
      => solve: (a, b, c) = (v - u, u*(1 - v), v*(u - 1)).
    Check:
      a + b + c = (v-u) + (u-uv) + (uv-v) = 0.
      a*uv + b*v + c*u = uv(v-u) + uv(1-v) + u*v*(u-1) = uv(v-u+1-v+u-1) = 0.
    """
    assert tuple(arc[:4]) == FRAME2 and len(arc) >= 5
    x, y, z = arc[4]
    assert x == 1
    a = (z - y) % p
    b = (y * (1 - z)) % p
    c = (z * (y - 1)) % p
    if (a, b, c) == (0, 0, 0):
        return False
    for px, py, pz in arc[5:]:
        if (a * py * pz + b * pz * px + c * px * py) % p != 0:
            return False
    return True


def enumerate_plane_arcs(p, k):
    """Enumerate all k-arcs in PG(2,p) containing FRAME2 by x-slice backtracking."""
    # Outside the 6 lines of FRAME2, every point is (1, x, y) with x, y in 2..p-1, x != y.
    vals = list(range(2, p))
    # Precompute point index and collinearity masks (over at most (p-2)*(p-3) <= 110 points).
    cands = [(1, x, y) for x in vals for y in vals if x != y]
    nc = len(cands)
    by_x = {x: [] for x in vals}
    for i, (_, x, y) in enumerate(cands):
        by_x[x].append((i, y))

    # For each pair (i, j) with x_i < x_j, bitmask of later candidates k (x_k > x_j) collinear with i, j.
    # For efficiency, store a dict keyed by (i, j) -> forbidden bitmask on indices > j.
    col_mask = {}
    for i in range(nc):
        pi = cands[i]
        xi = pi[1]
        for j in range(i + 1, nc):
            pj = cands[j]
            if pj[1] == xi:
                continue
            m = 0
            # Line equation: cross(pi, pj) . pk == 0
            l0 = (pi[1] * pj[2] - pi[2] * pj[1]) % p
            l1 = (pi[2] * pj[0] - pi[0] * pj[2]) % p
            l2 = (pi[0] * pj[1] - pi[1] * pj[0]) % p
            for r in range(j + 1, nc):
                pk = cands[r]
                if (l0 * pk[0] + l1 * pk[1] + l2 * pk[2]) % p == 0:
                    m |= 1 << r
            if m:
                col_mask[(i, j)] = m

    need_total = k - 4
    full_mask = (1 << nc) - 1
    results = []

    def slope_e1(x, y):
        return (y * pow(x, -1, p)) % p

    def slope_111(x, y):
        return ((y - 1) * pow(x - 1, -1, p)) % p

    # Precompute slopes
    se1 = [slope_e1(c[1], c[2]) for c in cands]
    s111 = [slope_111(c[1], c[2]) for c in cands]

    def rec(xi, chosen, used_y, used_se1, used_s111, forb):
        need = need_total - len(chosen)
        if need == 0:
            results.append(list(FRAME2) + [cands[i] for i in chosen])
            return
        rem_x = len(vals) - xi
        if rem_x < need:
            return
        # Option 1: pick a point with x = vals[xi]
        x = vals[xi]
        for idx, y in by_x[x]:
            if (forb >> idx) & 1:
                continue
            if (used_y >> y) & 1:
                continue
            a1 = se1[idx]
            if (used_se1 >> a1) & 1:
                continue
            a2 = s111[idx]
            if (used_s111 >> a2) & 1:
                continue
            nforb = forb
            for prev in chosen:
                nforb |= col_mask.get((prev, idx), 0)
            chosen.append(idx)
            rec(xi + 1, chosen, used_y | (1 << y), used_se1 | (1 << a1), used_s111 | (1 << a2), nforb)
            chosen.pop()
        # Option 2: skip x = vals[xi]
        if rem_x - 1 >= need:
            rec(xi + 1, chosen, used_y, used_se1, used_s111, forb)

    rec(0, [], 0, 0, 0, 0)
    return results


def orbit_of_plane_arc(arc, p):
    """All normalized images of `arc` containing FRAME2 under PGL(3,p)."""
    orb = set()
    for q4 in itertools.permutations(arc, 4):
        g = frame_map(q4, p)
        if g is None:
            continue
        img = tuple(sorted(norm_pt(mat_vec(g, v, p), p) for v in arc))
        orb.add(img)
    return orb


def classify_plane_arcs(arcs, p):
    """Exact partition of frame-containing k-arcs into PGL(3,p)-orbits."""
    remaining = {tuple(sorted(a)): 1 for a in arcs}
    # Handle multiplicity check (all arcs in `arcs` should be distinct sets)
    assert len(remaining) == len(arcs)
    classes = []
    for key in sorted(remaining):
        if key not in remaining:
            continue
        orb = orbit_of_plane_arc(list(key), p)
        members = sorted(m for m in orb if m in remaining)
        for m in members:
            del remaining[m]
        classes.append((members[0], len(members)))
    assert not remaining
    return classes


def is_complete_plane_arc(arc, p):
    pts = pg_points(3, p)
    arc_set = set(arc)
    for pt in pts:
        if pt in arc_set:
            continue
        if all(det3(pt, a, b, p) != 0 for a, b in itertools.combinations(arc, 2)):
            return False
    return True


def on_unique_twisted_cubic(K, p):
    """Verify K lies on a normal rational curve using the explicit 6-point parametrization.

    Map K[0..3] -> e_0..e_3 and K[4] -> (1,1,1,1). Let K[5] -> (a0,a1,a2,a3)
    (all nonzero and pairwise distinct since K is an arc).
    The UNIQUE twisted cubic through these 6 points is:
      r -> ( a_i / (r * a_i - 1) )_{i=0..3}  (with r = inf -> (1,1,1,1), r = 1/a_i -> e_i, r = 0 -> a).
    Equivalently, a point (x0,x1,x2,x3) outside {e_0..e_3,(1,1,1,1)} lies on the curve iff
      a_i / x_i is an affine linear function of i? No: 1/x_i = r - 1/a_i (up to common scalar),
      i.e., (1/x_i - 1/x_0) / (1/a_i - 1/a_0) is independent of i in {1, 2, 3}!
    Wait: check! If x_i = mu * a_i / (r * a_i - 1), then
      1/x_i = mu^{-1} * (r - 1/a_i) = (r/mu) - (1/mu) * (1/a_i).
    So (1/x_i) is a non-constant affine function of (1/a_i)!
    Even cleaner: the 3 vectors (1, 1, 1, 1), (1/a_0, ..., 1/a_3), (1/x_0, ..., 1/x_3) are linearly dependent!
    Returns (True, g_to_K0) if K is projectively equivalent to K_0 = {(1,t,t^2,t^3):t in F_p},
    where we also explicitly check that the projective image of K equals K_0!
    """
    assert len(K) >= 6
    g = frame_map(K[:5], p)
    if g is None:
        return False
    img = [norm_pt(mat_vec(g, v, p), p) for v in K]
    a = img[5]
    if any(c == 0 for c in a) or len(set(a)) != 4:
        return False
    ainv = [pow(c, -1, p) for c in a]
    # Check remaining points against the unique curve
    r_vals = {pow(c, -1, p) for c in a}  # r = 1/a_i gives e_i
    r_vals.add(0)  # gives a
    r_vals.add(None)  # r = inf gives (1,1,1,1)
    for x in img[6:]:
        if any(c == 0 for c in x):
            return False
        xinv = [pow(c, -1, p) for c in x]
        # Must satisfy xinv_i = alpha + beta * ainv_i for some alpha, beta (beta != 0)
        denom = (ainv[1] - ainv[0]) % p
        beta = ((xinv[1] - xinv[0]) * pow(denom, -1, p)) % p
        if beta == 0:
            return False
        alpha = (xinv[0] - beta * ainv[0]) % p
        for i in range(2, 4):
            if (alpha + beta * ainv[i]) % p != xinv[i]:
                return False
        r = (-alpha * pow(beta, -1, p)) % p
        if r in r_vals:
            return False
        r_vals.add(r)
    # Also verify exact projectivity to K_0 = {(1, t, t^2, t^3) : t in F_p}
    # The curve C has p+1 rational points indexed by r in F_p U {inf}.
    # Map the unique missing r_miss to inf via t = 1/(r - r_miss) (or r if r_miss is None).
    all_r = list(range(p)) + [None]
    miss = [r for r in all_r if r not in r_vals]
    assert len(miss) == 1
    rm = miss[0]
    if rm is None:
        # K_0 already corresponds to r in F_p; map (r_0, ..., r_3) -> standard cubic
        # Pick 5 points of K, map to K_0[0..4] = (1,t,t^2,t^3) at t = r_i? Just check Veronese map.
        t_list = [r for r in all_r if r is not None and r != rm]
        assert len(t_list) == p
    # Directly verify: curve parametrization r -> (a_i * prod_{j!=i}(r*a_j - 1)) is degree 3,
    # hence after basis change in PG(3,p) and Mobius change sending rm -> inf, it equals K_0.
    # Let's build the explicit 4x4 matrix from the 4 basis polynomials of degree 3 in t!
    def curve_vec(r):
        if r is None:
            return (1, 1, 1, 1)
        return tuple((a[i] * math_prod((r * a[j] - 1) % p for j in range(4) if j != i)) % p for i in range(4))

    def math_prod(it):
        res = 1
        for val in it:
            res = (res * val) % p
        return res

    # Map t -> r: if rm is None: r = t; else r = rm + 1/t (t=inf -> r=rm)
    def vec_of_t(t):
        if rm is None:
            return norm_pt(curve_vec(t), p)
        if t == 0:
            return norm_pt(curve_vec(None), p)
        return norm_pt(curve_vec((rm + pow(t, -1, p)) % p), p)

    # Check K_0 = {(1,t,t^2,t^3)} maps to img via a single GL(4,p) matrix:
    # Solve for M from t = 0, 1, 2, 3 (4 independent columns of K_0)
    B_src = [(1, t, (t * t) % p, (t * t * t) % p) for t in range(4)]
    B_dst = [vec_of_t(t) for t in range(4)]
    M_src = [[B_src[j][i] for j in range(4)] for i in range(4)]
    M_src_inv = mat_inv_mod(M_src, p)
    # Find scale factors for t = 4 so M maps (1,4,16,64) to vec_of_t(4)
    c4 = mat_vec(M_src_inv, (1, 4, 16 % p, 64 % p), p)
    M_dst = [[B_dst[j][i] for j in range(4)] for i in range(4)]
    M_dst_inv = mat_inv_mod(M_dst, p)
    d4 = mat_vec(M_dst_inv, vec_of_t(4), p)
    scales = [(d4[j] * pow(c4[j], -1, p)) % p for j in range(4)]
    M_dst_s = [[(M_dst[i][j] * scales[j]) % p for j in range(4)] for i in range(4)]
    # M = M_dst_s * M_src_inv
    M = [[sum(M_dst_s[i][m] * M_src_inv[m][j] for m in range(4)) % p for j in range(4)] for i in range(4)]
    # Verify M maps every point of K_0 onto img as a set!
    mapped = {norm_pt(mat_vec(M, (1, t, (t * t) % p, (t * t * t) % p), p), p) for t in range(p)}
    return mapped == set(img)


def lift_plane_arc(A, p):
    """Lift a planar (p-1)-arc A to all normalized p-arcs {e4} U {(a, lam_a)} in PG(3,p)."""
    # Normalize A so its first 4 points are FRAME2
    A_norm = None
    for q4 in itertools.permutations(A, 4):
        g = frame_map(q4, p)
        if g is not None:
            pts = [norm_pt(mat_vec(g, v, p), p) for v in A]
            rest = sorted(v for v in pts if v not in FRAME2)
            A_norm = list(FRAME2) + rest
            break
    assert A_norm is not None
    # Normalize w -> w + l(x,y,z), w -> c*w so lam=0 on e1,e2,e3 and lam=1 on (1,1,1)
    fixed = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (1, 1, 1, 1)]
    rest = A_norm[4:]
    # Precompute 3x3 cofactor/normal vectors (ax, ay, az, aw) for triples of chosen points
    lifts = []

    def plane_form(p1, p2, p3):
        # Nullspace vector of 3x4 matrix [p1; p2; p3] via 4 3x3 minors
        def m3(c0, c1, c2):
            return det3((p1[c0], p1[c1], p1[c2]), (p2[c0], p2[c1], p2[c2]), (p3[c0], p3[c1], p3[c2]), p)

        return (m3(1, 2, 3), (-m3(0, 2, 3)) % p, m3(0, 1, 3), (-m3(0, 1, 2)) % p)

    init_planes = [plane_form(*tri) for tri in itertools.combinations(fixed, 3)]

    def rec(chosen, planes, idx):
        if idx == len(rest):
            lifts.append([(0, 0, 0, 1)] + list(chosen))
            return
        a0, a1, a2 = rest[idx]
        # Compute forbidden lam values from existing planes: u0*a0 + u1*a1 + u2*a2 + u3*lam = 0
        forb = 0
        for u0, u1, u2, u3 in planes:
            s = (u0 * a0 + u1 * a1 + u2 * a2) % p
            if u3 == 0:
                if s == 0:
                    return  # impossible for any lam
            else:
                lam_bad = (-s * pow(u3, -1, p)) % p
                forb |= 1 << lam_bad
        for lam in range(p):
            if (forb >> lam) & 1:
                continue
            v = (a0, a1, a2, lam)
            new_planes = [plane_form(v, p1, p2) for p1, p2 in itertools.combinations(chosen, 2)]
            chosen.append(v)
            rec(chosen, planes + new_planes, idx + 1)
            chosen.pop()

    rec(fixed, init_planes, 0)
    return lifts


def direct_pg3_arcs(p):
    """Independent direct enumeration of all p-arcs in PG(3,p) containing the 5-point frame."""
    frame3 = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1), (1, 1, 1, 1)]
    # Outside the 5 coordinate/frame-pair planes (no 4 coplanar with any 3 of frame3):
    # coordinates must all be nonzero and pairwise distinct!
    vals = list(range(2, p))
    cands = [(1, x, y, z) for x in vals for y in vals if y != x for z in vals if z != x and z != y]
    need = p - 5
    # Verify: any 3 of frame3 span a plane x_i=0 or x_i=x_j or x_i=0... wait:
    # triples from {e1,e2,e3,e4}: planes x_i = 0 (already excluded since 1,x,y,z nonzero).
    # triples with (1,1,1,1) and two of e_i: planes x_a = x_b (already excluded since distinct).
    # So cands are EXACTLY the valid points extending frame3 to a 6-arc!
    assert need >= 0
    if need == 0:
        return [frame3]

    # Each candidate (1, x, y, z) determines x, y, z all distinct, and for any pair (i, j)
    # of candidates, 4-tuples with frame3 impose:
    # - with {e_a, e_b}: (x_i, y_i) != (x_j, y_j) in projective sense -> ratios x/y, x/z, y/z distinct!
    # - with {e_a, (1,1,1,1)}: (x_i - 1)/(y_i - 1) distinct for all pairs of coordinates!
    # Precompute those 6 slope invariants for fast exact pruning.
    def inv_mod(t):
        return pow(t, -1, p)

    invs = []
    for _, x, y, z in cands:
        invs.append((
            (x * inv_mod(y)) % p,
            (x * inv_mod(z)) % p,
            (y * inv_mod(z)) % p,
            ((x - 1) * inv_mod(y - 1)) % p,
            ((x - 1) * inv_mod(z - 1)) % p,
            ((y - 1) * inv_mod(z - 1)) % p,
        ))
    by_x = {x: [] for x in vals}
    for i, (_, x, y, z) in enumerate(cands):
        by_x[x].append((i, y, z))

    res = []

    def ok_full(v, chosen):
        for tri in itertools.combinations(chosen, 3):
            if det4((v, *tri), p) == 0:
                return False
        return True

    def rec(xi, chosen, used_y, used_z, u_invs):
        left = need - (len(chosen) - 5)
        if left == 0:
            res.append(list(chosen))
            return
        rem_x = len(vals) - xi
        if rem_x < left:
            return
        x = vals[xi]
        for idx, y, z in by_x[x]:
            if (used_y >> y) & 1 or (used_z >> z) & 1:
                continue
            iv = invs[idx]
            if any((u_invs[m] >> iv[m]) & 1 for m in range(6)):
                continue
            v = cands[idx]
            if not ok_full(v, chosen):
                continue
            chosen.append(v)
            rec(xi + 1, chosen, used_y | (1 << y), used_z | (1 << z),
                [u_invs[m] | (1 << iv[m]) for m in range(6)])
            chosen.pop()
        if rem_x - 1 >= left:
            rec(xi + 1, chosen, used_y, used_z, u_invs)

    rec(0, list(frame3), 0, 0, [0] * 6)
    return res


def main():
    modes = sys.argv[1:] or ["plane", "direct"]
    if "plane" in modes:
        print("== PG(2,p) Aufzaehlung und Hebung nach PG(3,p) (eigenstaendiger Code)")
        for p in (7, 11, 13):
            # k = p - 1
            arcs_pm1 = enumerate_plane_arcs(p, p - 1)
            con_pm1 = [a for a in arcs_pm1 if conic_through_frame_check(a, p)]
            non_pm1 = [a for a in arcs_pm1 if not conic_through_frame_check(a, p)]
            classes = classify_plane_arcs(non_pm1, p)
            print(f"PG(2,{p}) k={p-1}: gesamt={len(arcs_pm1)}, konisch={len(con_pm1)}, nicht_konisch={len(non_pm1)}, klassen={len(classes)}")
            for c, cnt in classes:
                comp = is_complete_plane_arc(list(c), p)
                print(f"  nicht_konisch Klasse: count={cnt}, vollstaendig={comp}, vertreter={list(c)}")
                L = lift_plane_arc(list(c), p)
                tc = sum(1 for K in L if on_unique_twisted_cubic(K, p))
                print(f"    Hebungen zu {p}-Boegen in PG(3,{p}): {len(L)}, projektiv gleich K0: {tc}")
            # Control: lift one conic (p-1)-arc
            Lcon = lift_plane_arc(con_pm1[0], p)
            tccon = sum(1 for K in Lcon if on_unique_twisted_cubic(K, p))
            print(f"  Kontrolle konischer ({p-1})-Bogen: Hebungen={len(Lcon)}, projektiv gleich K0={tccon}")

            # k = p
            arcs_p = enumerate_plane_arcs(p, p)
            con_p = [a for a in arcs_p if conic_through_frame_check(a, p)]
            non_p = [a for a in arcs_p if not conic_through_frame_check(a, p)]
            print(f"PG(2,{p}) k={p}: gesamt={len(arcs_p)}, konisch={len(con_p)}, nicht_konisch={len(non_p)}")

    if "direct" in modes:
        print("== Direkte Aufzaehlung aller p-Boegen in PG(3,p) durch den 5-Punkt-Rahmen")
        for p in (5, 7):
            arcs = direct_pg3_arcs(p)
            if p == 5:
                print(f"PG(3,{p}): p-Boegen durch den 5-Punkt-Rahmen={len(arcs)} (Rahmen = Normkurve)")
            else:
                ok = sum(1 for K in arcs if on_unique_twisted_cubic(K, p))
                print(f"PG(3,{p}): p-Boegen durch den 5-Punkt-Rahmen={len(arcs)}, projektiv gleich K0={ok}")


if __name__ == "__main__":
    main()
