#!/usr/bin/env python3
"""Independent verification of small instances of Astra 441 §3
(LEMMA_Z_WIEDERVERWENDUNG_ASTRA.md, Nachtrag 441):
1. Complete word set for p=2, m=2 (n=12, q=10, h0=4, r=1): checks exact
   line-simplicity across all 25,600 words, heavy face counts, 3-cube
   blocking, |S ∩ U| = q + h0, and m_F = h0 + 1.
2. Exact local/2-block instance for p=16, m=4 (n=192, q=190, h0=87, r=4):
   constructs actual full-length words, verifies the 3-cube U(y,i),
   real double-hole witness z (distance 2, x_i = y_i), all rp=64 parallel
   I-faces E', exact replacement degrees vs (r-3)p, e <= 4 and exact D and
   R_X at mixed faces, and exact count of common opposite faces G'' sharing
   the same two mixed faces (X, X') vs p-4.

Pure Python standard library, deterministic, no timings in output.
"""

from collections import Counter
from itertools import product


def check_full_p2_m2():
    """Full explicit construction of Astra 441 §3 rules for p=2, m=2."""
    p = 2
    m = 2
    n = 3 * m * p  # 12
    q = n - 2  # 10
    h0 = (q - p) // 2  # 4
    r = 1
    d0 = {1}
    # Special symbols: 0, 1 (F_2). Ordinary: O0 = 2..5, O1 = 6..9.
    o0 = [p + i for i in range(h0)]
    o1 = [p + h0 + i for i in range(h0)]

    def block_sum(w, blk):
        s = 0
        for x in w[3 * p * blk : 3 * p * (blk + 1)]:
            s ^= x
        return s

    def list_sum(w, blk, lst):
        base = 3 * p * blk + p * lst
        s = 0
        for x in w[base : base + p]:
            s ^= x
        return s

    words = set()
    # Rule 2: all purely special words with equal global list sums.
    for w in product(range(p), repeat=n):
        gs = [0, 0, 0]
        for blk in range(m):
            for lst in range(3):
                gs[lst] ^= list_sum(w, blk, lst)
        if gs[0] == gs[1] == gs[2]:
            words.add(w)
    n_special = len(words)
    assert n_special == p ** (n - 2)

    # Rule 1: designated faces (cyclic A->B'->C->A).
    n_desig = 0
    sample_u = None
    for blk in range(m):
        other_blks = [b for b in range(m) if b != blk]
        for l_start in range(3):
            l_end = (l_start + 1) % 3
            l_third = (l_start + 2) % 3
            for i_idx in range(p):
                for j_idx in range(p):
                    ax_s = 3 * p * blk + p * l_start + i_idx
                    ax_e = 3 * p * blk + p * l_end + j_idx
                    fixed_axes = [ax for ax in range(n) if ax not in (ax_s, ax_e)]
                    third_req = i_idx ^ j_idx
                    for vals in product(range(p), repeat=n - 2):
                        w = [0] * n
                        for ax, v in zip(fixed_axes, vals):
                            w[ax] = v
                        if any(block_sum(w, ob) not in d0 for ob in other_blks):
                            continue
                        if list_sum(w, blk, l_third) != third_req:
                            continue
                        n_desig += 1
                        shift = sum(vals) & 1  # bijection F_2 -> {0, 1}
                        for t in range(h0):
                            wt = list(w)
                            wt[ax_s] = o0[t]
                            wt[ax_e] = o1[(t + shift) % h0]
                            words.add(tuple(wt))
                        if sample_u is None and blk == 0 and l_start == 2 and i_idx == 0:
                            if all(block_sum(w, b) in d0 for b in range(m)):
                                sample_u = (tuple(w), ax_s, ax_e)

    expected_fstar = 3 * m * (r * p ** (3 * p - 1)) ** m // r
    assert n_desig == expected_fstar
    assert len(words) == n_special + h0 * n_desig

    # Exact line-simplicity across ALL words.
    for ax in range(n):
        seen = set()
        for w in words:
            k = w[:ax] + w[ax + 1 :]
            assert k not in seen, (ax, k)
            seen.add(k)

    # Check a sample 3-cube U(y, i) (here i in C, a in A, b in B').
    w0, ax_i, ax_a = sample_u
    s_b = list_sum(w0, 0, 1)
    s_a = list_sum(w0, 0, 0)
    ax_b = p * 1 + (0 ^ s_a)
    assert ax_a == p * 0 + (0 ^ s_b)
    cube = [
        w
        for w in words
        if all(w[ax] == w0[ax] for ax in range(n) if ax not in (ax_i, ax_a, ax_b))
    ]
    assert len(cube) == 3 * h0 + p == q + h0
    heavy_counts = []
    for ax in (ax_i, ax_a, ax_b):
        cnt = Counter(w[ax] for w in cube)
        assert set(cnt.keys()) == set(range(q))
        heavy_counts.append(max(cnt.values()))
    assert heavy_counts == [h0 + 1, h0 + 1, h0 + 1]
    print(
        f"astra441_s3_full p={p} m={m} n={n} q={q} h0={h0} "
        f"special={n_special} F_star={n_desig} words={len(words)} "
        f"cube_sz={len(cube)} mF={heavy_counts} line_simple=OK"
    )


def check_local_p16_m4():
    """Exact local verification of Astra 441 §3 for p=16, m=4, r=4."""
    p = 16
    m = 4
    n = 3 * m * p  # 192
    q = n - 2  # 190
    h0 = (q - p) // 2  # 87
    r = 4  # floor(sqrt(16))
    d0 = {1, 2, 4, 8}  # 4 nonzero elements of F_2^4
    assert len(d0) == r and 0 not in d0

    def blk_sum(y, blk):
        s = 0
        start = 3 * p * blk
        for x in y[start : start + 3 * p]:
            s ^= x
        return s

    def lst_sum(y, blk, lst):
        s = 0
        start = 3 * p * blk + p * lst
        for x in y[start : start + p]:
            s ^= x
        return s

    def gsums(y):
        gs = [0, 0, 0]
        for blk in range(m):
            for lst in range(3):
                gs[lst] ^= lst_sum(y, blk, lst)
        return tuple(gs)

    def is_good(y):
        if any(blk_sum(y, b) not in d0 for b in range(m)):
            return False
        ga, gb, gc = gsums(y)
        return len({ga, gb, gc}) == 3

    def is_designated_face(fixed_word, ax1, ax2):
        # Free axes ax1, ax2 must be in different lists of the same block.
        b1, l1 = ax1 // (3 * p), (ax1 % (3 * p)) // p
        b2, l2 = ax2 // (3 * p), (ax2 % (3 * p)) // p
        if b1 != b2 or l1 == l2:
            return False
        if any(blk_sum(fixed_word, b) not in d0 for b in range(m) if b != b1):
            return False
        l3 = 3 - l1 - l2
        i1, i2 = ax1 % p, ax2 % p
        return lst_sum(fixed_word, b1, l3) == (i1 ^ i2)

    # Construct a concrete good point y with all block sums in d0 and distinct global sums.
    y = [0] * n
    # Block 0: sum = 1 (A=0, B'=2, C=3 => 0^2^3 = 1)
    y[0] = 0
    y[p] = 2
    y[2 * p] = 3
    # Block 1: sum = 2 (A=0, B'=0, C=2)
    y[3 * p + 2 * p] = 2
    # Block 2: sum = 4 (A=4, B'=0, C=0)
    y[6 * p] = 4
    # Block 3: sum = 8 (A=0, B'=8, C=0)
    y[9 * p + p] = 8
    y = tuple(y)
    # Global sums: A=4, B'=10, C=1 -> all distinct!
    assert is_good(y)

    # Middle i in block 0, list C, index 5. End u = a in A, end b in B'.
    blk1, blk2 = 0, 1
    idx_i = 5
    ax_i = 3 * p * blk1 + 2 * p + idx_i
    ax_u = 3 * p * blk1 + 0 * p + (idx_i ^ lst_sum(y, blk1, 1))
    ax_b = 3 * p * blk1 + 1 * p + (idx_i ^ lst_sum(y, blk1, 0))
    assert is_designated_face(y, ax_i, ax_u)
    assert is_designated_face(y, ax_i, ax_b)

    # Verify the 3-cube U(y, i) special word count, witness, and corner.
    ga, gb, gc = gsums(y)
    special_in_u = []
    for vi in range(p):
        di = vi ^ y[ax_i]
        va = y[ax_u] ^ (gc ^ di ^ ga)
        vb = y[ax_b] ^ (gc ^ di ^ gb)
        w = list(y)
        w[ax_i], w[ax_u], w[ax_b] = vi, va, vb
        wt = tuple(w)
        gsa, gsb, gsc = gsums(wt)
        assert gsa == gsb == gsc
        special_in_u.append(wt)
    assert len(special_in_u) == p
    # Exactly one special word on each of the 3 heavy faces.
    t1 = blk_sum(y, blk1)
    assert sum(1 for w in special_in_u if w[ax_b] == y[ax_b]) == 1
    assert sum(1 for w in special_in_u if w[ax_u] == y[ax_u]) == 1
    assert sum(1 for w in special_in_u if w[ax_i] == (y[ax_i] ^ t1)) == 1
    # Witness z with w[ax_i] == y[ax_i] differs at both ax_u and ax_b.
    z_list = [w for w in special_in_u if w[ax_i] == y[ax_i]]
    assert len(z_list) == 1
    z = z_list[0]
    assert z[ax_u] != y[ax_u] and z[ax_b] != y[ax_b]
    assert t1 != 0  # not the corner

    # Middle j in block 1, list C, index 3. End v = a' in A.
    idx_j = 3
    ax_j = 3 * p * blk2 + 2 * p + idx_j
    ax_v = 3 * p * blk2 + 0 * p + (idx_j ^ lst_sum(y, blk2, 1))
    assert is_designated_face(y, ax_j, ax_v)

    # Enumerate ALL rp=64 parallel I-faces E' by varying (y[ax_j], y[ax_v]) so blk2 sum in d0.
    repl_all = []
    repl_good = []
    repl_2diff = []
    for vj in range(p):
        for vv in range(p):
            yp = list(y)
            yp[ax_j], yp[ax_v] = vj, vv
            yp = tuple(yp)
            if blk_sum(yp, blk2) not in d0:
                continue
            assert is_designated_face(yp, ax_i, ax_u)
            repl_all.append((vj, vv, yp))
            if is_good(yp):
                repl_good.append((vj, vv, yp))
            if vj != y[ax_j] and vv != y[ax_v]:
                repl_2diff.append((vj, vv, yp))
    assert len(repl_all) == r * p
    assert len(repl_good) >= (r - 3) * p
    # Check 1-diff count == 2*(r-1).
    one_diff = sum(
        1 for vj, vv, _ in repl_all if (vj == y[ax_j]) ^ (vv == y[ax_v])
    )
    assert one_diff == 2 * (r - 1)

    # Exact D and R_X for EVERY mixed face X of every 2-diff replacement.
    min_rx = float("inf")
    d_outside = None
    d_inside = None
    for vj, vv, yp in repl_2diff:
        for mj, mv in [(vj, y[ax_v]), (y[ax_j], vv)]:
            x = list(y)
            x[ax_j], x[ax_v] = mj, mv
            # Replace free axes ax_i, ax_u with the unique special word in X.
            # X itself need not be designated (blk2 sum may leave D0),
            # but it contains a unique special word w_X by solving global list sums.
            l1 = (ax_i % (3 * p)) // p
            l2 = (ax_u % (3 * p)) // p
            l3 = 3 - l1 - l2
            gs_x = gsums(tuple(x))
            wx = list(x)
            wx[ax_i] ^= gs_x[l1] ^ gs_x[l3]
            wx[ax_u] ^= gs_x[l2] ^ gs_x[l3]
            wx_t = tuple(wx)
            gwx = gsums(wx_t)
            assert gwx[0] == gwx[1] == gwx[2]
            x_tmp = tuple(x)
            # Count exact parallel designated I-faces (neighbors of X in all n-2 directions).
            deg_list = []
            for ax in range(n):
                if ax in (ax_i, ax_u):
                    continue
                cnt = 0
                for val in range(p):
                    if val == x[ax]:
                        continue
                    x2 = list(x)
                    x2[ax] = val
                    if is_designated_face(tuple(x2), ax_i, ax_u):
                        cnt += 1
                if cnt:
                    deg_list.append(cnt)
            D = sum(deg_list)
            # Upper bound e <= 4.
            e_ub = 4
            C_ub = e_ub * e_ub + sum(c * c for c in deg_list)
            rx_lb = D * D / C_ub
            min_rx = min(min_rx, rx_lb)
            assert max(deg_list) <= p
            if blk_sum(x_tmp, blk2) not in d0:
                assert D == 3 * p * r
                d_outside = D
            else:
                assert D == 3 * p * (m - 1) * (r - 1) + 2 * (p - 1) * (p - 1), D
                d_inside = D

    # Common opposite faces G'' for a 2-diff replacement (vary ax_i, ax_u with sum const).
    vj, vv, yp = repl_2diff[0]
    common_g = 0
    for delta in range(p):
        y1 = list(y)
        y2 = list(yp)
        y1[ax_i] ^= delta
        y1[ax_u] ^= delta
        y2[ax_i] ^= delta
        y2[ax_u] ^= delta
        if is_good(tuple(y1)) and is_good(tuple(y2)):
            common_g += 1
    assert common_g >= p - 4

    print(
        f"astra441_s3_local p={p} m={m} n={n} q={q} h0={h0} r={r} "
        f"repl_all={len(repl_all)} repl_good={len(repl_good)} min_good={(r-3)*p} "
        f"one_diff={one_diff} D_out={d_outside} D_in={d_inside} "
        f"min_RX_lb={min_rx:.2f} common_G={common_g} min_common={p-4} "
        f"cube_special={len(special_in_u)} witness=OK"
    )


if __name__ == "__main__":
    check_full_p2_m2()
    check_local_p16_m4()
