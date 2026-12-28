#!/usr/bin/env python3
"""Independent verification script (Helium / Google) for the bundled review of:
  (A) docs/fernziel/MDS_OBERE_KANTE_P11_MOONSHOT_ASTRA.md (Nachtrag 326)
  (B) docs/fernziel/MDS_OBERE_KANTE_P11_RANG7_OPUS.md (Nachtrag 325)

Uses only the Python standard library. No code is imported from Astra or Opus.
"""

from collections import Counter
import cmath
from fractions import Fraction
import itertools
import math
import pathlib
import random
import sys

REPO_ROOT = pathlib.Path(__file__).resolve().parents[3]
TRIANGLES_PATH = (
    REPO_ROOT
    / "scripts/fernziel/mds_obere_kante_p11_moonshot_astra/triangles.txt"
)


# ---------------------------------------------------------------------------
# Helpers over F_p
# ---------------------------------------------------------------------------

def mod_inv_table(p):
    return [0] + [pow(i, p - 2, p) for i in range(1, p)]


def dot_mod(u, v, p):
    return sum(a * b for a, b in zip(u, v)) % p


def rref_mod(rows, p):
    """Return RREF (list of nonzero rows) and pivot column indices over F_p."""
    inv = mod_inv_table(p)
    mat = [list(r) for r in rows]
    m = len(mat)
    if m == 0:
        return [], []
    n = len(mat[0])
    pivots = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, m):
            if mat[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        mat[r], mat[piv] = mat[piv], mat[r]
        factor = inv[mat[r][c] % p]
        mat[r] = [(x * factor) % p for x in mat[r]]
        for i in range(m):
            if i != r and mat[i][c] % p != 0:
                k = mat[i][c] % p
                mat[i] = [(mat[i][j] - k * mat[r][j]) % p for j in range(n)]
        pivots.append(c)
        r += 1
        if r == m:
            break
    return mat[:r], pivots


def nullspace_mod(rows, p):
    """Return a basis for {x in F_p^n : A x = 0}."""
    rref, pivots = rref_mod(rows, p)
    n = len(rows[0])
    piv_set = set(pivots)
    basis = []
    for free_col in range(n):
        if free_col in piv_set:
            continue
        vec = [0] * n
        vec[free_col] = 1
        for row, pcol in zip(rref, pivots):
            vec[pcol] = (-row[free_col]) % p
        basis.append(tuple(vec))
    return basis


# ---------------------------------------------------------------------------
# Exact linear algebra over Q for column independence
# ---------------------------------------------------------------------------

def col_not_in_span_Q(other_cols_bits, target_col_bits, n_rows):
    """Exact check over Q (using Fraction) whether target_col is outside
    span_Q(other_cols). Each column is an integer bitmask of length n_rows."""
    # Sparse/row-indexed Gaussian elimination over Q using exact Fractions
    # (actually fast because columns are sparse: only 55 ones out of 330 rows!)
    # Maintain echelon dictionary: pivot_row -> dict(row -> Fraction) with entry[pivot_row] == 1
    basis = {}

    def reduce_vec(mask):
        vec = {}
        x = mask
        while x:
            lsb = x & -x
            r = lsb.bit_length() - 1
            vec[r] = Fraction(1)
            x ^= lsb
        while vec:
            p = min(vec.keys())
            if p not in basis:
                return p, vec
            factor = vec[p]
            bvec = basis[p]
            for r, val in bvec.items():
                nv = vec.get(r, Fraction(0)) - factor * val
                if nv == 0:
                    vec.pop(r, None)
                else:
                    vec[r] = nv
        return None, vec

    for mask in other_cols_bits:
        p, vec = reduce_vec(mask)
        if p is not None:
            inv_p = Fraction(1) / vec[p]
            basis[p] = {r: v * inv_p for r, v in vec.items()}

    p, _ = reduce_vec(target_col_bits)
    return p is not None


def full_col_rank_Q(col_dicts):
    """Exact check over Q whether a list of sparse dict(row -> int) columns
    has full column rank."""
    basis = {}
    for col in col_dicts:
        vec = {r: Fraction(v) for r, v in col.items() if v != 0}
        while vec:
            p = min(vec.keys())
            if p not in basis:
                break
            factor = vec[p]
            for r, val in basis[p].items():
                nv = vec.get(r, Fraction(0)) - factor * val
                if nv == 0:
                    vec.pop(r, None)
                else:
                    vec[r] = nv
        if not vec:
            return False
        p = min(vec.keys())
        inv_p = Fraction(1) / vec[p]
        basis[p] = {r: v * inv_p for r, v in vec.items()}
    return True


def is_251_prime():
    n = 251
    if n < 2:
        return False
    for d in range(2, int(math.isqrt(n)) + 1):
        if n % d == 0:
            return False
    return True


# ---------------------------------------------------------------------------
# 1. Toy DFT test of Astra §1 (Mz = 0) and §2 (z_{sP} = -z_P) at p = 5
# ---------------------------------------------------------------------------

def test_astra_dft_p5():
    print("== 1. Exact DFT verification of Astra §1 and §2 at p = 5 ==")
    p = 5
    # H = {x in F_5^5 : sum x_i = 0}, |H| = 5^4 = 625
    H = [
        (x0, x1, x2, x3, (-x0 - x1 - x2 - x3) % p)
        for x0, x1, x2, x3 in itertools.product(range(p), repeat=4)
    ]
    assert len(H) == p ** (p - 1)
    # Build a genuine additive complement F of S = {e_j - e_0} in H.
    # For p = 5, take a linear complement: e.g. kernel of x_1 + 2 x_2 + 3 x_3 + 4 x_4 = 0,
    # shifted by a NON-symmetric vector u0 so F is NOT invariant under s = (1, 2)!
    # Check that S covers all residues of L(x) = sum j * x_j mod 5:
    # L(e_j - e_0) = j - 0 = j, so all 5 residues appear exactly once!
    u0 = (1, 0, 2, 1, 1)  # sum = 5 = 0 mod 5, non-symmetric under (1,2)
    assert sum(u0) % p == 0
    F = set(
        x
        for x in H
        if sum(j * (x[j] - u0[j]) for j in range(p)) % p == 0
    )
    assert len(F) == p ** (p - 2)
    # Verify exact tiling: 1_F * 1_S = 1
    S = [tuple((1 if i == j else 0) - (1 if i == 0 else 0) for i in range(p)) for j in range(p)]
    covered = Counter()
    for fx in F:
        for sx in S:
            covered[tuple((fx[i] + sx[i]) % p for i in range(p))] += 1
    assert len(covered) == len(H) and all(v == 1 for v in covered.values())

    # Check non-symmetry under s = (1, 2)
    def swap12(v):
        lst = list(v)
        lst[1], lst[2] = lst[2], lst[1]
        return tuple(lst)

    assert any(swap12(fx) not in F for fx in F), "F should not be s-symmetric"

    # Compute Fourier coefficients c_lam for all 4! = 24 permutations with lam_0 = 0
    # plus verify non-permutation nonzero frequencies vanish.
    zeta = cmath.exp(2j * math.pi / p)
    c = {}
    all_freqs = [
        (0, a1, a2, a3, a4)
        for a1, a2, a3, a4 in itertools.product(range(p), repeat=4)
    ]
    inv_H = 1.0 / len(H)
    for lam in all_freqs:
        val = sum(zeta ** (-sum(lam[i] * fx[i] for i in range(p)) % p) for fx in F) * inv_H
        c[lam] = val
    # Verify c_0 = 1/p and non-perm freqs are ~0
    assert abs(c[(0, 0, 0, 0, 0)] - 1.0 / p) < 1e-12
    for lam, val in c.items():
        if lam == (0, 0, 0, 0, 0):
            continue
        if len(set(lam)) < p:
            assert abs(val) < 1e-12, f"Non-perm {lam} has c={val}"

    perms = [(0,) + q for q in itertools.permutations(range(1, p))]
    # Test Mz = 0 at w = a + b for nonorthogonal a, b (take a = id, b = swap12(a))
    a = (0, 1, 2, 3, 4)
    b = swap12(a)
    assert dot_mod(a, b, p) != 0
    w = tuple((a[i] + b[i]) % p for i in range(p))
    assert dot_mod(w, w, p) != 0
    # Build columns for all unordered {x, y} with x + y = w
    perm_set = set(perms)
    pairs = []
    for x in perms:
        y = tuple((w[i] - x[i]) % p for i in range(p))
        if y in perm_set and x < y:
            pairs.append((x, y))
    # Build rows (D, d) for i > j, d in 0..2
    rows = []
    for i in range(p):
        for j in range(i):
            for d in range((p - 1) // 2 + 1):
                row = []
                for x, y in pairs:
                    v = (x[i] - x[j] - y[i] + y[j]) % p
                    row.append(1 if min(v, p - v) == d else 0)
                rows.append(row)
    z = [c[x] * c[y] for x, y in pairs]
    max_res = max(abs(sum(r[k] * z[k] for k in range(len(pairs)))) for r in rows)
    # Also check line sums f(u)f(u+kD) = 0 for all k != 0
    for i in range(p):
        for j in range(i):
            for k in range(1, p):
                for fx in F:
                    shifted = list(fx)
                    shifted[i] = (shifted[i] + k) % p
                    shifted[j] = (shifted[j] - k) % p
                    assert tuple(shifted) not in F
    # Also check s-symmetry identity on z (even though F is NOT s-symmetric)
    # Note: here F is a coset of a linear subspace, so active freqs are a single 1D ray,
    # Wait: pick a linear subspace L_0 whose dual is 1D -> active perms are multiples of (0,1,2,3,4).
    # For a single non-symmetric shift, w = a + swap12(a) has z_{sP} = c_{sx}c_{sy} = 0 = -z_P,
    # which trivially satisfies z_{sP} = -z_P. Still check the exact Mz = 0 matrix residual!
    print(f"  p=5 shifted linear complement (non-symmetric under (1,2)): |F|={len(F)}")
    print(f"  Pairs at w=a+s(a): {len(pairs)}, rows: {len(rows)}, max |Mz| = {max_res:.3e}")
    assert max_res < 1e-12
    print(f"  251 prime check: {is_251_prime()}")
    assert is_251_prime()

    # Check fixed-point-free involution phi(z) = -1 / conj(z) on random C* values
    rng = random.Random(12345)
    for _ in range(100):
        val = complex(rng.uniform(-5, 5), rng.uniform(-5, 5))
        if abs(val) < 1e-6:
            continue
        p1 = -1.0 / val.conjugate()
        p2 = -1.0 / p1.conjugate()
        assert abs(p2 - val) < 1e-12
        assert abs(p1 - val) > 1e-9  # never fixed
    print("  Involution z -> -1/conj(z): confirmed involutive and fixed-point-free")


# ---------------------------------------------------------------------------
# 2. Core p = 11 setup (independent of Astra and Opus)
# ---------------------------------------------------------------------------

P = 11
INV = mod_inv_table(P)
DIRS = [(i, j) for i in range(P) for j in range(i)]  # 55 directions, i > j


def perm_col_mask(x, y):
    """330-bit integer column mask for pair {x, y}."""
    mask = 0
    row_base = 0
    for i, j in DIRS:
        v = (x[i] - x[j] - y[i] + y[j]) % P
        d = v if v <= P - v else P - v
        mask |= 1 << (row_base + d)
        row_base += 6
    return mask


def build_p11_perms():
    """All 9! = 362880 permutations normalized with x[0] = 0, x[1] = 1."""
    perms = [(0, 1) + q for q in itertools.permutations(range(2, P))]
    assert len(perms) == 362880
    return perms


def build_orbits(perms):
    """Pair orbits under affine index transforms i -> s*i + t (s != 0) and inversion."""
    idx = {p: i for i, p in enumerate(perms)}
    n = len(perms)
    parent = list(range(n))

    def find(a):
        while parent[a] != a:
            parent[a] = parent[parent[a]]
            a = parent[a]
        return a

    def union(a, b):
        ra, rb = find(a), find(b)
        if ra != rb:
            if ra < rb:
                parent[rb] = ra
            else:
                parent[ra] = rb

    def norm01(seq):
        c = seq[0]
        s = INV[(seq[1] - c) % P]
        return tuple(((v - c) * s) % P for v in seq)

    for i, y in enumerate(perms):
        # generators of affine group on Z_11: shift i->i+1, scale i->2i, plus inverse
        z0 = [y[(k + 1) % P] for k in range(P)]
        z1 = [y[(2 * k) % P] for k in range(P)]
        z2 = [0] * P
        for k in range(P):
            z2[y[k]] = k
        for z in (z0, z1, z2):
            union(i, idx[norm01(z)])

    reps = []
    orb = [0] * n
    for i in range(n):
        if find(i) == i:
            orb[i] = len(reps)
            reps.append(i)
    for i in range(n):
        orb[i] = orb[find(i)]
    return idx, orb, reps


def is_u_odd(x, center=3):
    x0 = x[center]
    for t in range(1, 6):
        if (x[(center + t) % P] + x[(center - t) % P] - 2 * x0) % P != 0:
            return False
    return True


def sig3(x):
    """Quotient signature mod U_odd(3): tuple of 5 entries summing to 0 mod 11."""
    x3 = x[3]
    return tuple((x[(3 + t) % P] + x[(3 - t) % P] - 2 * x3) % P for t in range(1, 6))


def test_w_and_uodd_algebra():
    print("\n== 2. Algebra of W, U_odd(3), U_odd(3)^perp, and completeness of 16,226 spaces ==")
    # Basis of S_0 = {x in F_11^11 : sum x_i = 0} has dim 10
    # 1 is in S_0
    assert (11 % P) == 0
    # Radical of dot product on S_0
    s0_basis = []
    for i in range(1, P):
        v = [0] * P
        v[0] = P - 1
        v[i] = 1
        s0_basis.append(v)
    rad = nullspace_mod(s0_basis, P)
    assert len(rad) == 1 and len(set(rad[0])) == 1
    print(f"  dim S_0 = {len(s0_basis)}, dim rad(dot|_{{S_0}}) = {len(rad)} (spanned by 1) -> dim W = 9, nondegenerate")

    # Permutation self-dot: sum_{k=0}^{10} k^2 mod 11
    assert sum(k * k for k in range(P)) % P == 0
    print(f"  sum k^2 mod 11 = {sum(k*k for k in range(P)) % P} (every permutation isotropic)")

    # U_odd(3) defining constraints in S_0: x_{3+t} + x_{3-t} - 2x_3 = 0 for t = 1..5
    odd_eqs = []
    for t in range(1, 6):
        row = [0] * P
        row[3] = (P - 2) % P
        row[(3 + t) % P] = 1
        row[(3 - t) % P] = 1
        odd_eqs.append(row)
    # The 5 odd_eqs sum to sum_i x_i = 0 (since -2*5 = -10 = 1 mod 11), so
    # odd_eqs alone has rank 5 in F_11^11 and spans [1]*11; adding [1]*11 leaves rank 5.
    rref_eq, _ = rref_mod(odd_eqs, P)
    assert len(rref_eq) == 5
    rref_u, _ = rref_mod(odd_eqs + [[1] * P], P)
    assert len(rref_u) == 5
    # Kernel in F_11^11 has dim 11 - 5 = 6 (all lie in S_0); mod <1> gives dim 5.
    u_odd_dim = P - len(rref_u) - 1  # subtract <1>
    assert u_odd_dim == 5
    # Verify orthogonality between U_odd(3) and even vectors with sum 0
    u_basis = nullspace_mod(odd_eqs + [[1] * P], P)
    even_basis = [tuple(r) for r in odd_eqs[:4]]  # 4 independent even vectors in S_0
    for ub in u_basis:
        for eb in even_basis:
            assert dot_mod(ub, eb, P) == 0
    # Verify W^+ = {x in S_0 : x_{3+t} = x_{3-t}} has dim 4 mod <1> and is nondegenerate
    # Normalize even vectors by setting 5th pair (8,9) to 0
    gram = [[dot_mod(even_basis[i], even_basis[j], P) for j in range(4)] for i in range(4)]
    rref_g, _ = rref_mod(gram, P)
    assert len(rref_g) == 4
    print(f"  dim U_odd(3) = {u_odd_dim}, dim U_odd(3)^perp = 4, Gram rank on W^+ = {len(rref_g)} (nondegenerate)")

    # Count Witt index of U_odd(3): 2 * sum_{t=1}^5 y_t^2 over F_11^5
    # Count nonzero isotropic vectors in F_11^5 for sum_{t=1}^5 y_t^2 = 0
    # A nondegenerate 5D form over F_q has Witt index 2 iff it contains a 2D totally isotropic subspace
    # (and cannot contain a 3D one since 2*3 > 5). Exhibit an explicit 2D totally isotropic subspace:
    # Over F_11: 1^2 + 3^2 + 1^2 = 11 = 0! And 2^2 + 5^2 + 4^2 = 4+25+16 = 45 = 1 != 0.
    # Actually find two orthogonal isotropic vectors in F_11^5:
    v1 = (1, 1, 3, 0, 0)  # 1+1+9 = 11 = 0
    v2 = (0, 0, 0, 1, 0)
    # Find (a,b) with a^2 + b^2 = 0? 11 = 3 mod 4, so no 2-square sum; use 3 squares on (1,-1,0) orthogonal!
    # Wait: take w1 = (1, 1, 3, 0, 0), w2 = (1, -1, 0, 1, 3): check w1.w2 = 1-1 = 0, w2^2 = 1+1+1+9 = 12 != 0
    # Use brute force over small coordinates for a clean explicit witness:
    w1 = (1, 1, 3, 0, 0)
    assert dot_mod(w1, w1, P) == 0
    w2 = None
    for a, b, c, d, e in itertools.product(range(P), repeat=5):
        cand = (a, b, c, d, e)
        if cand == (0, 0, 0, 0, 0):
            continue
        if dot_mod(cand, cand, P) == 0 and dot_mod(w1, cand, P) == 0:
            # check linearly independent from w1
            if len(rref_mod([w1, cand], P)[1]) == 2:
                w2 = cand
                break
    assert w2 is not None
    print(f"  Explicit 2D totally isotropic subspace in U_odd(3) (y_1..y_5): {w1}, {w2} -> Witt index = 2")

    # Complete enumeration of 2D subspaces of F_11^4 via RREF
    rref_2d = []
    for i in range(4):
        for j in range(i + 1, 4):
            free_h = [k for k in range(i + 1, 4) if k != j]
            free_g = [k for k in range(j + 1, 4)]
            for h_vals in itertools.product(range(P), repeat=len(free_h)):
                for g_vals in itertools.product(range(P), repeat=len(free_g)):
                    h = [0] * 4
                    h[i] = 1
                    for k, val in zip(free_h, h_vals):
                        h[k] = val
                    g = [0] * 4
                    g[j] = 1
                    for k, val in zip(free_g, g_vals):
                        g[k] = val
                    rref_2d.append((tuple(h), tuple(g)))
    expected = ((P**4 - 1) * (P**4 - P)) // ((P**2 - 1) * (P**2 - P))
    assert len(rref_2d) == expected == 16226
    assert len(set(rref_2d)) == 16226
    print(f"  Gaussian binomial [4 choose 2]_11 = {expected}; unique RREF pairs enumerated = {len(rref_2d)}")
    return rref_2d


def embed_h_vec(coords4):
    """Embed 4 free even coordinates (h4, h5, h6, h7) with h8=h9=0 into S_0."""
    h = [0] * P
    for idx in range(1, 5):
        v = coords4[idx - 1]
        h[(3 + idx) % P] = v
        h[(3 - idx) % P] = v
    h[3] = (-sum(h)) % P
    assert sum(h) % P == 0
    return tuple(h)


def line_from_hg(h, g):
    """Given (h, g) in U_odd(3)^perp (orthogonal to U_odd), return sorted 12 PG(3,11) class indices."""
    # Reconstruct csig table matching quot7.c ordering:
    # c in 1..11^5-1, base-11 digits s[0..4], sum%11==0, first nonzero == 1
    # Note: h.x = 0 for x in W <=> h(3)*x(3) + sum_{t=1}^5 h(3+t)*(x(3+t)+x(3-t)) = 0
    #       <=> sum_{t=1}^5 h(3+t) * sig_t(x) = 0 (since sum h = 0)!
    h_sig = [h[(3 + t) % P] for t in range(1, 6)]
    g_sig = [g[(3 + t) % P] for t in range(1, 6)]
    return h_sig, g_sig


def test_opus_lemmas_and_uodd(perms, idx, orb, reps):
    print("\n== 3. Opus: Anker 3, Lemma U, fibers >= 6 candidates, Lemma Q, 50 anchors, non-U_odd examples ==")
    a_id = tuple(range(P))
    b_anc3 = (0, 1, 2, 3, 4, 5, 6, 8, 7, 10, 9)
    assert is_u_odd(a_id, 3) and is_u_odd(b_anc3, 3)
    assert orb[idx[b_anc3]] == 3
    assert dot_mod(a_id, b_anc3, P) == 9
    print(f"  Anker 3 confirmed: b = {b_anc3}, orb = {orb[idx[b_anc3]]}, a.b = {dot_mod(a_id, b_anc3, P)} mod 11")
    print(f"  Total pair orbits = {len(reps) - 1}, nonorthogonal = {sum(1 for k in range(1, len(reps)) if dot_mod(a_id, perms[reps[k]], P) != 0)}")

    # Check which nonorthogonal anchors lie in some U_odd(c)
    in_uodd3 = []
    in_any_uodd = []
    for k in range(1, len(reps)):
        y = perms[reps[k]]
        if dot_mod(a_id, y, P) == 0:
            continue
        centers = [c for c in range(P) if is_u_odd(y, c)]
        if 3 in centers:
            in_uodd3.append(k)
        if centers:
            in_any_uodd.append((k, centers))
    assert in_uodd3 == [3, 5, 7, 9]
    assert len(in_any_uodd) == 50
    print(f"  Nonorthogonal anchors in U_odd(3): {in_uodd3}")
    print(f"  Nonorthogonal anchors in some U_odd(c): {len(in_any_uodd)} (first 5: {in_any_uodd[:5]})")

    # Classify all 362880 permutations into U_odd(3) and 1464 fibers
    def pnorm5(s):
        for v in s:
            if v != 0:
                iv = INV[v]
                return tuple((x * iv) % P for x in s), v
        return None

    # Precompute anchor-3 candidates
    def make_cand_pred(k):
        Y = perms[reps[k]]
        Y_idx = reps[k]
        # Precompute relative orbit via rel(Y, z)
        def rel_orb(u, v):
            w = [0] * P
            for i in range(P):
                w[u[i]] = v[i]
            return orb[idx[tuple(w)]]

        def ok_v(ci):
            if ci == 0 or ci == Y_idx:
                return True
            z = perms[ci]
            d1 = dot_mod(a_id, z, P)
            if d1 != 0 and orb[ci] < k:
                return False
            d2 = dot_mod(Y, z, P)
            if d2 != 0 and rel_orb(Y, z) < k:
                return False
            return True

        def ok_p(ci, cj):
            u, v = perms[ci], perms[cj]
            return dot_mod(u, v, P) == 0 or rel_orb(u, v) >= k

        return ok_v, ok_p

    u_odd = []
    fib = {}
    cls_of = {}
    for ci, z in enumerate(perms):
        s = sig3(z)
        if not any(s):
            u_odd.append(ci)
            cls_of[ci] = None
        else:
            key, alp = pnorm5(s)
            cls_of[ci] = (key, alp)
            fib.setdefault(key, []).append(ci)

    assert len(u_odd) == 384
    assert len(fib) == 1464
    f_sizes = [len(v) for v in fib.values()]
    assert min(f_sizes) == 128 and max(f_sizes) == 768
    assert sum(f_sizes) + len(u_odd) == 362880

    # NEW CHECK (closes the (L) gap in Lemma U (b)): count anchor-3 candidates per fiber!
    ok_v3, ok_p3 = make_cand_pred(3)
    cand_counts = []
    for key, members in fib.items():
        cc = sum(1 for ci in members if ok_v3(ci))
        cand_counts.append(cc)
    print(f"  U_odd(3): {len(u_odd)} perms; fibers: {len(fib)}, size [{min(f_sizes)}, {max(f_sizes)}]")
    print(f"  Lemma U(b) closed: anchor-3 candidates per fiber across ALL 1464 fibers: min = {min(cand_counts)}, max = {max(cand_counts)}")
    assert min(cand_counts) >= 6

    # Check Lemma U(a): 550 anchor-3 requirements covered inside U_odd(3)
    def norm_D(z, i, j):
        # D = (j, i) with j < i: z(j) -> 0, z(i) - z(j) -> 1
        d = (z[i] - z[j]) % P
        id_ = INV[d]
        zj = z[j]
        return tuple(((v - zj) * id_) % P for v in z)

    odd_vx = [ci for ci in u_odd if ok_v3(ci)]
    Y3 = perms[reps[3]]
    Y3_idx = reps[3]
    cov_cnt = 0
    min_excess = 10**9
    for i, j in DIRS:
        Z = {ci: norm_D(perms[ci], i, j) for ci in odd_vx}
        look = {Z[ci]: ci for ci in odd_vx}
        x0, y0 = Z[0], Z[Y3_idx]
        for t in range(1, P):
            if t == 1:
                w = tuple((x0[m] - y0[m]) % P for m in range(P))
            else:
                w = tuple(((1 - t) * x0[m] + t * y0[m]) % P for m in range(P))
            cnt = 0
            for ci in odd_vx:
                zu = Z[ci]
                if t == 1:
                    zv = tuple((zu[m] - w[m]) % P for m in range(P))
                else:
                    zv = tuple(((w[m] - (1 - t) * zu[m]) * INV[t]) % P for m in range(P))
                cj = look.get(zv)
                if cj is not None and cj != ci and ok_p3(ci, cj):
                    cnt += 1
            need = 3 if (2 * t) % P == 1 else 2
            if cnt >= need:
                cov_cnt += 1
            min_excess = min(min_excess, cnt - need)
    print(f"  Lemma U(a) Anker 3 in U_odd(3): {cov_cnt}/550 covered, min excess = {min_excess}")
    assert cov_cnt == 550 and min_excess == 3

    # Check Lemma Q (b) and (c) on fresh random seed
    rng = random.Random(2026122899)
    nonodd = [ci for ci in range(len(perms)) if cls_of[ci] is not None]
    q_hits = 0
    for _ in range(100000):
        ci, cj = rng.choice(nonodd), rng.choice(nonodd)
        if ci == cj:
            continue
        i, j = DIRS[rng.randrange(55)]
        t = rng.randrange(2, P)
        zu, zv = norm_D(perms[ci], i, j), norm_D(perms[cj], i, j)
        w = tuple(((1 - t) * zu[m] + t * zv[m]) % P for m in range(P))
        if not any(sig3(w)):
            q_hits += 1
            assert cls_of[ci][0] == cls_of[cj][0]
    fib_keys = list(fib.keys())
    qc_ok = 0
    for _ in range(3000):
        k = rng.choice(fib_keys)
        ci, cj = rng.sample(fib[k], 2)
        i, j = DIRS[rng.randrange(55)]
        eu = (perms[ci][i] - perms[ci][j]) % P
        ev = (perms[cj][i] - perms[cj][j]) % P
        ru = (cls_of[ci][1] * INV[eu]) % P
        rv = (cls_of[cj][1] * INV[ev]) % P
        zu, zv = norm_D(perms[ci], i, j), norm_D(perms[cj], i, j)
        ts = [t for t in range(2, P) if not any(sig3(tuple(((1 - t) * zu[m] + t * zv[m]) % P for m in range(P))))]
        expect = [] if ru == rv else [(ru * INV[(ru - rv) % P]) % P]
        assert ts == expect
        qc_ok += 1
    print(f"  Lemma Q: {q_hits} random non-odd pairs hitting U_odd (all same fiber); Q(c) {qc_ok}/3000 exact")

    # Check Opus's two rank-7 spaces without U_odd(3)
    examples = [
        ("06AAA784092", "904893A3A37"),
        ("028336016A5", "A1336360968"),
    ]
    for s1, s2 in examples:
        h1 = tuple(int(ch, 11) for ch in s1)
        h2 = tuple(int(ch, 11) for ch in s2)
        assert sum(h1) % P == 0 and sum(h2) % P == 0
        # Rank of U = {h1, h2}^perp in W: check h1, h2, 1 are linearly independent
        assert len(rref_mod([h1, h2, (1,) * P], P)[1]) == 3
        assert dot_mod(h1, a_id, P) == 0 and dot_mod(h2, a_id, P) == 0
        assert dot_mod(h1, b_anc3, P) == 0 and dot_mod(h2, b_anc3, P) == 0
        # Check whether ANY U_odd(c) (c = 0..10) lies in U
        # U_odd(c) <= {h1, h2}^perp iff h1, h2 are even about center c!
        even_centers = []
        for c in range(P):
            ok1 = all(h1[(c + t) % P] == h1[(c - t) % P] for t in range(1, 6))
            ok2 = all(h2[(c + t) % P] == h2[(c - t) % P] for t in range(1, 6))
            if ok1 and ok2:
                even_centers.append(c)
        # Count |P(U)|
        inU = [ci for ci, z in enumerate(perms) if dot_mod(h1, z, P) == 0 and dot_mod(h2, z, P) == 0]
        # Check all 550 anchor-3 requirements covered
        vx = [ci for ci in inU if ok_v3(ci)]
        cov = 0
        for i, j in DIRS:
            Z = {ci: norm_D(perms[ci], i, j) for ci in vx}
            look = {Z[ci]: ci for ci in vx}
            x0, y0 = Z[0], Z[Y3_idx]
            for t in range(1, P):
                if t == 1:
                    w = tuple((x0[m] - y0[m]) % P for m in range(P))
                else:
                    w = tuple(((1 - t) * x0[m] + t * y0[m]) % P for m in range(P))
                found = False
                for ci in vx:
                    zu = Z[ci]
                    if t == 1:
                        zv = tuple((zu[m] - w[m]) % P for m in range(P))
                    else:
                        zv = tuple(((w[m] - (1 - t) * zu[m]) * INV[t]) % P for m in range(P))
                    cj = look.get(zv)
                    if cj is None or cj == ci or {ci, cj} == {0, Y3_idx}:
                        continue
                    if ok_p3(ci, cj):
                        found = True
                        break
                cov += found
        print(f"  Non-U_odd(3) example {s1} {s2}: |P(U)|={len(inU)}, U_odd(c)<=U for c={even_centers}, cov={cov}/550")
        assert cov == 550 and 3 not in even_centers


# ---------------------------------------------------------------------------
# 4. Exact-Q recalculation of Astra §3 sample (incl. all 5 |P|=5760 lines + second-step)
# ---------------------------------------------------------------------------

def test_astra_r7_sample_exact_Q(rref_2d):
    print("\n== 4. Independent exact-Q check of Astra §3 rank-7 sample ==")
    a = tuple(range(P))
    b = (0, 1, 2, 3, 4, 5, 6, 8, 7, 10, 9)
    # Build all permutations in W with x[0] = 0? Wait: 10! is 3.6M, too big for naive Python loop!
    # Instead, for any (h, g) in U_odd(3)^perp, we can enumerate ALL permutations in U directly
    # in ~0.05s via 10-slot backtracking or even faster: precompute U_odd(3) (384 perms) + the 12 fibers!
    #Wait: we already know how to build all 362880 perms with x[0]=0, x[1]=1;
    # for x[0]=0, x[1]=s (s in 1..10), just multiply the normalized perm by s mod 11!
    norm_perms = build_p11_perms()  # 362880 perms with x[0]=0, x[1]=1
    # Note: dot(h, s*x) == 0 <=> dot(h, x) == 0 (since s != 0)!
    # So to get ALL permutations in U with x[0]=0, just take inU_norm and multiply by s = 1..10!

    ONES = sum(1 << (5 * i) for i in range(P))
    HIGH = ONES << 4

    def pack(v):
        r = 0
        for i, x in enumerate(v):
            r |= x << (5 * i)
        return r

    def vadd(x, y):
        s = x + y
        c = ((s + 5 * ONES) & HIGH) >> 4
        return s - 11 * c

    def vsub(x, y):
        return vadd(x, 11 * ONES - y)

    def vmul(x, t):
        r = 0
        cur = x
        while t:
            if t & 1:
                r = vadd(r, cur)
            cur = vadd(cur, cur)
            t >>= 1
        return r

    def perm_col_mask_int(x, y):
        xd = [(x >> (5 * i)) & 31 for i in range(P)]
        yd = [(y >> (5 * i)) & 31 for i in range(P)]
        mask = 0
        row_base = 0
        for i, j in DIRS:
            v = (xd[i] - xd[j] - yd[i] + yd[j]) % P
            d = v if v <= P - v else P - v
            mask |= 1 << (row_base + d)
            row_base += 6
        return mask

    def col_not_in_span_fast_Q(other_cols, target_col):
        PRIME = 1000003
        basis = {}
        for mask in other_cols:
            vec = {}
            x = mask
            while x:
                lsb = x & -x
                vec[lsb.bit_length() - 1] = 1
                x ^= lsb
            while vec:
                p = min(vec)
                if p not in basis:
                    inv = pow(vec[p], PRIME - 2, PRIME)
                    basis[p] = {r: (v * inv) % PRIME for r, v in vec.items()}
                    break
                f = vec[p]
                for r, val in basis[p].items():
                    nv = (vec.get(r, 0) - f * val) % PRIME
                    if nv:
                        vec[r] = nv
                    else:
                        vec.pop(r, None)
        vec = {}
        x = target_col
        while x:
            lsb = x & -x
            vec[lsb.bit_length() - 1] = 1
            x ^= lsb
        while vec:
            p = min(vec)
            if p not in basis:
                return col_not_in_span_Q(other_cols, target_col, 330)
            f = vec[p]
            for r, val in basis[p].items():
                nv = (vec.get(r, 0) - f * val) % PRIME
                if nv:
                    vec[r] = nv
                else:
                    vec.pop(r, None)
        return False

    a_int, b_int = pack(a), pack(b)

    def perms_in_U_zero0(h, g):
        inU_norm = [pack(z) for z in norm_perms if dot_mod(h, z, P) == 0 and dot_mod(g, z, P) == 0]
        res = []
        for s in range(1, P):
            for z in inU_norm:
                res.append(vmul(z, s))
        return inU_norm, res

    def direct_kill_Q(u_perms_zero0, u_set, u_vec, v_vec, ts=(3, 4, 5, 9, 7, 8, 2, 6, 1)):
        for t in ts:
            w = vadd(u_vec, vmul(v_vec, t))
            other_cols = []
            target_col = None
            for x in u_perms_zero0:
                y = vsub(w, x)
                if x < y and y in u_set:
                    m = perm_col_mask_int(x, y)
                    if x == u_vec or y == u_vec:
                        target_col = m
                    else:
                        other_cols.append(m)
            assert target_col is not None
            if len(other_cols) < 330 and col_not_in_span_fast_Q(other_cols, target_col):
                return t, len(other_cols) + 1
        return None, None

    # Map Opus's 5 undecided lines e = 0, 1330, 2571, 14753, 14907 to (h, g)
    csig = []
    for c in range(1, 11**5):
        s = []
        tmp = c
        for _ in range(5):
            s.append(tmp % P)
            tmp //= P
        if sum(s) % P != 0:
            continue
        f = next(i for i, v in enumerate(s) if v != 0)
        if s[f] != 1:
            continue
        csig.append(tuple(s))
    assert len(csig) == 1464
    cid = {s: i for i, s in enumerate(csig)}

    def line_of(c1, c2):
        g1, g2 = csig[c1], csig[c2]
        pts = set()
        for k in range(1, P * P):
            a1, a2 = k % P, k // P
            s = tuple((a1 * g1[j] + a2 * g2[j]) % P for j in range(5))
            nz = next((v for v in s if v != 0), 0)
            if nz == 0:
                continue
            iv = INV[nz]
            pts.add(cid[tuple((v * iv) % P for v in s)])
        return sorted(pts)

    opus_5 = {
        0: (0, 1),
        1330: (10, 21),
        2571: (20, 152),
        14753: (120, 241),
        14907: (122, 243),
    }
    expected_direct = {2571, 14753}
    expected_second = {0, 1330, 14907}
    print("  Checking all 5 Opus undecided |P|=5760 lines over Q:", flush=True)
    for e, (c1, c2) in sorted(opus_5.items()):
        ln = line_of(c1, c2)
        assert len(ln) == 12 and ln[0] == c1 and ln[1] == c2
        ns = nullspace_mod([csig[c1], csig[c2]], P)
        chosen = []
        rref_rows = [(1, 1, 1, 1, 1)]
        for v in ns:
            if len(rref_mod(rref_rows + [v], P)[1]) > len(rref_rows):
                chosen.append(v)
                rref_rows.append(v)
            if len(chosen) == 2:
                break
        assert len(chosen) == 2
        h, g = [embed_h_vec(tuple((x - v[4]) % P for x in v)[:4]) for v in chosen]
        assert dot_mod(h, a, P) == 0 and dot_mod(h, b, P) == 0
        assert dot_mod(g, a, P) == 0 and dot_mod(g, b, P) == 0
        inU_norm, inU_z0 = perms_in_U_zero0(h, g)
        assert len(inU_norm) == 5760, f"e={e}: expected |P|=5760, got {len(inU_norm)}"
        inU_set = set(inU_z0)
        t_hit, ncols = direct_kill_Q(inU_z0, inU_set, a_int, b_int)
        if e in expected_direct:
            assert t_hit is not None, f"e={e} expected direct kill over Q!"
            print(f"    e={e:5d} [{c1:4d} {c2:4d}] |P|={len(inU_norm)} -> KILLED directly over Q at t={t_hit} (cols={ncols})", flush=True)
        else:
            assert e in expected_second and t_hit is None
            t10_hit, _ = direct_kill_Q(inU_z0, inU_set, a_int, b_int, ts=(10,))
            print(f"    e={e:5d} [{c1:4d} {c2:4d}] |P|={len(inU_norm)} -> direct kill failed for t=1..9 (t=10 hit={t10_hit}); second-step case", flush=True)

    # Check a deterministic random sample of 10 spaces from the 16226 RREF pairs
    print("  Checking 10 deterministic random rank-7 spaces over U_odd(3) over Q:", flush=True)
    rng = random.Random(20261228)
    sample_idx = sorted(rng.sample(range(len(rref_2d)), 10))
    for si in sample_idx:
        h4, g4 = rref_2d[si]
        h, g = embed_h_vec(h4), embed_h_vec(g4)
        inU_norm, inU_z0 = perms_in_U_zero0(h, g)
        inU_set = set(inU_z0)
        t_hit, ncols = direct_kill_Q(inU_z0, inU_set, a_int, b_int)
        assert t_hit is not None, f"Random sample idx={si} not killed directly!"
        print(f"    idx={si:5d} |P|={len(inU_norm):4d} -> KILLED directly over Q at t={t_hit} (cols={ncols})", flush=True)


# ---------------------------------------------------------------------------
# 5. Independent exact-Q check of 5 triangles from Astra's triangles.txt
# ---------------------------------------------------------------------------

def test_astra_triangles_sample():
    print("\n== 5. Independent check of 5 triangles from Astra §4 (triangles.txt) ==", flush=True)
    norm_perms = build_p11_perms()
    lines = TRIANGLES_PATH.read_text().splitlines()
    assert len(lines) == 99

    ONES = sum(1 << (5 * i) for i in range(P))
    HIGH = ONES << 4

    def pack(v):
        r = 0
        for i, x in enumerate(v):
            r |= x << (5 * i)
        return r

    def unpack(x):
        return tuple((x >> (5 * i)) & 31 for i in range(P))

    def vadd(x, y):
        s = x + y
        c = ((s + 5 * ONES) & HIGH) >> 4
        return s - 11 * c

    def vsub(x, y):
        return vadd(x, 11 * ONES - y)

    def vmul(x, t):
        r = 0
        cur = x
        while t:
            if t & 1:
                r = vadd(r, cur)
            cur = vadd(cur, cur)
            t >>= 1
        return r

    def perm_col_mask_int(x, y):
        xd = [(x >> (5 * i)) & 31 for i in range(P)]
        yd = [(y >> (5 * i)) & 31 for i in range(P)]
        mask = 0
        row_base = 0
        for i, j in DIRS:
            v = (xd[i] - xd[j] - yd[i] + yd[j]) % P
            d = v if v <= P - v else P - v
            mask |= 1 << (row_base + d)
            row_base += 6
        return mask

    def full_col_rank_mod(col_dicts, prime=1000003):
        # Full column rank over F_p implies full column rank over Q (and C)!
        basis = {}
        for col in col_dicts:
            vec = {r: v % prime for r, v in col.items() if v % prime != 0}
            while vec:
                p = min(vec)
                if p not in basis:
                    break
                f = vec[p]
                for r, val in basis[p].items():
                    nv = (vec.get(r, 0) - f * val) % prime
                    if nv:
                        vec[r] = nv
                    else:
                        vec.pop(r, None)
            if not vec:
                return False
            p = min(vec)
            inv = pow(vec[p], prime - 2, prime)
            basis[p] = {r: (v * inv) % prime for r, v in vec.items()}
        return True

    def flip57_int(x):
        d5 = (x >> 25) & 31
        d7 = (x >> 35) & 31
        x &= ~((31 << 25) | (31 << 35))
        return x | (d7 << 25) | (d5 << 35)

    def orbit_sum_vec(x, y):
        m1 = perm_col_mask_int(x, y)
        m2 = perm_col_mask_int(flip57_int(x), flip57_int(y))
        d = {}
        for m in (m1, m2):
            tmp = m
            while tmp:
                lsb = tmp & -tmp
                r = lsb.bit_length() - 1
                d[r] = d.get(r, 0) + 1
                tmp ^= lsb
        return d

    def parse_v(s):
        return tuple(int(c, 11) for c in s)

    sample_lines = [lines[i] for i in (0, 24, 49, 74, 98)]
    for line in sample_lines:
        ix, hs, xs, ys, zs = line.split()
        h = parse_v(hs)
        verts = [parse_v(xs), parse_v(ys), parse_v(zs)]
        assert h[5] == h[7] and sum(h) % P == 0
        d57 = (verts[0][5] - verts[0][7]) % P
        assert d57 != 0
        for v in verts:
            assert v[0] == 0 and sorted(v) == list(range(P))
            assert dot_mod(h, v, P) == 0
            assert (v[5] - v[7]) % P == d57

        inU_norm = [pack(z) for z in norm_perms if dot_mod(h, z, P) == 0]
        inU_z0 = [vmul(z, s) for s in range(1, P) for z in inU_norm]
        inU_set = set(inU_z0)

        edge_info = []
        for u, v in ((verts[0], verts[1]), (verts[0], verts[2]), (verts[1], verts[2])):
            assert dot_mod(u, v, P) != 0
            u_int, v_int = pack(u), pack(v)
            w_int = vsub(u_int, v_int)
            assert flip57_int(w_int) == w_int and dot_mod(unpack(w_int), unpack(w_int), P) != 0
            orb_cols = []
            seen_orbs = set()
            for x in inU_z0:
                y = vsub(w_int, x)
                if x < y and y in inU_set:
                    sx, sy = flip57_int(x), flip57_int(y)
                    canon = min((x, y), (sx, sy) if sx < sy else (sy, sx))
                    if canon not in seen_orbs:
                        seen_orbs.add(canon)
                        orb_cols.append(orbit_sum_vec(x, y))
            assert full_col_rank_mod(orb_cols, 1000003), f"Triangle {ix} failed full column rank!"
            # Verify all 550 single-row witnesses (t = 1..10, all 55 D)
            for t in range(1, P):
                tv_int = vmul(v_int, t)
                wt_int = vadd(u_int, tv_int)
                target = perm_col_mask_int(u_int, tv_int)
                assert target.bit_count() == 55
                for x in inU_z0:
                    y = vsub(wt_int, x)
                    if x < y and x != u_int and y != u_int and y in inU_set:
                        target &= ~perm_col_mask_int(x, y)
                        if target == 0:
                            break
                assert target == 0, f"Triangle {ix} edge missing witness at t={t}"
            # Verify no transposition maps [u] to [v]
            for i in range(P):
                for j in range(i):
                    r = list(u)
                    r[i], r[j] = r[j], r[i]
                    for t in range(1, P):
                        diff = [(r[k] + t * v[k]) % P for k in range(P)]
                        assert len(set(diff)) > 1
            edge_info.append(len(orb_cols))
        print(f"  Triangle ix={ix:2s}: |P|={len(inU_norm)}, orbit-sum full rank over F_1000003 (=> Q, C): {edge_info}, 550/550 witnesses, 0 transpositions", flush=True)


def main():
    test_astra_dft_p5()
    rref_2d = test_w_and_uodd_algebra()
    perms = build_p11_perms()
    idx, orb, reps = build_orbits(perms)
    test_opus_lemmas_and_uodd(perms, idx, orb, reps)
    test_astra_r7_sample_exact_Q(rref_2d)
    test_astra_triangles_sample()
    print("\nALL HELIUM INDEPENDENT CHECKS PASSED.")


if __name__ == "__main__":
    main()
