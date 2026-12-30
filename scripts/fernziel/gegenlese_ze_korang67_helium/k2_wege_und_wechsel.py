"""k2: Independent checks of sections 2-5 at q = 5, 7, 11:
- §2: uniqueness of 2-step directions in n=4; monotone pruning cost bound Δ(sum R') <= w(x)*deg(x)
- §3: S(F) axis-exchange identity; unique heavy meeting line in good planes
- §4: Cauchy-Schwarz symbol overlap bound; distinct positive e_{jk} classes collinear along i
- §5: 4-slice identity K = sum_{y in z+<k,l>} e_{ij}(y); off-axis disjointness (n=4);
      parallel kl-plane lower bound K >= 2m - 2*eps*q when M_k, M_l meet L at distinct points.
"""
from collections import Counter, defaultdict
from itertools import combinations, product
import random

from feld_gf import (
    PrimeField,
    curve_pt,
    nullspace_basis,
    rank,
    vec_add,
    vec_comb,
    vec_scale,
)


def check_dim4_two_step_uniqueness(q):
    """Check in n=4 that s*v_i + t*v_j = s'*v_k + t'*v_l (s,t,s',t' != 0) forces {i,j}={k,l}."""
    F = PrimeField(q)
    cols = [curve_pt(F, t, 4) for t in range(q)]
    if q <= 7:
        seen = {}
        for i, j in combinations(range(q), 2):
            for s, t in product(range(1, q), repeat=2):
                v = vec_comb(F, s, cols[i], t, cols[j])
                assert v not in seen, f"Collision at q={q}: {(i,j,s,t)} vs {seen[v]}"
                seen[v] = (i, j, s, t)
        expected = len(list(combinations(range(q), 2))) * (q - 1) ** 2
        assert len(seen) == expected
    else:
        # Equivalent linear-algebraic check for all subsets of size <= 4 (Vandermonde)
        for sub in combinations(range(q), 4):
            assert rank(F, [cols[i] for i in sub]) == 4
        expected = len(list(combinations(range(q), 2))) * (q - 1) ** 2
    print(f"k2_dim4_unique q={q} off_axis_count={expected} ok=True")


def check_pruning_cost_bound(q):
    """Verify exact pruning cost inequality from §2: removing x reduces sum R'_L by <= w(x)*deg(x)."""
    F = PrimeField(q)
    cols = [curve_pt(F, t, 4) for t in range(q)]
    rng = random.Random(42 + q)
    # Build synthetic weights on a sparse set of points (plus grid of lines)
    w = {}
    pts = []
    for _ in range(40):
        p = tuple(rng.randrange(q) for _ in range(4))
        w[p] = rng.randint(1, q)
        pts.append(p)
    # Build all lines of directions cols[d] containing at least 2 weighted points
    line_groups = defaultdict(set)
    for d in range(q):
        ann = nullspace_basis(F, [cols[d]])
        for p in w:
            key = tuple(sum(a[k] * p[k] for k in range(4)) % q for a in ann)
            line_groups[(d, key)].add(p)
    lines = {lk: ps for lk, ps in line_groups.items() if len(ps) >= 2}

    def rest(ps):
        if len(ps) <= 1:
            return 0
        vals = [w[p] for p in ps]
        return sum(vals) - max(vals)

    total_R = sum(rest(ps) for ps in lines.values())
    gamma_q = 2.0
    alive_pts = set(w.keys())
    alive_lines = set(lines.keys())
    pt_cost = 0
    line_cost = 0
    init_sum_w = sum(w.values())
    init_num_lines = len(lines)

    changed = True
    while changed:
        changed = False
        # Remove any point on < gamma_q alive lines
        pt_to_drop = None
        for p in sorted(alive_pts):
            deg = sum(1 for lk in alive_lines if p in lines[lk])
            if deg < gamma_q:
                pt_to_drop = (p, deg)
                break
        if pt_to_drop is not None:
            p, deg = pt_to_drop
            old_sum = sum(rest(lines[lk] & alive_pts) for lk in alive_lines)
            alive_pts.remove(p)
            new_sum = sum(rest(lines[lk] & alive_pts) for lk in alive_lines)
            drop = old_sum - new_sum
            assert 0 <= drop <= w[p] * deg
            pt_cost += drop
            changed = True
            continue
        # Remove any line with current R' < gamma_q
        for lk in sorted(alive_lines):
            rval = rest(lines[lk] & alive_pts)
            if rval < gamma_q:
                alive_lines.remove(lk)
                line_cost += rval
                changed = True
                break

    final_R = sum(rest(lines[lk] & alive_pts) for lk in alive_lines)
    assert pt_cost + line_cost + final_R == total_R
    assert pt_cost <= gamma_q * init_sum_w
    assert line_cost <= gamma_q * init_num_lines
    print(
        f"k2_pruning q={q} init_R={total_R} pt_cost={pt_cost} "
        f"line_cost={line_cost} final_R={final_R} bounds_ok=True"
    )


def build_extra_star(F, r):
    cols = [curve_pt(F, t, r) for t in range(F.q)]
    return cols, {
        vec_comb(F, s, cols[0], F.neg(s), cols[j])
        for j in range(1, F.q)
        for s in range(1, F.q)
    }


def build_extra_two_centers(F, r):
    """Two heavy stars centered at 0 and at a nonzero point u (with x_0=0, x_1=0),
    so lines in a 4-slice meet L at DIFFERENT points!
    """
    cols = [curve_pt(F, t, r) for t in range(F.q)]
    q = F.q
    extra = set()
    # Center 0: lines in (0, j) for j = 1, 2
    for j in (1, 2):
        for s in range(1, q):
            extra.add(vec_comb(F, s, cols[0], F.neg(s), cols[j]))
    # Shifted point on (0, 1)-line with x_0=0, t != 0: take u = cols[0] - cols[1]
    u = vec_comb(F, 1, cols[0], F.neg(1), cols[1])
    # Line through u in plane (0, 3)
    for s in range(1, q):
        pt = vec_add(F, u, vec_comb(F, s, cols[0], F.neg(s), cols[3]))
        if pt[1] != 0:
            extra.add(pt)
    # Note: keep u in extra (it already is, from j=1, s=1)
    assert all(p[0] == 0 and p[1] != 0 for p in extra)
    return cols, extra


def check_sections_3_4_5(q, r):
    F = PrimeField(q)
    cols, extra = build_extra_star(F, r)
    # Precompute annihilators for pairs (i, j)
    pair_ann = {}
    pair_e = {}
    for i, j in combinations(range(q), 2):
        ann = nullspace_basis(F, [cols[i], cols[j]])
        pair_ann[(i, j)] = pair_ann[(j, i)] = ann
        e = Counter(
            tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann)
            for w in extra
        )
        pair_e[(i, j)] = pair_e[(j, i)] = e

    # §3: verify S(F) = sum_{L'||j} w(L') = sum_{M||k} w(M) for all (i,j,k) and every plane F
    # containing at least one extra point (others have S(F)=0=0).
    triple_ann = {}
    planes_checked = 0
    good_checks = 0
    for i in range(q):
        others = [j for j in range(q) if j != i]
        for j, k in combinations(others, 2):
            ann3 = nullspace_basis(F, [cols[i], cols[j], cols[k]])
            triple_ann[(i, j, k)] = ann3
            # Group extra by ijk-coset (= jk-plane F in A_i)
            by_F = Counter(
                tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann3)
                for w in extra
            )
            # Also group by ij-cosets and ik-cosets projected to ijk-coset
            def proj_e(pair):
                ann2 = pair_ann[pair]
                # Map each occupied pair-coset (represented by an extra point) to ann3-coset
                res = defaultdict(list)
                seen_keys = set()
                for w in extra:
                    k2 = tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann2)
                    if k2 in seen_keys:
                        continue
                    seen_keys.add(k2)
                    k3 = tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann3)
                    res[k3].append(pair_e[pair][k2])
                return res

            ej_by_F = proj_e((i, j))
            ek_by_F = proj_e((i, k))
            for k3, s_val in by_F.items():
                assert sum(ej_by_F[k3]) == s_val
                assert sum(ek_by_F[k3]) == s_val
                planes_checked += 1
                # Test §3 heavy-line property with a = 0.6, b = 0.3, eps = 0.05 (< a/10 = 0.06)
                a, b, eps = 0.6, 0.3, 0.05
                rj = s_val - max(ej_by_F[k3])
                rk = s_val - max(ek_by_F[k3])
                if rj < eps * q and rk < eps * q:
                    assert sum(1 for v in ej_by_F[k3] if v >= b * q) <= 1
                    assert sum(1 for v in ek_by_F[k3] if v >= b * q) <= 1
                    mx_j = max(ej_by_F[k3])
                    if mx_j >= a * q:
                        mx_k = max(ek_by_F[k3])
                        assert mx_k >= mx_j - eps * q
                        assert mx_k >= b * q
                        good_checks += 1

    # §4: Check origin x = 0 in A_0: m = q-1 lines of weight q-1 each
    # U_j = {s : s*v_0 + t*v_j in W for some t != 0}
    U = {}
    for j in range(1, q):
        # For extra = {s*(v_0 - v_j) : s != 0}, U_j = {1..q-1}
        uj = set()
        for w in extra:
            # Check if w is in span(v_0, v_j) with nonzero v_j coeff
            ann = pair_ann[(0, j)]
            if all(sum(a[d] * w[d] for d in range(r)) % q == 0 for a in ann):
                # Solve w = s*v_0 + t*v_j using first 2 coords (1, 0) and (1, j)
                # w[1] = t*j mod q => t = w[1] * j^{-1}
                t = (w[1] * F.inv(j)) % q
                s = (w[0] - t) % q
                if t != 0:
                    uj.add(s)
        assert len(uj) >= q - 1
        U[j] = uj
    m = len(U)
    b = 0.5
    overlap_sum = sum(len(U[j] & U[k]) for j in U for k in U if j != k)
    assert overlap_sum >= b * b * m * m * q - m * q
    # Check distinct positive e_{jk} classes collinear along v_0
    common_total = 0
    for j, k in combinations(range(1, q), 2):
        ann_jk = pair_ann[(j, k)]
        inter = U[j] & U[k]
        classes = set()
        for s in inter:
            pt = vec_scale(F, s, cols[0])
            cls = tuple(sum(a[d] * pt[d] for d in range(r)) % q for a in ann_jk)
            assert pair_e[(j, k)][cls] >= 1
            classes.add(cls)
        assert len(classes) == len(inter)
        # Check collinearity along direction v_0 (i.e. rank of pairwise diffs <= 1)
        cls_list = list(classes)
        diffs = [
            tuple((c[t] - cls_list[0][t]) % q for t in range(len(c)))
            for c in cls_list[1:]
        ]
        assert rank(F, diffs) <= 1
        common_total += len(inter)
    assert common_total == (q - 1) * (q - 1) * (q - 2) // 2

    # §5: Check 4-slice identity K = sum_{y in z + <k,l>} e_{ij}(y) on star family (at q=7 all, at q=11 sample)
    quad_checked = 0
    quads = list(combinations(range(1, q), 3))
    if q > 7:
        quads = quads[:20]
    for j, k, l in quads:
        ann4 = nullspace_basis(F, [cols[0], cols[j], cols[k], cols[l]])
        by_Q = Counter(
            tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann4)
            for w in extra
        )
        # Compare with sum of e_{0,j}(y) projected to ann4
        ann2 = pair_ann[(0, j)]
        sum_by_Q = Counter()
        seen_k2 = set()
        for w in extra:
            k2 = tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann2)
            if k2 in seen_k2:
                continue
            seen_k2.add(k2)
            k4 = tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann4)
            sum_by_Q[k4] += pair_e[(0, j)][k2]
        assert by_Q == sum_by_Q
        quad_checked += len(by_Q)

    print(
        f"k2_sec345 q={q} r={r} planes={planes_checked} good_checks={good_checks} "
        f"common={common_total} overlap_sum={overlap_sum} quads={quad_checked} ok=True"
    )


def check_sec5_distinct_intersections(q, r):
    """Test §5 parallel kl-plane lower bound K >= 2m - 2*eps*q on two_centers family."""
    F = PrimeField(q)
    cols, extra = build_extra_two_centers(F, r)
    # In A_0, look at L = (0,1)-line through 0 (weight m = q-1),
    # M_2 = (0,2)-line through 0 (meets L at 0, weight q-1),
    # M_3 = (0,3)-line through u = cols[0] - cols[1] (meets L at u != 0, weight >= q-2).
    ann4 = nullspace_basis(F, [cols[0], cols[1], cols[2], cols[3]])
    Q0 = tuple(0 for _ in ann4)
    K = sum(
        1
        for w in extra
        if all(sum(a[d] * w[d] for d in range(r)) % q == 0 for a in ann4)
    )
    # Verify K matches sum over parallel (2,3)-planes (indexed by position along L)
    # A point w in Q0 is written as s0*v0 + s1*v1 + s2*v2 + s3*v3; its L-coord is s1.
    # For our extra points, compute plane excesses directly from (0,2) and (0,3) projections:
    ann2_02 = nullspace_basis(F, [cols[0], cols[2]])
    ann2_03 = nullspace_basis(F, [cols[0], cols[3]])
    ann2_01 = nullspace_basis(F, [cols[0], cols[1]])
    k_01 = Counter(
        tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann2_01)
        for w in extra
        if all(sum(a[d] * w[d] for d in range(r)) % q == 0 for a in ann4)
    )
    assert sum(k_01.values()) == K
    # Check weight of M_2 (through 0) and M_3 (through u)
    w_M2 = sum(
        1
        for w in extra
        if all(sum(a[d] * w[d] for d in range(r)) % q == 0 for a in ann2_02)
    )
    u = vec_comb(F, 1, cols[0], F.neg(1), cols[1])
    u_key = tuple(sum(a[d] * u[d] for d in range(r)) % q for a in ann2_03)
    w_M3 = sum(
        1
        for w in extra
        if tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann2_03) == u_key
    )
    assert w_M2 == q - 1 and w_M3 >= q - 2
    assert K >= w_M2 + w_M3
    # Verify L has weight m = q-1 and off-axis weight in Q0 is >= q-2
    z0 = tuple(0 for _ in ann2_01)
    m = k_01[z0]
    assert m == q - 1
    assert K - m >= w_M3  # confirms distinct intersection points force excess >= m - eps*q
    print(f"k2_sec5_split q={q} r={r} m={m} w_M2={w_M2} w_M3={w_M3} K={K} ok=True")


def check_pruning_nonempty_core(q):
    """Test §2 pruning on a 3x3x3-like grid where a nonempty core survives,
    checking both the monotonic drop bound and the surviving core invariants.
    """
    F = PrimeField(q)
    # Use all points in a 3-dim subcube {0,1,2}^3 x {0} in F_q^4 with weight q
    pts = [(a, b, c, 0) for a in range(3) for b in range(3) for c in range(3)]
    w = {p: q for p in pts}
    dirs = [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)]
    line_groups = defaultdict(set)
    for d_idx, dv in enumerate(dirs):
        ann = nullspace_basis(F, [dv])
        for p in pts:
            key = tuple(sum(a[k] * p[k] for k in range(4)) % q for a in ann)
            line_groups[(d_idx, key)].add(p)
    lines = {lk: ps for lk, ps in line_groups.items() if len(ps) >= 2}
    # Add 2 weak outlier points with degree 1 and weight 1
    out1 = (0, 0, 3, 0)
    out2 = (0, 1, 3, 0)
    w[out1] = 1
    w[out2] = 1
    # Line connecting out1 and out2 in dir (0,1,0,0) has R' = 1
    ann_y = nullspace_basis(F, [dirs[1]])
    k_yout = tuple(sum(a[k] * out1[k] for k in range(4)) % q for a in ann_y)
    lines[(1, k_yout)] = {out1, out2}
    # Also attach out1 to the (0,0,*,0) line
    ann_z = nullspace_basis(F, [dirs[2]])
    k_z00 = tuple(sum(a[k] * (0, 0, 0, 0)[k] for k in range(4)) % q for a in ann_z)
    lines[(2, k_z00)].add(out1)

    def rest(ps):
        if len(ps) <= 1:
            return 0
        vals = [w[p] for p in ps]
        return sum(vals) - max(vals)

    init_R = sum(rest(ps) for ps in lines.values())
    gamma_q = 2.5
    alive_pts = set(w.keys())
    alive_lines = set(lines.keys())
    pt_cost = 0
    line_cost = 0

    changed = True
    while changed:
        changed = False
        for p in sorted(alive_pts):
            deg = sum(1 for lk in alive_lines if p in lines[lk])
            if deg < gamma_q:
                old_sum = sum(rest(lines[lk] & alive_pts) for lk in alive_lines)
                alive_pts.remove(p)
                new_sum = sum(rest(lines[lk] & alive_pts) for lk in alive_lines)
                drop = old_sum - new_sum
                assert 0 <= drop <= w[p] * deg
                pt_cost += drop
                changed = True
                break
        if changed:
            continue
        for lk in sorted(alive_lines):
            rv = rest(lines[lk] & alive_pts)
            if rv < gamma_q:
                alive_lines.remove(lk)
                line_cost += rv
                changed = True
                break

    final_R = sum(rest(lines[lk] & alive_pts) for lk in alive_lines)
    assert final_R > 0 and len(alive_pts) == 27
    assert pt_cost + line_cost + final_R == init_R
    assert pt_cost <= gamma_q * sum(w.values())
    assert line_cost <= gamma_q * len(lines)
    for p in alive_pts:
        assert sum(1 for lk in alive_lines if p in lines[lk]) >= gamma_q
    for lk in alive_lines:
        assert rest(lines[lk] & alive_pts) >= gamma_q
    print(
        f"k2_pruning_core q={q} init_R={init_R} final_R={final_R} "
        f"core_pts={len(alive_pts)} core_lines={len(alive_lines)} ok=True"
    )


def check_sec3_good_plane(q):
    """Explicit test of §3 good-plane properties (unique heavy line per side,
    weight transfer w(M) >= w(L) - eps*q, intersection) in F_q^2.
    """
    a = 0.6
    b = a / 2
    eps = 0.05  # < a/10 = 0.06
    # Cross configuration: row 0 has q points, col 0 has q points (sharing (0,0))
    # => S(F) = q - 1, w(L_0) = q - 1, w(M_0) = q - 1, R_j = R_k = 0.
    # Also test slight noise: drop 1 point from col 0 (still blocked? place it at (1,1)):
    # actually put q points on row 0, q-1 points on col 0 (none at (0,0)? no, keep (0,0)),
    # wait: add 1 extra point at (1,1) to get S(F) = q, w(L_0)=q-1, w(M_0)=q-1, R_j=R_k=1.
    # At q=11: R_j = 1? 0.05*11 = 0.55 < 1, so instead test pure cross (R=0) and
    # weighted line grid at q=5,7,11 with R=0 and verify bad-plane bound S(F)/bq >= count_heavy.
    for extra_pt in (False, True):
        pts = {(0, y) for y in range(q)} | {(x, 0) for x in range(q)}
        if extra_pt:
            pts.add((1, 1))
        row_w = [sum(1 for x, y in pts if x == r) - 1 for r in range(q)]
        col_w = [sum(1 for x, y in pts if y == c) - 1 for c in range(q)]
        assert min(row_w) >= 0 and min(col_w) >= 0
        s_val = sum(row_w)
        assert s_val == sum(col_w) == len(pts) - q
        rj = s_val - max(row_w)
        rk = s_val - max(col_w)
        if not extra_pt:
            assert rj == 0 and rk == 0  # good plane!
            assert sum(1 for v in row_w if v >= b * q) == 1
            assert sum(1 for v in col_w if v >= b * q) == 1
            assert max(row_w) >= a * q
            assert max(col_w) >= max(row_w) - eps * q
            assert max(col_w) >= b * q
        else:
            # Verify incidence multiplicity bound: #heavy_lines <= S(F) / (b*q)
            n_heavy = sum(1 for v in row_w if v >= b * q)
            assert n_heavy <= s_val / (b * q)
    print(f"k2_sec3_good_plane q={q} ok=True")


def main():
    for q in (5, 7, 11):
        check_dim4_two_step_uniqueness(q)
        check_sec3_good_plane(q)
    for q in (5, 7):
        check_pruning_cost_bound(q)
        check_pruning_nonempty_core(q)
    for q in (7, 11):
        for r in (6, 7):
            check_sections_3_4_5(q, r)
            check_sec5_distinct_intersections(q, r)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
