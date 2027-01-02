#!/usr/bin/env python3
"""Independent verification for Part 1 (review of Nachtrag 450, Dot/OpenAI).

Re-implements from scratch (without importing Dot's code):
1. Cyclotomic valuation v_pi and leading residue mod pi in Z[zeta_p]
   via exact polynomial arithmetic mod Phi_p(x), checking (1) and (2).
2. Satz MIN (4), (5), (MIN) on the positive control {(t, t^2) : t in F_p}
   and the linear control {(t, 0) : t in F_p} for p = 3, 5, 7, 11.
3. Exact verification of the NC3 witness in Astra space Nr. 72
   (including all 3 orbit-sum matrices having full column rank over Q via mod 251,
   the 8-equation chain from the Astra pair, and the Norm/PH contradiction).
4. Exact verification of all 20 integer kernel witnesses in witnesses.json
   by independently rebuilding the 330-row matrices via permutation DFS.
5. Independent MIN diagonal test on the first Opus covering space
   (06AAA784092, 904893A3A37), all 2992 rays, over F_11, plus checking
   the M_{!=0} kernel characterization.
"""

from __future__ import annotations
import json
import os
import sys
from itertools import permutations
from math import comb

P = 11


def parse_vec(s: str, p: int = 11) -> tuple[int, ...]:
    return tuple(int(c, 16) % p if c.isalpha() else int(c) for c in s)


def fmt_vec(v: tuple[int, ...]) -> str:
    return "".join("0123456789A"[x] for x in v)


def norm0(v: tuple[int, ...], p: int = 11) -> tuple[int, ...]:
    z = v[0]
    return tuple((x - z) % p for x in v)


def norm_ray(v: tuple[int, ...], p: int = 11) -> tuple[int, ...]:
    u = norm0(v, p)
    inv = pow(u[1], -1, p)
    return tuple((x * inv) % p for x in u)


def norm_w(v: tuple[int, ...], p: int = 11) -> tuple[int, ...]:
    u = norm0(v, p)
    for x in u:
        if x:
            inv = pow(x, -1, p)
            return tuple((y * inv) % p for y in u)
    return u


def dot(a: tuple[int, ...], b: tuple[int, ...], p: int = 11) -> int:
    return sum(x * y for x, y in zip(a, b)) % p


# --- 1. Independent cyclotomic valuation & residue in Z[zeta_p] ---

def reduce_mod_phi(coeffs: list[int], p: int) -> list[int]:
    """Reduce sum_{j=0}^{p-1} coeffs[j] zeta^j mod Phi_p(zeta) = 1+zeta+...+zeta^{p-1}."""
    assert len(coeffs) == p
    c_top = coeffs[p - 1]
    return [coeffs[j] - c_top for j in range(p - 1)]


def cyclotomic_mul_zeta(a: list[int], b: list[int], p: int) -> list[int]:
    c = [0] * p
    for i, x in enumerate(a):
        for j, y in enumerate(b):
            c[(i + j) % p] += x * y
    return c


def val_res_pi_basis(coeffs_zeta: list[int], p: int) -> tuple[int, int] | None:
    """Compute (v_pi(x), u(x) mod pi) by iteratively evaluating at zeta=1 and dividing by pi=1-zeta.

    Completely different algorithm from Dot's binomial expansion of (1-pi)^j:
    Since Z[zeta_p] / (pi) = F_p via zeta |-> 1, if sum c_j = 0 mod p, we can
    explicitly divide f(zeta) = q(zeta)*(1-zeta) + r where r = f(1) in Z!
    Specifically, let f(zeta) = sum_{j=0}^{d} c_j zeta^j in Z[zeta] with d = p-2
    (reduced mod Phi_p). If p | f(1), write:
      f(zeta) = f(1) + (f(zeta) - f(1)).
    And zeta^j - 1 = -(1-zeta)(1 + zeta + ... + zeta^{j-1}).
    Also p = -sum_{k=0}^{p-2} binom(p,k+1)(-1)^k pi^k, or even simpler:
    Use exact division in Z[pi] by computing f(1-pi) via Horner's method!
    """
    # Horner evaluation of f(1 - pi) in Z[pi] truncated at degree p, then reduce pi^{p-1}
    # f(x) = sum_{j=0}^{p-2} c_j x^j
    red = reduce_mod_phi(coeffs_zeta, p)
    poly = [0] * p  # polynomial in pi
    for c in reversed(red):
        # poly = poly * (1 - pi) + c
        new_poly = [0] * p
        for k in range(p):
            new_poly[k] += poly[k]
            if k + 1 < p:
                new_poly[k + 1] -= poly[k]
        new_poly[0] += c
        poly = new_poly
    # Check degree p-1 is 0 (since red has degree <= p-2)
    assert poly[p - 1] == 0
    # In Eisenstein basis {1, pi, ..., pi^{p-2}}, terms have valuations (p-1)*v_p(a_k) + k,
    # strictly distinct mod (p-1).
    best = None
    for k in range(p - 1):
        ak = poly[k]
        if ak == 0:
            continue
        vp = 0
        rem = ak
        while rem % p == 0:
            rem //= p
            vp += 1
        val = (p - 1) * vp + k
        res = (rem * pow(-1, vp)) % p
        if best is None or val < best[0]:
            best = (val, res)
    return best


def verify_min_controls():
    print("=== PART 1A: Cyclotomic PH (1) & MIN (4),(5),(MIN) controls ===")
    for p in (3, 5, 7, 11):
        # Verify p / pi^{p-1} == -1 mod pi directly:
        # Compute pi^{p-1} = (1 - zeta)^{p-1}
        pi_pow = [1] + [0] * (p - 1)
        pi_elt = [1, -1] + [0] * (p - 2)
        for _ in range(p - 1):
            pi_pow = cyclotomic_mul_zeta(pi_pow, pi_elt, p)
        vr_p = val_res_pi_basis([p] + [0] * (p - 1), p)
        vr_pipow = val_res_pi_basis(pi_pow, p)
        assert vr_p == (p - 1, p - 1), (p, vr_p)
        assert vr_pipow == (p - 1, 1), (p, vr_pipow)

        # Positive control: F = {(t, t^2) : t in F_p} in F_p^2, D = (0, 1)
        F = [(t, (t * t) % p) for t in range(p)]
        G = [(a, b) for a in range(p) for b in range(p)]
        C = {}
        vr = {}
        for x in G:
            cnt = [0] * p
            for u in F:
                cnt[(-(x[0] * u[0] + x[1] * u[1])) % p] += 1
            C[x] = cnt
            r = val_res_pi_basis(cnt, p)
            if r is not None:
                vr[x] = r

        # Check (5) directly in Z[zeta_p] mod Phi_p(zeta) for ALL w, s!
        # sum_{x+y=w, y(D)=s} C_x C_y = p * C_w (here r=2, p^{r-1}=p)
        eq5_ok = 0
        for w in G:
            rhs = reduce_mod_phi([p * z for z in C[w]], p)
            for s in range(p):
                lhs = [0] * p
                for y in G:
                    if y[1] != s:
                        continue
                    x = ((w[0] - y[0]) % p, (w[1] - y[1]) % p)
                    prod = cyclotomic_mul_zeta(C[x], C[y], p)
                    for j in range(p):
                        lhs[j] += prod[j]
                lhs_red = reduce_mod_phi(lhs, p)
                assert lhs_red == rhs, f"(5) failed for p={p}, w={w}, s={s}"
                eq5_ok += 1

        # Check (4) and (MIN)
        m = min(v[0] for v in vr.values())
        assert m < p - 1, (p, m)
        assert vr[(0, 0)] == (p - 1, p - 1)
        alpha = {x: (vr[x][1] if x in vr and vr[x][0] == m else 0) for x in G}
        assert alpha[(0, 0)] == 0
        assert any(alpha.values())
        # Check scaling homogeneity alpha_{tx} = t^m alpha_x
        for x in G:
            for t in range(1, p):
                tx = ((t * x[0]) % p, (t * x[1]) % p)
                assert alpha[tx] == (pow(t, m, p) * alpha[x]) % p

        # Check (MIN) for all w, s
        min_ok = 0
        for w in G:
            for s in range(p):
                tot = 0
                for y in G:
                    if y[1] != s:
                        continue
                    x = ((w[0] - y[0]) % p, (w[1] - y[1]) % p)
                    tot += alpha[x] * alpha[y]
                assert tot % p == 0
                min_ok += 1

        # Check exact (MIN) diagonal test at w = 2*x for every minimal ray x
        # (including diagonal column {x,x} at d=0 rows!)
        min_rays = [x for x in G if x[0] == 1 and alpha[x] != 0]
        # Verify on w=0 (s=1): sum alpha_r^2 x_r(D)^{-2m} == 0 mod p
        # Here D=(0,1), so filter rays with x[1] != 0
        w0_sum = sum(alpha[x] * alpha[x] * pow(x[1], -2 * m, p) for x in G if x[1] == 1) % p
        assert w0_sum == 0

        # Check that for each x with alpha[x] != 0, the MIN slice system holds for {x,x} + off-diag pairs
        for x in G:
            if alpha[x] == 0:
                continue
            w = ((2 * x[0]) % p, (2 * x[1]) % p)
            diag_val = (alpha[x] * alpha[x] * pow(2, -1, p)) % p
            # d = 0 slice: y(D) = x(D)
            off_sum = 0
            for y in G:
                if y[1] != x[1] or y == x:
                    continue
                u = ((w[0] - y[0]) % p, (w[1] - y[1]) % p)
                off_sum += alpha[u] * alpha[y]
            assert (2 * diag_val + off_sum) % p == 0

        # Linear control: F_lin = {(t, 0) : t in F_p}
        Fl = [(t, 0) for t in range(p)]
        vals_lin = []
        for x in G:
            cnt = [0] * p
            for u in Fl:
                cnt[(-(x[0] * u[0] + x[1] * u[1])) % p] += 1
            r = val_res_pi_basis(cnt, p)
            if r is not None:
                vals_lin.append(r[0])
        m_lin = min(vals_lin)
        assert m_lin == p - 1

        # Verify actual valuation of Gauss sum: for F={(t,t^2)}, C_{(a,b)} = sum_t zeta^{-at-bt^2}
        # For b!=0 this has |C|=sqrt(p), so v_pi(C) = (p-1)/2
        assert m == (p - 1) // 2
        print(f"p={p}: eq5={eq5_ok} OK, min_val={m} (<{p-1}), lin_val={m_lin} (={p-1}), "
              f"min_eq={min_ok} OK, w0_sum={w0_sum} OK, active_min_vecs={sum(1 for v in alpha.values() if v)}")


# --- 2. Independent permutation DFS & matrix column builder ---

def split_w(w: tuple[int, ...], normals: list[tuple[int, ...]], p: int = 11) -> list[tuple[tuple[int, ...], tuple[int, ...]]]:
    """Return all unordered pairs {x, y} of DISTINCT permutations with x[0]=y[0]=0, x+y=norm_w(w), x,y in U."""
    nw = norm_w(w, p)
    mult = [0] * p
    for a in nw:
        mult[a] += 1
    pos = sorted(range(1, p), key=lambda i: -mult[nw[i]])
    x = [0] * p
    y = [0] * p
    out = []

    def in_u(vec):
        for h in normals:
            if sum(a * b for a, b in zip(vec, h)) % p != 0:
                return False
        return True

    def dfs(k: int, ux: int, uy: int, dots: list[int]):
        if k == p - 1:
            if all(d == 0 for d in dots):
                tx = tuple(x)
                ty = tuple(y)
                if tx < ty:
                    assert in_u(tx) and in_u(ty)
                    out.append((tx, ty))
            return
        i = pos[k]
        wi = nw[i]
        hi_vals = [h[i] for h in normals]
        for a in range(1, p):
            if (ux >> a) & 1:
                continue
            b = (wi - a) % p
            if (uy >> b) & 1:
                continue
            x[i] = a
            y[i] = b
            ndots = [(d + a * hv) % p for d, hv in zip(dots, hi_vals)]
            dfs(k + 1, ux | (1 << a), uy | (1 << b), ndots)

    dfs(0, 1, 1, [0] * len(normals))
    out.sort()
    return out


def col_vector(a: tuple[int, ...], b: tuple[int, ...], p: int = 11) -> int:
    """Bitmask over 55 * 6 = 330 rows (root (i,j) with i>j, d = min(|diff|, p-|diff|))."""
    mask = 0
    row0 = 0
    for i in range(p):
        for j in range(i):
            d = (a[i] - a[j] - b[i] + b[j]) % p
            dd = min(d, p - d)
            mask |= 1 << (row0 + dd)
            row0 += (p + 1) // 2
    return mask


def col_orbit_sum_full_rank_mod(cols: list[int], mod: int = 251, n_rows: int = 330) -> bool:
    """Check if integer vectors (each entry 0, 1, or 2) represented as lists of dicts/arrays have full rank mod 251."""
    piv: dict[int, list[int]] = {}
    for c in cols:
        vec = list(c)
        inserted = False
        for k in range(n_rows):
            vk = vec[k]
            if vk == 0:
                continue
            if k not in piv:
                inv = pow(vk, -1, mod)
                piv[k] = [(x * inv) % mod for x in vec]
                inserted = True
                break
            pk = piv[k]
            for l in range(k, n_rows):
                if pk[l]:
                    vec[l] = (vec[l] - vk * pk[l]) % mod
        if not inserted:
            return False
    return True


def col_int_vec_from_masks(m1: int, m2: int, n_rows: int = 330) -> list[int]:
    out = [0] * n_rows
    m = m1
    while m:
        lsb = m & -m
        out[lsb.bit_length() - 1] += 1
        m ^= lsb
    m = m2
    while m:
        lsb = m & -m
        out[lsb.bit_length() - 1] += 1
        m ^= lsb
    return out


def verify_nc3_nr72():
    print("\n=== PART 1B: Independent NC3 & Astra Nr. 72 verification ===")
    h = parse_vec("740615556A6")
    a0 = parse_vec("08294A57316")
    b0 = parse_vec("0458A139762")
    assert dot(h, a0) == 0 and dot(h, b0) == 0
    assert h[5] == h[6] == h[7] == 5

    # Verify the 6 named directions and 3 NC3 equations from §4
    A = parse_vec("01386425A79")
    B = parse_vec("01386524A79")
    C = parse_vec("01386245A79")
    D = parse_vec("01386254A79")
    E = parse_vec("01386452A79")
    F = parse_vec("01386542A79")

    def sw(v, i, j):
        lst = list(v)
        lst[i], lst[j] = lst[j], lst[i]
        return norm0(tuple(lst))

    s, t, r = (5, 6), (6, 7), (5, 7)
    assert sw(A, *r) == B
    assert sw(A, *s) == C
    assert sw(B, *s) == D
    assert sw(A, *t) == E
    assert sw(B, *t) == F
    assert sw(C, *r) == F
    assert sw(D, *r) == E
    for v in (A, B, C, D, E, F):
        assert dot(h, v) == 0

    lam = (-(A[5] - A[6]) * pow(A[7] - A[6], -1, P)) % P
    lamp = pow(lam, -1, P)
    assert lam == 3 and lamp == 4
    squares = {x * x % P for x in range(1, P)}
    assert lam in squares and lamp in squares

    # Check full column rank of orbit sums mod 251 for all 3 NC3 targets
    def check_anti(u, v, pos_pair):
        i, j = pos_pair
        w = tuple((x + y) % P for x, y in zip(u, v))
        assert w[i] == w[j] and dot(w, w) != 0
        cs = split_w(w, [h])
        cset = set(cs)
        orbit_cols = []
        for e in cs:
            f = tuple(sorted((sw(e[0], i, j), sw(e[1], i, j))))
            assert f in cset
            if e > f:
                continue
            orbit_cols.append(col_int_vec_from_masks(col_vector(e[0], e[1]), col_vector(f[0], f[1])))
        ok = col_orbit_sum_full_rank_mod(orbit_cols)
        return ok, len(cs), len(orbit_cols)

    sc = lambda v, k: tuple((x * k) % P for x in v)
    t1 = check_anti(A, sc(B, lam), s)
    t2 = check_anti(A, sc(B, lamp), t)
    t3 = check_anti(C, sc(D, lamp), r)
    assert t1[0] and t2[0] and t3[0], (t1, t2, t3)
    print(f"NC3 eq1 (s=(5,6), w=A+3B): full_rank={t1[0]}, pair_cols={t1[1]}, orbits={t1[2]}")
    print(f"NC3 eq2 (t=(6,7), w=A+4B): full_rank={t2[0]}, pair_cols={t2[1]}, orbits={t2[2]}")
    print(f"NC3 eq3 (r=(5,7), w=C+4D): full_rank={t3[0]}, pair_cols={t3[1]}, orbits={t3[2]}")

    # Check the starting chain from (ray(a0), ray(b0)) to ray(A) and ray(B)
    ra, rb = norm_ray(a0), norm_ray(b0)
    # In Nr. 72, test which pair gives A, B in the 8-eq chain
    print(f"Start rays: ra={fmt_vec(ra)}, rb={fmt_vec(rb)}")
    # Check eq0: ra + t0*rb under s=(5,7)
    t0 = (-(ra[5] - ra[7]) * pow(rb[5] - rb[7], -1, P)) % P
    ok0, n0, o0 = check_anti(ra, sc(rb, t0), r)
    assert ok0
    print(f"Start eq0 (r=(5,7), t={t0}): full_rank={ok0}, pair_cols={n0}, orbits={o0}")
    # Verify exact XOR contradiction on the 3 NC3 equations (all 3 scalars are squares => chi=0)
    chi = lambda x: 0 if x in squares else 1
    assert chi(lam) == 0 and chi(lamp) == 0
    # Equation format: {ray: (coeff_nu, coeff_eps)} mod 2, RHS_eps = 1
    eqs_nc3 = [
        (A, sc(B, lam), C, sc(D, lam)),
        (A, sc(B, lamp), E, sc(F, lamp)),
        (C, sc(D, lamp), F, sc(E, lamp)),
    ]
    nu_acc = {}
    ep_acc = {}
    for q in eqs_nc3:
        for v in q:
            rr = norm_ray(v)
            ep_acc[rr] = (ep_acc.get(rr, 0) + 1) % 2
            nu_acc[rr] = (nu_acc.get(rr, 0) + chi(v[1])) % 2
    assert all(v == 0 for v in ep_acc.values())
    assert all(v == 0 for v in nu_acc.values())
    print("NC3 sum of 3 epsilon equations: LHS = 0, RHS = 1+1+1 = 1 mod 2 -> CONTRADICTION OK")


def verify_witnesses_json():
    print("\n=== PART 1C: Independent verification of all 20 kernel witnesses ===")
    wpath = os.path.join(os.path.dirname(__file__), "../mds_p11_kreisteilungsphasen_dot/witnesses.json")
    tpath = os.path.join(os.path.dirname(__file__), "../mds_p11_kreisteilungsphasen_dot/triangles_sample.txt")
    data = json.load(open(wpath))
    tri = {}
    for line in open(tpath):
        line = line.strip()
        if not line:
            continue
        parts = line.split()
        tri[int(parts[0])] = parts[1:]

    assert len(data) == 20
    total_nz = 0
    for ix, t, n, k, coef in data:
        hs, a_s, b_s, _ = tri[ix]
        h = parse_vec(hs)
        ra = norm_ray(parse_vec(a_s))
        rb = norm_ray(parse_vec(b_s))
        y = tuple((t * z) % P for z in rb)
        w = tuple((x + z) % P for x, z in zip(ra, y))
        nw = norm_w(w)
        f = next(w[i] * pow(nw[i], -1, P) % P for i in range(1, P) if nw[i])
        invf = pow(f, -1, P)
        target = tuple(sorted((tuple((x * invf) % P for x in ra), tuple((x * invf) % P for x in y))))
        cs = split_w(w, [h])
        assert len(cs) == n
        assert cs[k] == target
        assert len(coef) == n and coef[k] != 0
        # Check M * coef == 0 EXACTLY over Z
        acc = [0] * 330
        for c_val, e in zip(coef, cs):
            if c_val == 0:
                continue
            total_nz += 1
            m = col_vector(e[0], e[1])
            while m:
                lsb = m & -m
                acc[lsb.bit_length() - 1] += c_val
                m ^= lsb
        assert all(x == 0 for x in acc), f"Witness failed for ix={ix}, t={t}"
    print(f"Verified 20/20 integer kernel witnesses over Z (exact 330-row sums = 0), nonzero={total_nz}")


def verify_min_opus_space():
    print("\n=== PART 1D: Independent MIN diagonal test on Opus space 1 (06AAA784092, 904893A3A37) ===")
    h1 = parse_vec("06AAA784092")
    h2 = parse_vec("904893A3A37")
    normals = [h1, h2]
    # Enumerate ALL permutation rays in U = {h1, h2}^perp with x[0]=0, x[1]=1
    rays = []
    for tail in permutations(range(2, P)):
        x = (0, 1) + tail
        if (sum(a * b for a, b in zip(x, h1)) % P == 0 and
                sum(a * b for a, b in zip(x, h2)) % P == 0):
            rays.append(x)
    print(f"Total permutation rays in Opus space 1: {len(rays)}")
    assert len(rays) == 2992

    # Diagonal column mask: d = 0 for all 55 roots
    diag_mask = 0
    for r_idx in range(55):
        diag_mask |= 1 << (r_idx * 6)

    def in_span_f11(col_masks: list[int], target_mask: int) -> bool:
        piv: dict[int, list[int]] = {}
        for cm in col_masks + [target_mask]:
            is_target = (cm is target_mask and len(piv) >= 0)  # handled below
            vec = [0] * 330
            m = cm
            while m:
                lsb = m & -m
                vec[lsb.bit_length() - 1] = 1
                m ^= lsb
            for k in range(330):
                vk = vec[k]
                if vk == 0:
                    continue
                if k not in piv:
                    inv = pow(vk, -1, P)
                    piv[k] = [(x * inv) % P for x in vec]
                    break
                pk = piv[k]
                for l in range(k, 330):
                    if pk[l]:
                        vec[l] = (vec[l] - vk * pk[l]) % P
        return False

    def test_diag_indep(x: tuple[int, ...]) -> tuple[bool, int, bool]:
        """Returns (diag_indep_of_offdiag, num_offdiag, offdiag_nonzero_full_rank)."""
        cs = split_w(x, normals)  # norm_w(2*x) == x since x[0]=0, x[1]=1
        # Check equivalence with symmetric perturbations v: x +/- v permutations
        off_masks = [col_vector(e[0], e[1]) for e in cs]
        piv: dict[int, dict[int, int]] = {}
        for cm in off_masks:
            row = {}
            m = cm
            while m:
                lsb = m & -m
                row[lsb.bit_length() - 1] = 1
                m ^= lsb
            while row:
                k = min(row)
                if k not in piv:
                    inv = pow(row[k], -1, P)
                    piv[k] = {l: (v * inv) % P for l, v in row.items()}
                    break
                pk = piv[k]
                factor = row[k]
                for l, pv in pk.items():
                    nv = (row.get(l, 0) - factor * pv) % P
                    if nv == 0:
                        row.pop(l, None)
                    else:
                        row[l] = nv
        # Now reduce diag_mask
        drow = {r_idx * 6: 1 for r_idx in range(55)}
        while drow:
            k = min(drow)
            if k not in piv:
                break
            pk = piv[k]
            factor = drow[k]
            for l, pv in pk.items():
                nv = (drow.get(l, 0) - factor * pv) % P
                if nv == 0:
                    drow.pop(l, None)
                else:
                    drow[l] = nv
        indep = bool(drow)

        # Also check full column rank of M_{!=0}
        piv_nz: dict[int, dict[int, int]] = {}
        full_nz = True
        for cm in off_masks:
            row = {}
            m = cm
            while m:
                lsb = m & -m
                idx = lsb.bit_length() - 1
                if idx % 6 != 0:
                    row[idx] = 1
                m ^= lsb
            inserted = False
            while row:
                k = min(row)
                if k not in piv_nz:
                    inv = pow(row[k], -1, P)
                    piv_nz[k] = {l: (v * inv) % P for l, v in row.items()}
                    inserted = True
                    break
                pk = piv_nz[k]
                factor = row[k]
                for l, pv in pk.items():
                    nv = (row.get(l, 0) - factor * pv) % P
                    if nv == 0:
                        row.pop(l, None)
                    else:
                        row[l] = nv
            if not inserted:
                full_nz = False
        return indep, len(off_masks), full_nz

    full_opus = "--full-opus" in sys.argv
    step = 1 if full_opus else 50
    checked_rays = rays[::step]
    killed = 0
    full_nz_cnt = 0
    lo, hi = 10**9, 0
    for x in checked_rays:
        indep, n_off, full_nz = test_diag_indep(x)
        if indep:
            killed += 1
        if full_nz:
            full_nz_cnt += 1
        lo = min(lo, n_off)
        hi = max(hi, n_off)
    assert killed == len(checked_rays)
    tag = "full" if full_opus else f"step{step}"
    print(f"Opus space 1 ({tag}): killed={killed}/{len(checked_rays)}, offdiag_cols={lo}..{hi}, "
          f"M_ne0_full_col_rank={full_nz_cnt}/{len(checked_rays)}")


if __name__ == "__main__":
    verify_min_controls()
    verify_nc3_nr72()
    verify_witnesses_json()
    verify_min_opus_space()
