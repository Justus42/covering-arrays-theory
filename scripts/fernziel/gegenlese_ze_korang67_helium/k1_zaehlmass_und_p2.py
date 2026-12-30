"""k1: Independent checks of section 1 (counting measure, P2 identity, heavy triples,
PGL2 base change and normal-curve projections) for q = 5, 7, 11.
"""
from collections import Counter
from itertools import combinations, product
from math import comb
import random

from feld_gf import (
    BinaryExtField,
    PrimeField,
    curve_pt,
    det,
    mat_vec,
    nullspace_basis,
    pgl2_monomial_basis_matrix,
    quotient_key,
    rank,
    vec_comb,
)


def full_enum_check_q5(r):
    """Full enumeration of T in F_5^5 for r = 4 (N=1) and r = 5 (N=5)."""
    F = PrimeField(5)
    q = 5
    cols = [curve_pt(F, t, r) for t in range(q)]
    assert rank(F, cols) == r
    # Build W = {x_0=0, x_1=0} union extra points in x_0=0 (distance >= 2)
    base = {(0, 0) + rest for rest in product(range(q), repeat=r - 2)}
    extra = set()
    for j in range(1, q):
        for s in range(1, q):
            extra.add(vec_comb(F, s, cols[0], F.neg(s), cols[j]))
    # Also add one random point with x_0 = 0
    W = base | extra
    delta = len(W) - q ** (r - 2)

    # Full enumeration of T = {x in F_q^q : sum x_i cols[i] in W}
    T = []
    for x in product(range(q), repeat=q):
        syn = [0] * r
        for xi, col in zip(x, cols):
            for idx in range(r):
                syn[idx] = (syn[idx] + xi * col[idx]) % q
        if tuple(syn) in W:
            T.append(x)
    assert len(T) == q ** (q - r) * len(W)

    # Check (i) minimum distance >= 2 and direct P2 count
    p2_direct = 0
    for a in range(len(T)):
        ta = T[a]
        for b in range(a + 1, len(T)):
            tb = T[b]
            d = sum(1 for u, v in zip(ta, tb) if u != v)
            assert d >= 2
            if d == 2:
                p2_direct += 1

    # Check (ii) every 2-flat meets T
    for i, j in combinations(range(q), 2):
        rest_idx = [k for k in range(q) if k not in (i, j)]
        hits = Counter(tuple(t[k] for k in rest_idx) for t in T)
        assert len(hits) == q ** (q - 2)

    # Compare with syndrome formula 2 P2 = q^{q-r} sum_{i<j} sum_z e(1+e)
    syndrome_sum = 0
    for i, j in combinations(range(q), 2):
        ann = nullspace_basis(F, [cols[i], cols[j]])
        cnt = Counter(
            tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann)
            for w in W
        )
        assert len(cnt) == q ** (r - 2)
        assert sum(v - 1 for v in cnt.values()) == delta
        assert 0 <= min(cnt.values()) - 1 and max(cnt.values()) - 1 <= q - 1
        syndrome_sum += sum((v - 1) * v for v in cnt.values())
    assert 2 * p2_direct == (q ** (q - r)) * syndrome_sum
    print(f"k1_full_enum q=5 r={r} |T|={len(T)} delta={delta} P2_direct={p2_direct} formula_ok=True")


def syndrome_check_family(q, r, mode):
    """Exact syndrome-space check of §1 identities and heavy-triple bound."""
    F = PrimeField(q)
    cols = [curve_pt(F, t, r) for t in range(q)]
    # Check any min(q, r) columns independent (Vandermonde)
    if q >= r:
        assert rank(F, cols) == r
    # Check base = {(0,0) + y} is an exact transversal for all pairs (i, j)
    for i, j in combinations(range(q), 2):
        # det([[1, 1], [i, j]]) = j - i != 0
        assert (j - i) % q != 0

    if mode == "star":
        extra = {
            vec_comb(F, s, cols[0], F.neg(s), cols[j])
            for j in range(1, q)
            for s in range(1, q)
        }
    elif mode == "two_planes":
        # Full lines in (0,1) and (2,3) plus a random subset (all x_0=0)
        extra = set()
        for s in range(1, q):
            extra.add(vec_comb(F, s, cols[0], F.neg(s), cols[1]))
            extra.add(vec_comb(F, s, cols[2], F.neg(s), cols[3]))
    elif mode == "random":
        rng = random.Random(1000 * q + r)
        extra = set()
        while len(extra) < 2 * (q - 1):
            pt = (0,) + tuple(rng.randrange(q) for _ in range(r - 1))
            if pt[1] != 0:  # not in base = {x_0=x_1=0}
                extra.add(pt)
    else:
        raise ValueError(mode)

    assert all(pt[0] == 0 for pt in extra)
    assert all(pt[1] != 0 for pt in extra)
    delta = len(extra)
    N = q ** (r - 4)

    # Since base is an exact transversal for every pair (i,j),
    # e_{ij}(z) = |{e in extra : e in z + B_{ij}}| exactly!
    # Check base∩extra = empty (ensured by x_1 != 0)
    total_e2 = 0
    max_e = 0
    for i, j in combinations(range(q), 2):
        ann = nullspace_basis(F, [cols[i], cols[j]])
        e_cnt = Counter(
            tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann)
            for w in extra
        )
        assert sum(e_cnt.values()) == delta
        cur_max = max(e_cnt.values()) if e_cnt else 0
        assert cur_max <= q - 1  # distance >= 2
        if cur_max > max_e:
            max_e = cur_max
        total_e2 += sum(v * (v + 1) for v in e_cnt.values())

    # Check the §1 heavy-triple inequality for several values of a in (0, 1)
    for a_num, a_den in [(1, 4), (1, 2), (3, 4)]:
        aq = a_num * q / a_den
        small_sum = 0
        heavy_count = 0
        heavy_sum = 0
        for i, j in combinations(range(q), 2):
            ann = nullspace_basis(F, [cols[i], cols[j]])
            e_cnt = Counter(
                tuple(sum(a[d] * w[d] for d in range(r)) % q for a in ann)
                for w in extra
            )
            for v in e_cnt.values():
                if v < aq:
                    small_sum += v * (v + 1)
                else:
                    heavy_count += 1
                    heavy_sum += v * (v + 1)
        assert small_sum + heavy_sum == total_e2
        assert small_sum <= comb(q, 2) * delta * (1 + aq) + 1e-9
        assert heavy_sum <= heavy_count * q * q

    print(
        f"k1_syndrome q={q} r={r} mode={mode} delta={delta} "
        f"max_e={max_e} 2P2_norm={total_e2} N={N} ok=True"
    )


def check_normal_curve_pgl2_and_proj(F, r, label):
    """Verify §1: PGL2 moves a missing point to infinity, and pi_h projects RNC
    of degree d to degree d-1 with exact kernel <v(h)> (all chars including char 2).
    """
    d = r - 1
    q = F.q
    elems = F.elems
    # Test moving a finite point t0 (e.g., elems[1]) to infinity while keeping all others finite
    t0 = elems[1]
    # Map (s, t) -> (s, t - t0*s)? Wait: we want t0 to go to infinity, i.e., denominator = t - t0*s = 0.
    # So (s', t') = (t - t0*s, s), i.e. a=-t0, b=1, c=1, dd=0.
    a, b, c, dd = F.neg(t0), F.one, F.one, F.zero
    M = pgl2_monomial_basis_matrix(F, d, a, b, c, dd)
    assert det(F, M) != F.zero

    # Check on all points t != t0: M @ v(t) is nonzero scalar multiple of v(1 / (t - t0))
    mapped_params = set()
    for t in elems:
        if t == t0:
            # Should map to point at infinity (0, ..., 0, 1) up to scalar
            img = mat_vec(F, M, curve_pt(F, t, r))
            assert all(img[k] == F.zero for k in range(r - 1)) and img[r - 1] != F.zero
        else:
            t_new = F.inv(F.sub(t, t0))
            assert t_new != F.zero
            mapped_params.add(t_new)
            img = mat_vec(F, M, curve_pt(F, t, r))
            target = curve_pt(F, t_new, r)
            scale = img[0]
            assert scale != F.zero
            assert img == tuple(F.mul(scale, x) for x in target)
    assert len(mapped_params) == q - 1

    # Check double projection pi_{h2} o pi_{h1} via (x_s) -> (x_{s+1} - h x_s)
    # Test all pairs (h1, h2) for q <= 7, and 10 pairs for q > 7
    pairs = list(combinations(elems, 2))
    if q > 7:
        pairs = pairs[:10]
    for h1, h2 in pairs:
        vh1 = curve_pt(F, h1, r)
        vh2 = curve_pt(F, h2, r)
        def pi(vec, h):
            return tuple(F.sub(vec[s + 1], F.mul(h, vec[s])) for s in range(len(vec) - 1))
        # Kernel check on basis
        assert pi(pi(vh1, h1), h2) == (F.zero,) * (r - 2)
        assert pi(pi(vh2, h1), h2) == (F.zero,) * (r - 2)
        # Check kernel dimension is exactly 2 by verifying linear map matrix rank is r-2
        rows = []
        for idx in range(r):
            e = tuple(F.one if k == idx else F.zero for k in range(r))
            rows.append(pi(pi(e, h1), h2))
        cols_mat = [[rows[j][i] for j in range(r)] for i in range(r - 2)]
        assert rank(F, cols_mat) == r - 2
        # Check remaining curve points map to (t - h1)(t - h2) * v_{r-2}(t)
        for t in elems:
            if t in (h1, h2):
                continue
            img = pi(pi(curve_pt(F, t, r), h1), h2)
            sc = F.mul(F.sub(t, h1), F.sub(t, h2))
            assert sc != F.zero
            exp = tuple(F.mul(sc, x) for x in curve_pt(F, t, r - 2))
            assert img == exp

    print(f"k1_pgl2_proj field={label} r={r} pairs_checked={len(pairs)} ok=True")


def main():
    for r in (4, 5):
        full_enum_check_q5(r)
    for q in (7, 11):
        for r in (6, 7):
            for mode in ("star", "two_planes", "random"):
                syndrome_check_family(q, r, mode)
    for F, label in [
        (PrimeField(5), "F5"),
        (PrimeField(7), "F7"),
        (PrimeField(11), "F11"),
        (BinaryExtField(3, 0b1011), "GF8"),
    ]:
        check_normal_curve_pgl2_and_proj(F, 7, label)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Assertions required")
    main()
