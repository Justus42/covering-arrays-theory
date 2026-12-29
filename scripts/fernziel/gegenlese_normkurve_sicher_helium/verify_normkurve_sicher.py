#!/usr/bin/env python3
"""Independent verification of safe lines on the twisted cubic over F_p.

Follows the exact definitions in Nachtrag 343 §1:
  K = {(1, t, t^2, t^3) : t in F_p} subset PG(3, p), missing P_inf = (0,0,0,1).
  S = union of all secants k_a k_b (a != b in F_p).
  Primal definition: a line L = P(V) is safe iff L cap S = empty.
  Dual definition:   a pencil B = V^perp is safe iff every nonzero f in B
                     has at most one distinct root in F_p.

Written from scratch for cross-family review (Helium).
"""

import sys
from collections import Counter


def mod_inv_table(p: int) -> list[int]:
    inv = [0] * p
    for a in range(1, p):
        inv[a] = pow(a, p - 2, p)
    return inv


def canon_vec(v: tuple[int, int, int, int], p: int, inv: list[int]) -> tuple[int, int, int, int]:
    for x in v:
        if x:
            s = inv[x]
            return ((v[0] * s) % p, (v[1] * s) % p, (v[2] * s) % p, (v[3] * s) % p)
    raise ValueError("zero vector")


def rref2(r1: tuple[int, int, int, int], r2: tuple[int, int, int, int], p: int, inv: list[int]):
    """Return canonical 2x4 RREF of the span of two linearly independent vectors."""
    a = list(r1)
    b = list(r2)
    piv = 0
    out = []
    for col in range(4):
        if piv == 2:
            break
        row_idx = None
        for r in range(piv, 2):
            cur = a if r == 0 else b
            if cur[col] != 0:
                row_idx = r
                break
        if row_idx is None:
            continue
        if row_idx != piv:
            a, b = b, a
        cur = a if piv == 0 else b
        s = inv[cur[col]]
        cur = [(x * s) % p for x in cur]
        if piv == 0:
            a = cur
            if b[col] != 0:
                f = b[col]
                b = [(b[j] - f * a[j]) % p for j in range(4)]
        else:
            b = cur
            if a[col] != 0:
                f = a[col]
                a = [(a[j] - f * b[j]) % p for j in range(4)]
        out.append(col)
        piv += 1
    if piv != 2:
        raise ValueError("vectors are linearly dependent")
    return (tuple(a), tuple(b))


def nullspace2(r1: tuple[int, int, int, int], r2: tuple[int, int, int, int], p: int, inv: list[int]):
    """Return canonical 2x4 RREF of the orthogonal complement of span(r1, r2)."""
    a, b = rref2(r1, r2, p, inv)
    # Identify pivot columns
    p1 = next(i for i in range(4) if a[i] != 0)
    p2 = next(i for i in range(4) if b[i] != 0)
    free_cols = [c for c in range(4) if c != p1 and c != p2]
    basis = []
    for fc in free_cols:
        vec = [0, 0, 0, 0]
        vec[fc] = 1
        vec[p1] = (-a[fc]) % p
        vec[p2] = (-b[fc]) % p
        basis.append(tuple(vec))
    return rref2(basis[0], basis[1], p, inv)


def iter_lines_rref(p: int):
    """Yield all (p^2 + 1)(p^2 + p + 1) subspaces of dim 2 in F_p^4 in RREF."""
    r = range(p)
    for a in r:
        for b in r:
            for c in r:
                for d in r:
                    yield ((1, 0, a, b), (0, 1, c, d))
    for a in r:
        for b in r:
            for c in r:
                yield ((1, a, 0, b), (0, 0, 1, c))
    for a in r:
        for b in r:
            yield ((1, a, b, 0), (0, 0, 0, 1))
    for a in r:
        for b in r:
            yield ((0, 1, 0, a), (0, 0, 1, b))
    for a in r:
        yield ((0, 1, a, 0), (0, 0, 0, 1))
    yield ((0, 0, 1, 0), (0, 0, 0, 1))


def find_nonsquare(p: int) -> int:
    for d in range(2, p):
        if pow(d, (p - 1) // 2, p) == p - 1:
            return d
    raise RuntimeError("no nonsquare found")


def fp2_mul(x, y, d, p):
    return ((x[0] * y[0] + d * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)


def fp2_pow(x, e, d, p):
    res = (1, 0)
    base = x
    while e > 0:
        if e & 1:
            res = fp2_mul(res, base, d, p)
        base = fp2_mul(base, base, d, p)
        e >>= 1
    return res


def fp2_sub(x, y, p):
    return ((x[0] - y[0]) % p, (x[1] - y[1]) % p)


def fp2_add(x, y, p):
    return ((x[0] + y[0]) % p, (x[1] + y[1]) % p)


def fp2_neg(x, p):
    return ((-x[0]) % p, (-x[1]) % p)


def fp2_div(x, y, d, p, inv):
    # y = (a, b), norm = a^2 - d b^2
    norm = (y[0] * y[0] - d * y[1] * y[1]) % p
    inorm = inv[norm]
    conj = (y[0], (-y[1]) % p)
    prod = fp2_mul(x, conj, d, p)
    return ((prod[0] * inorm) % p, (prod[1] * inorm) % p)


def osc_form(a, p: int) -> tuple[int, int, int, int]:
    """Osculating plane form (t - a)^3 for a in F_p, or constant 1 for a is None (inf)."""
    if a is None:
        return (1, 0, 0, 0)
    return ((-a * a * a) % p, (3 * a * a) % p, (-3 * a) % p, 1)


def count_affine_roots(u: tuple[int, int, int, int], p: int) -> int:
    u0, u1, u2, u3 = u
    cnt = 0
    for t in range(p):
        if (u0 + t * (u1 + t * (u2 + t * u3))) % p == 0:
            cnt += 1
            if cnt >= 2:
                return cnt
    return cnt


def count_distinct_proj_roots_gP(pt: tuple[int, int, int, int], p: int) -> tuple[int, bool]:
    """For point P = (x0,x1,x2,x3), compute number of distinct roots of g_P in P^1(F_p)
    and whether g_P has a conjugate pair of roots in F_{p^2} \\ F_p.
    g_P(s) = -x0*s^3 + 3*x1*s^2 - 3*x2*s + x3; inf is a root iff x0 == 0.
    """
    x0, x1, x2, x3 = pt
    c3 = (-x0) % p
    c2 = (3 * x1) % p
    c1 = (-3 * x2) % p
    c0 = x3 % p
    roots = 0
    if c3 == 0:
        roots += 1  # s = inf
    for s in range(p):
        if (c0 + s * (c1 + s * (c2 + s * c3))) % p == 0:
            roots += 1
    # Check whether g_P has a conjugate pair in F_{p^2} \ F_p.
    # A nonzero binary cubic has a conjugate pair iff it has a simple root in P^1(F_p)
    # and the remaining quadratic factor is irreducible over F_p.
    has_conj = False
    if roots == 1:
        # Either triple rational root or 1 simple rational root + irreducible quadratic.
        if c3 == 0:
            # c2*s^2 + c1*s + c0
            if c2 != 0:
                disc = (c1 * c1 - 4 * c2 * c0) % p
                if disc != 0 and pow(disc, (p - 1) // 2, p) == p - 1:
                    has_conj = True
            # If c2 == 0, then inf has multiplicity >= 2, so no conjugate pair.
        else:
            # Find the unique rational root r
            r = None
            for s in range(p):
                if (c0 + s * (c1 + s * (c2 + s * c3))) % p == 0:
                    r = s
                    break
            assert r is not None
            # Synthetic division by (s - r): c3*s^2 + q1*s + q0
            q2 = c3
            q1 = (c2 + r * q2) % p
            q0 = (c1 + r * q1) % p
            disc = (q1 * q1 - 4 * q2 * q0) % p
            if disc != 0 and pow(disc, (p - 1) // 2, p) == p - 1:
                has_conj = True
    return roots, has_conj


def build_predicted_classes(p: int, inv: list[int], d_ns: int):
    """Construct T_inf, imaginary secants, real axes, imaginary axes as primal 2x4 RREF lines."""
    # 1. T_inf: dual pencil {deg <= 1} = <(1,0,0,0), (0,1,0,0)>, primal = <(0,0,1,0), (0,0,0,1)>
    t_inf = rref2((0, 0, 1, 0), (0, 0, 0, 1), p, inv)

    # 2. Imaginary secants: for each irreducible monic quadratic q(t) = t^2 + b*t + c,
    #    dual pencil is <q(t), t*q(t)>
    imag_secants = set()
    for b in range(p):
        for c in range(p):
            disc = (b * b - 4 * c) % p
            if disc != 0 and pow(disc, (p - 1) // 2, p) == p - 1:
                u1 = (c, b, 1, 0)
                u2 = (0, c, b, 1)
                imag_secants.add(nullspace2(u1, u2, p, inv))

    # 3. Real axes: O_a cap O_b for distinct a, b in P^1(F_p); dual pencil = <osc_form(a), osc_form(b)>
    pts_p1 = [None] + list(range(p))
    real_axes = set()
    for i in range(len(pts_p1)):
        ui = osc_form(pts_p1[i], p)
        for j in range(i + 1, len(pts_p1)):
            uj = osc_form(pts_p1[j], p)
            real_axes.add(nullspace2(ui, uj, p, inv))

    # 4. Imaginary axes: for each conjugate pair {theta, theta^p} in F_{p^2} \ F_p
    #    theta = x + y*sqrt(d_ns), y in {1, ..., (p-1)//2} (since conjugate has -y).
    #    (t - theta)^3 = -theta^3 + 3*theta^2*t - 3*theta*t^2 + t^3
    #    Real part and imag part span <(t-theta)^3, (t-theta^p)^3> cap F_p[t].
    imag_axes = set()
    for x in range(p):
        for y in range(1, (p - 1) // 2 + 1):
            th = (x, y)
            th2 = fp2_mul(th, th, d_ns, p)
            th3 = fp2_mul(th2, th, d_ns, p)
            u_re = ((-th3[0]) % p, (3 * th2[0]) % p, (-3 * th[0]) % p, 1)
            u_im = ((-th3[1]) % p, (3 * th2[1]) % p, (-3 * th[1]) % p, 0)
            imag_axes.add(nullspace2(u_re, u_im, p, inv))

    return t_inf, imag_secants, real_axes, imag_axes


def check_prime(p: int):
    inv = mod_inv_table(p)
    d_ns = find_nonsquare(p)
    p_mod3 = p % 3

    # Build curve points K and secant union S directly from §1 definition
    K = [(1, t, (t * t) % p, (t * t * t) % p) for t in range(p)]
    S = set()
    for i in range(p):
        a = K[i]
        S.add(a)
        for j in range(i + 1, p):
            b = K[j]
            S.add(b)
            for lam in range(1, p):
                S.add(canon_vec((
                    (a[0] + lam * b[0]) % p,
                    (a[1] + lam * b[1]) % p,
                    (a[2] + lam * b[2]) % p,
                    (a[3] + lam * b[3]) % p,
                ), p, inv))

    # Flat index lookup table for vectors in F_p^4 -> membership in S
    p2 = p * p
    p3 = p2 * p
    in_S = bytearray(p2 * p2)
    for v in S:
        in_S[((v[0] * p + v[1]) * p + v[2]) * p + v[3]] = 1

    # Also build dual free-form lookup table (forms with <= 1 distinct affine root)
    is_free = bytearray(p2 * p2)
    free_forms = []
    for u0 in range(p):
        for u1 in range(p):
            for u2 in range(p):
                for u3 in range(p):
                    if u0 == 0 and u1 == 0 and u2 == 0 and u3 == 0:
                        continue
                    # Only store canonical vector indices too
                    ok = count_affine_roots((u0, u1, u2, u3), p) <= 1
                    idx = ((u0 * p + u1) * p + u2) * p + u3
                    if ok:
                        is_free[idx] = 1
                        if canon_vec((u0, u1, u2, u3), p, inv) == (u0, u1, u2, u3):
                            free_forms.append((u0, u1, u2, u3))

    # Method 1: Primal enumeration (every line L of PG(3,p), check L cap S = empty)
    total_lines = 0
    primal_safe = set()
    for r1, r2 in iter_lines_rref(p):
        total_lines += 1
        a0, a1, a2, a3 = r1
        b0, b1, b2, b3 = r2
        # Check r2 (already canonical)
        if in_S[((b0 * p + b1) * p + b2) * p + b3]:
            continue
        # Check r1 + lam * r2 for lam = 0..p-1 (already canonical since r1 has leading 1 in pivot col where r2 has 0!)
        safe = True
        c0, c1, c2, c3 = a0, a1, a2, a3
        for _ in range(p):
            if in_S[((c0 * p + c1) * p + c2) * p + c3]:
                safe = False
                break
            c0 += b0
            if c0 >= p:
                c0 -= p
            c1 += b1
            if c1 >= p:
                c1 -= p
            c2 += b2
            if c2 >= p:
                c2 -= p
            c3 += b3
            if c3 >= p:
                c3 -= p
        if safe:
            primal_safe.add((r1, r2))

    # Method 2: Dual enumeration (every pencil B, check all p+1 elements are free)
    dual_safe_as_primal = set()
    for r1, r2 in iter_lines_rref(p):
        a0, a1, a2, a3 = r1
        b0, b1, b2, b3 = r2
        if not is_free[((b0 * p + b1) * p + b2) * p + b3]:
            continue
        safe = True
        c0, c1, c2, c3 = a0, a1, a2, a3
        for _ in range(p):
            if not is_free[((c0 * p + c1) * p + c2) * p + c3]:
                safe = False
                break
            c0 += b0
            if c0 >= p:
                c0 -= p
            c1 += b1
            if c1 >= p:
                c1 -= p
            c2 += b2
            if c2 >= p:
                c2 -= p
            c3 += b3
            if c3 >= p:
                c3 -= p
        if safe:
            dual_safe_as_primal.add(nullspace2(r1, r2, p, inv))

    assert primal_safe == dual_safe_as_primal, f"primal/dual mismatch for p={p}"

    # Method 3: Exact comparison against theoretical classes (Satz A / Satz A')
    t_inf, imag_secants, real_axes, imag_axes = build_predicted_classes(p, inv, d_ns)
    assert t_inf not in imag_secants
    assert t_inf not in real_axes
    assert t_inf not in imag_axes
    assert imag_secants.isdisjoint(real_axes)
    assert imag_secants.isdisjoint(imag_axes)
    assert real_axes.isdisjoint(imag_axes)
    assert len(imag_secants) == p * (p - 1) // 2
    assert len(real_axes) == p * (p + 1) // 2
    assert len(imag_axes) == p * (p - 1) // 2

    if p_mod3 == 1:
        predicted = {t_inf} | imag_secants | imag_axes
    else:
        predicted = {t_inf} | imag_secants | real_axes

    assert primal_safe == predicted, (
        f"class mismatch for p={p}: extra={len(primal_safe - predicted)}, "
        f"missing={len(predicted - primal_safe)}"
    )

    # Check exact class counts in primal_safe
    c_tinf = int(t_inf in primal_safe)
    c_isec = len(primal_safe & imag_secants)
    c_rax = len(primal_safe & real_axes)
    c_iax = len(primal_safe & imag_axes)
    c_spor = len(primal_safe - ({t_inf} | imag_secants | real_axes | imag_axes))

    # Point incidence counts across all PG(3,p)
    pts_on_tinf = set()
    pts_on_isec = set()
    isec_cnt = Counter()
    rax_cnt = Counter()
    iax_cnt = Counter()
    safe_cnt = Counter()

    def line_points(line):
        r1, r2 = line
        yield r2
        for lam in range(p):
            yield (
                (r1[0] + lam * r2[0]) % p,
                (r1[1] + lam * r2[1]) % p,
                (r1[2] + lam * r2[2]) % p,
                (r1[3] + lam * r2[3]) % p,
            )

    for line in primal_safe:
        for pt in line_points(line):
            safe_cnt[pt] += 1
            if line == t_inf:
                pts_on_tinf.add(pt)
            elif line in imag_secants:
                pts_on_isec.add(pt)
                isec_cnt[pt] += 1
            elif line in real_axes:
                rax_cnt[pt] += 1
            elif line in imag_axes:
                iax_cnt[pt] += 1

    # Verify skewness properties
    assert pts_on_tinf.isdisjoint(pts_on_isec), "T_inf met an imaginary secant!"
    assert max(isec_cnt.values(), default=0) <= 1, "two imaginary secants met!"
    assert max(iax_cnt.values(), default=0) <= 1, "two imaginary axes met!"

    # Verify all points of PG(3,p) against Lemma D closed formula
    all_pts = []
    for x0 in (0, 1):
        if x0 == 1:
            for x1 in range(p):
                for x2 in range(p):
                    for x3 in range(p):
                        all_pts.append((1, x1, x2, x3))
        else:
            for x1 in (0, 1):
                if x1 == 1:
                    for x2 in range(p):
                        for x3 in range(p):
                            all_pts.append((0, 1, x2, x3))
                else:
                    for x2 in (0, 1):
                        if x2 == 1:
                            for x3 in range(p):
                                all_pts.append((0, 0, 1, x3))
                        else:
                            all_pts.append((0, 0, 0, 1))
    assert len(all_pts) == (p + 1) * (p * p + 1)

    dist = Counter()
    pts_with_4 = 0
    for pt in all_pts:
        cnt = safe_cnt[pt]
        dist[cnt] += 1
        rho, has_conj = count_distinct_proj_roots_gP(pt, p)
        on_t = int(pt in pts_on_tinf)
        on_s = int(pt in pts_on_isec)
        if p_mod3 == 2:
            pred_cnt = on_t + on_s + (rho * (rho - 1)) // 2
            assert rax_cnt[pt] == (rho * (rho - 1)) // 2
            if cnt == 4:
                assert rho == 3 and on_s == 1 and on_t == 0 and rax_cnt[pt] == 3
                pts_with_4 += 1
        else:
            pred_cnt = on_t + on_s + int(has_conj)
            assert iax_cnt[pt] == int(has_conj)
        assert cnt == pred_cnt, f"Lemma D mismatch at p={p}, pt={pt}: {cnt} != {pred_cnt}"

    max_per_pt = max(dist.keys())
    if p_mod3 == 2:
        expected_4 = (p + 1) * p * (p - 1) // 6
        assert pts_with_4 == expected_4
        assert dist[3] == 0
        assert dist[2] == p
        assert max_per_pt == 4
    else:
        assert max_per_pt == 2
        # Verify every point on an imaginary secant also lies on an imaginary axis
        for pt in pts_on_isec:
            assert iax_cnt[pt] == 1
        assert dist[2] == len(pts_on_isec) == (p * p - p) // 2 * (p + 1)

    # Check free planes pi_u (Satz A plane bound / Lemma E)
    safe_line_duals = [nullspace2(r1, r2, p, inv) for r1, r2 in primal_safe]
    p_inf = (0, 0, 0, 1)

    # Fast plane incidence: for each safe line P(V) with basis (v1, v2),
    # find all canonical u with u.v1 == 0 and u.v2 == 0 (= dual pencil points!).
    plane_safe_cnt = Counter()
    for b1, b2 in safe_line_duals:
        plane_safe_cnt[b2] += 1
        for lam in range(p):
            plane_safe_cnt[(
                (b1[0] + lam * b2[0]) % p,
                (b1[1] + lam * b2[1]) % p,
                (b1[2] + lam * b2[2]) % p,
                (b1[3] + lam * b2[3]) % p,
            )] += 1

    plane_hist = Counter()
    for u in free_forms:
        plane_hist[plane_safe_cnt[u]] += 1
    plane_r_x0 = plane_safe_cnt[(1, 0, 0, 0)]

    if p_mod3 == 1:
        assert max(plane_hist.keys()) == 2
        assert plane_r_x0 == 1
    else:
        assert plane_r_x0 == p + 1
        assert plane_hist[p + 1] == 1
        assert plane_hist[p] == p
        assert max(k for k in plane_hist if k < p) == 2

    # Check geometry of x0 = 0 for p ≡ 2 mod 3:
    # Safe lines in x0 = 0: T_inf = [1,0,0] and O_inf cap O_a = [3a^2, -3a, 1].
    # Dual conic: Y^2 = 3*X*Z. Primal conic: 3*x2^2 = 4*x1*x3.
    x0_info = ""
    if p_mod3 == 2:
        lines_in_x0 = [line for line in primal_safe if line[0][0] == 0 and line[1][0] == 0]
        assert len(lines_in_x0) == p + 1
        pt_cnt_x0 = Counter()
        for line in lines_in_x0:
            # Line equation in (x1, x2, x3): X*x1 + Y*x2 + Z*x3 = 0
            _, a1, a2, a3 = line[0]
            _, b1, b2, b3 = line[1]
            # Cross product of (a1, a2, a3) and (b1, b2, b3)
            X = (a2 * b3 - a3 * b2) % p
            Y = (a3 * b1 - a1 * b3) % p
            Z = (a1 * b2 - a2 * b1) % p
            assert (Y * Y - 3 * X * Z) % p == 0, "safe line in x0=0 not on dual conic!"
            for pt in line_points(line):
                pt_cnt_x0[pt] += 1
        assert max(pt_cnt_x0.values()) == 2
        assert pt_cnt_x0[p_inf] == 1
        x0_dist = Counter()
        for x1 in (0, 1):
            if x1 == 1:
                for x2 in range(p):
                    for x3 in range(p):
                        pt = (0, 1, x2, x3)
                        c = pt_cnt_x0[pt]
                        x0_dist[c] += 1
                        disc = (9 * x2 * x2 - 12 * x1 * x3) % p
                        if disc == 0:
                            assert c == 1
                        elif pow(disc, (p - 1) // 2, p) == 1:
                            assert c == 2
                        else:
                            assert c == 0
            else:
                for x2 in (0, 1):
                    if x2 == 1:
                        for x3 in range(p):
                            pt = (0, 0, 1, x3)
                            c = pt_cnt_x0[pt]
                            x0_dist[c] += 1
                            assert c == 2  # disc of g_P: 3*(3*1^2 - 0) = 9, always a nonzero square
                    else:
                        pt = (0, 0, 0, 1)
                        c = pt_cnt_x0[pt]
                        x0_dist[c] += 1
                        assert c == 1
        assert x0_dist[1] == p + 1
        assert x0_dist[2] == p * (p + 1) // 2
        assert x0_dist[0] == p * (p - 1) // 2
        x0_info = f" x0_conic_dist={dict(sorted(x0_dist.items()))} P_inf={pt_cnt_x0[p_inf]}"

    print(
        f"p={p} (mod3={p_mod3}): lines={total_lines} safe={len(primal_safe)} "
        f"[T_inf={c_tinf}, iSec={c_isec}, rAx={c_rax}, iAx={c_iax}, spor={c_spor}] "
        f"max_pt={max_per_pt} pt_dist={dict(sorted(dist.items()))} "
        f"plane_dist={dict(sorted(plane_hist.items()))} r(x0=0)={plane_r_x0}"
        f"{x0_info} primal==dual==classes:OK LemmaD:OK"
    )


def main():
    primes = [int(a) for a in sys.argv[1:]] if len(sys.argv) > 1 else [11, 13, 17, 19, 23]
    for p in primes:
        check_prime(p)


if __name__ == "__main__":
    main()
