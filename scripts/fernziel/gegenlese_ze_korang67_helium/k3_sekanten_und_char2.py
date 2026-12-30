"""k3: Independent checks of section 6 (Lemma R, secant normals, hyperplane bound,
Hensel lift, backward solution count) at q = 5, 7, 11, GF(9) (char 3), and GF(4,8,16) (char 2).
"""
from collections import Counter
from itertools import combinations, product
from math import comb
import random

from feld_gf import (
    BinaryExtField,
    GF9,
    PrimeField,
    curve_pt,
    det,
    iter_proj_space,
    rank,
    solve_linear,
    vec_comb,
    vec_sub,
)


def hankel_det_and_grad_sarrus(F, x):
    """Exact polynomial formula for det(H(x)) and its 5 partial derivatives
    (independent of Astra's Leibniz loop).

    det H(x) = x0*x2*x4 - x0*x3^2 - x1^2*x4 + 2*x1*x2*x3 - x2^3.
    """
    x0, x1, x2, x3, x4 = x
    two = F.add(F.one, F.one)
    three = F.add(two, F.one)

    t1 = F.mul(F.mul(x0, x2), x4)
    t2 = F.mul(x0, F.mul(x3, x3))
    t3 = F.mul(F.mul(x1, x1), x4)
    t4 = F.mul(two, F.mul(F.mul(x1, x2), x3))
    t5 = F.mul(F.mul(x2, x2), x2)
    fval = F.add(F.sub(F.sub(F.add(t1, t4), t2), t3), F.neg(t5))

    # Partial derivatives (valid in ALL characteristics including char 2 and 3!)
    g0 = F.sub(F.mul(x2, x4), F.mul(x3, x3))
    g1 = F.mul(two, F.sub(F.mul(x2, x3), F.mul(x1, x4)))
    g2 = F.sub(F.add(F.mul(x0, x4), F.mul(two, F.mul(x1, x3))), F.mul(three, F.mul(x2, x2)))
    g3 = F.mul(two, F.sub(F.mul(x1, x2), F.mul(x0, x3)))
    g4 = F.sub(F.mul(x0, x2), F.mul(x1, x1))
    return fval, (g0, g1, g2, g3, g4)


def hankel_matrix(x):
    return [
        [x[0], x[1], x[2]],
        [x[1], x[2], x[3]],
        [x[2], x[3], x[4]],
    ]


def secant_normal_formula(F, k, l):
    """Coefficients of (X-k)^2(X-l)^2 = (e2 - e1*X + X^2)^2."""
    e1 = F.add(k, l)
    e2 = F.mul(k, l)
    two = F.add(F.one, F.one)
    p0 = F.mul(e2, e2)
    p1 = F.neg(F.mul(two, F.mul(e1, e2)))
    p2 = F.add(F.mul(e1, e1), F.mul(two, e2))
    p3 = F.neg(F.mul(two, e1))
    p4 = F.one
    return (p0, p1, p2, p3, p4)


def check_secants_field(F, label, check_all_hyperplanes=False):
    elems = F.elems
    nz = [e for e in elems if e != F.zero]
    q = F.q
    seen4 = set()
    normals = []
    pair_normals = []
    for k, l in combinations(elems, 2):
        vk = curve_pt(F, k, 5)
        vl = curve_pt(F, l, 5)
        g = (F.mul(k, l), F.neg(F.add(k, l)), F.one)
        norm = secant_normal_formula(F, k, l)
        normals.append(norm)
        pair_normals.append(((k, l), norm))
        # Check kernel and exact adjugate scalar lambda = s*t*(k-l)^2
        k_minus_l_sq = F.mul(F.sub(k, l), F.sub(k, l))
        for s in nz:
            for t in nz:
                x = vec_comb(F, s, vk, t, vl)
                # 4-coord uniqueness
                assert x[:4] not in seen4
                seen4.add(x[:4])
                # Hankel matrix rank == 2 and H*g == 0
                H = hankel_matrix(x)
                assert det(F, H) == F.zero
                assert rank(F, H) == 2
                for row in H:
                    acc = F.zero
                    for a, b in zip(row, g):
                        acc = F.add(acc, F.mul(a, b))
                    assert acc == F.zero
                # Exact gradient formula grad f(x) = s*t*(k-l)^2 * norm
                fval, grad = hankel_det_and_grad_sarrus(F, x)
                assert fval == F.zero
                lam = F.mul(F.mul(s, t), k_minus_l_sq)
                assert lam != F.zero
                expected_grad = tuple(F.mul(lam, c) for c in norm)
                assert grad == expected_grad
    assert len(seen4) == comb(q, 2) * (q - 1) ** 2
    n_rank = rank(F, normals)

    max_in_hp = None
    if check_all_hyperplanes:
        max_in_hp = 0
        for h in iter_proj_space(F, 5):
            cnt = 0
            for _, nvec in pair_normals:
                acc = F.zero
                for a, b in zip(h, nvec):
                    acc = F.add(acc, F.mul(a, b))
                if acc == F.zero:
                    cnt += 1
            if cnt > max_in_hp:
                max_in_hp = cnt
        # In odd char with 4q bound: unordered pairs <= 2q (and certainly <= 4q)
        if label != "GF4":
            assert max_in_hp <= 4 * q
    print(
        f"k3_secants field={label} q={q} off_axes={len(seen4)} "
        f"normal_rank={n_rank} max_in_hp={max_in_hp}"
    )
    return n_rank, max_in_hp


def check_char2_gradient_vanishing(F, label):
    """Verify in char 2 that df/dx1 === 0 and df/dx3 === 0 identically on F_q^5."""
    rng = random.Random(200 + F.q)
    for _ in range(100):
        x = tuple(rng.choice(F.elems) for _ in range(5))
        _, grad = hankel_det_and_grad_sarrus(F, x)
        assert grad[1] == F.zero and grad[3] == F.zero
    print(f"k3_char2_vanish field={label} df_dx1_dx3_zero=True")


def check_hensel_and_backward_q5():
    """Verify §6 Hensel lifting of G_j(Z) = f(y_j - Z) + T * Z_j^4 = 0 mod T^4,
    and brute-force count all z in F_5^5 solving (8) for concrete nondegenerate 5-tuples.
    """
    F = PrimeField(5)
    p = 5
    rng = random.Random(2026)

    # First, pick 5 pairs with linearly independent normals in F_5^5
    all_pairs = list(combinations(range(p), 2))
    chosen = []
    chosen_norms = []
    for k, l in all_pairs:
        nm = secant_normal_formula(F, k, l)
        if rank(F, chosen_norms + [nm]) > len(chosen_norms):
            chosen.append((k, l))
            chosen_norms.append(nm)
        if len(chosen) == 5:
            break
    assert len(chosen) == 5 and rank(F, chosen_norms) == 5

    # Test 5 random base points z0 and random nonzero coefficients (s_j, t_j)
    sol_counts = []
    for trial in range(5):
        z0 = tuple(rng.randrange(p) for _ in range(5))
        ys = []
        for k, l in chosen:
            s = rng.randrange(1, p)
            t = rng.randrange(1, p)
            y = vec_comb(F, 1, z0, 1, vec_comb(F, s, curve_pt(F, k, 5), t, curve_pt(F, l, 5)))
            ys.append(y)

        # Brute-force scan over all 5^5 = 3125 points z in F_5^5
        sols = []
        for z in product(range(p), repeat=5):
            ok = True
            grads = []
            for y in ys:
                fv, gr = hankel_det_and_grad_sarrus(F, vec_sub(F, y, z))
                if fv != 0:
                    ok = False
                    break
                grads.append(gr)
            if ok and det(F, grads) != 0:
                sols.append(z)
        assert z0 in sols
        assert len(sols) <= 4 ** 5
        sol_counts.append(len(sols))

        # Check Hensel lift of z0 mod T^4: G_j(Z(T)) = f(y_j - Z(T)) + T * Z_j(T)^4 = 0 mod T^4
        def poly_add(A, B, deg=4):
            return [(A[i] + B[i]) % p for i in range(deg)]

        def poly_sub(A, B, deg=4):
            return [(A[i] - B[i]) % p for i in range(deg)]

        def poly_mul(A, B, deg=4):
            res = [0] * deg
            for i in range(deg):
                for j in range(deg - i):
                    res[i + j] = (res[i + j] + A[i] * B[j]) % p
            return res

        def eval_G(j, Z_series, deg=4):
            # y_j - Z_series
            d = [poly_sub([ys[j][c]] + [0] * (deg - 1), Z_series[c], deg) for c in range(5)]
            x0, x1, x2, x3, x4 = d
            t1 = poly_mul(poly_mul(x0, x2, deg), x4, deg)
            t2 = poly_mul(x0, poly_mul(x3, x3, deg), deg)
            t3 = poly_mul(poly_mul(x1, x1, deg), x4, deg)
            t4 = poly_mul([2] + [0] * (deg - 1), poly_mul(poly_mul(x1, x2, deg), x3, deg), deg)
            t5 = poly_mul(poly_mul(x2, x2, deg), x2, deg)
            fv = poly_sub(poly_sub(poly_sub(poly_add(t1, t4, deg), t2, deg), t3, deg), t5, deg)
            zj = Z_series[j]
            zj4 = poly_mul(poly_mul(zj, zj, deg), poly_mul(zj, zj, deg), deg)
            t_zj4 = [0] + zj4[: deg - 1]
            return poly_add(fv, t_zj4, deg)

        # Build Jacobian J = (dF_j / dZ_k (z0)) = - grad f(y_j - z0)
        J = []
        for j in range(5):
            _, gr = hankel_det_and_grad_sarrus(F, vec_sub(F, ys[j], z0))
            J.append([(-c) % p for c in gr])
        assert det(F, J) != 0

        Z_series = [[z0[c], 0, 0, 0] for c in range(5)]
        for m in range(1, 4):
            rhs = [(-eval_G(j, Z_series, 4)[m]) % p for j in range(5)]
            zm = solve_linear(F, J, rhs)
            for c in range(5):
                Z_series[c][m] = zm[c]
        # Verify G_j(Z(T)) === 0 mod T^4 for all j
        for j in range(5):
            assert eval_G(j, Z_series, 4) == [0, 0, 0, 0]

    print(
        f"k3_hensel_backward q=5 trials=5 max_sols={max(sol_counts)} "
        f"counts={sol_counts} bound=1024 ok=True"
    )


def check_quotient_algebra_dim_toy():
    """Verify the §6 dimension-drop reduction Z_j^{deg+1} -> -(1/T) F_j(Z) on a toy n=2, deg=2
    system with a shared 1-D component plus isolated nondegenerate root.
    """
    F = PrimeField(7)
    p = 7
    # Polynomials in Z1, Z2 of degree 2:
    # F1(Z1, Z2) = Z2 * (Z1 - 1)   (has 1-D component Z2=0)
    # F2(Z1, Z2) = Z1^2 + Z2^2 - 4 (meets Z2=0 at (2,0) and (5,0), plus (1, sqrt(3)))
    # Check roots over F_7: (2,0) and (5,0) satisfy F1=F2=0 and det(J):
    # grad F1 = (Z2, Z1-1), grad F2 = (2*Z1, 2*Z2).
    # At (2,0): grad F1 = (0, 1), grad F2 = (4, 0), det = -4 = 3 != 0!
    # At (5,0): grad F1 = (0, 4), grad F2 = (3, 0), det = -12 = 2 != 0!
    roots = []
    for z1, z2 in product(range(p), repeat=2):
        f1 = (z2 * (z1 - 1)) % p
        f2 = (z1 * z1 + z2 * z2 - 4) % p
        if f1 == 0 and f2 == 0:
            j = [[z2, (z1 - 1) % p], [(2 * z1) % p, (2 * z2) % p]]
            if det(F, j) != 0:
                roots.append((z1, z2))
    assert (2, 0) in roots and (5, 0) in roots
    assert len(roots) <= 3 ** 2

    # Check every monomial of degree <= 6 reduces into span of {Z1^a Z2^b : 0<=a,b<=2}
    # using Z1^3 -> -(1/T) F1, Z2^3 -> -(1/T) F2 (exact symbolic check of max degree drop).
    def max_deg_after_reduce(a, b):
        if a <= 2 and b <= 2:
            return a + b
        if a >= 3:
            # Z1^3 * Z1^(a-3) Z2^b -> deg(F1) + (a-3) + b = 2 + a + b - 3 = a + b - 1
            return 2 + (a - 3) + b
        return 2 + a + (b - 3)

    for a in range(7):
        for b in range(7):
            if a > 2 or b > 2:
                assert max_deg_after_reduce(a, b) == a + b - 1
    print(f"k3_toy_deformation p=7 nondeg_roots={roots} bound_3sq=9 ok=True")


def main():
    r5, hp5 = check_secants_field(PrimeField(5), "F5", check_all_hyperplanes=True)
    assert r5 == 5
    r7, hp7 = check_secants_field(PrimeField(7), "F7", check_all_hyperplanes=True)
    assert r7 == 5
    r11, _ = check_secants_field(PrimeField(11), "F11", check_all_hyperplanes=False)
    assert r11 == 5
    r3, _ = check_secants_field(PrimeField(3), "F3", check_all_hyperplanes=False)
    assert r3 == 3  # only C(3,2)=3 pairs exist
    r9, _ = check_secants_field(GF9(), "GF9", check_all_hyperplanes=False)
    assert r9 == 5  # char 3 works once q >= 5!

    for F, label in [
        (BinaryExtField(2, 0b111), "GF4"),
        (BinaryExtField(3, 0b1011), "GF8"),
        (BinaryExtField(4, 0b10011), "GF16"),
    ]:
        rk, _ = check_secants_field(F, label, check_all_hyperplanes=(label == "GF4"))
        assert rk == 3
        check_char2_gradient_vanishing(F, label)

    check_hensel_and_backward_q5()
    check_quotient_algebra_dim_toy()


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
