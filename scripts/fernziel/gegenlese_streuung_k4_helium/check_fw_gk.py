#!/usr/bin/env python3
"""Independent verification of Lemma FW, LP, AS, and Astra's H_X bound on GK.

Constructs GK(r) directly from the definition in LEMMA_Z_RC_DOPPELLOCH_DOT.md §3
(Nr. 466) for r = 4 (q = 16) and r = 8 (q = 64), using only the Python standard
library and without referencing any existing GK script in the repository.
"""

from collections import defaultdict
from itertools import combinations


def gf2_tables(h: int, poly: int):
    size = 1 << h
    mul = [[0] * size for _ in range(size)]
    for a in range(size):
        for b in range(size):
            res = 0
            x, y = a, b
            for _ in range(h):
                if y & 1:
                    res ^= x
                y >>= 1
                x <<= 1
                if x & size:
                    x ^= poly
            mul[a][b] = res
    return mul


def build_gk(r: int, poly: int):
    """Build GK(r) on [q]^4 with q = r^2, r = 2^h >= 4."""
    h = r.bit_length() - 1
    assert (1 << h) == r and r >= 4
    q = r * r
    n_ord = q - r
    m = n_ord // 2

    # Special alphabet A = {0, ..., r-1}; ordinary O = {r, ..., q-1}
    # O_0 = {r, ..., r+m-1}, O_1 = {r+m, ..., q-1}
    half = [list(range(r, r + m)), list(range(r + m, q))]
    mul = gf2_tables(h, poly)
    alpha = 2  # primitive element in GF(2^h), alpha not in {0, 1}

    words = []

    # 1. Special OA(r^2; 2, 4, r) on A: (x, y, x^y, x^(alpha*y))
    for x in range(r):
        for y in range(r):
            words.append((x, y, x ^ y, x ^ mul[alpha][y]))

    # 2. Ordinary OA(n_ord^2; 2, 4, n_ord) on O = GF(2^h) x Z/(r-1)
    mod = r - 1
    ord_elems = [(a, b) for a in range(r) for b in range(mod)]
    idx_map = {pair: r + idx for idx, pair in enumerate(ord_elems)}
    for x1, x2 in ord_elems:
        for y1, y2 in ord_elems:
            c0 = idx_map[(x1, x2)]
            c1 = idx_map[(y1, y2)]
            c2 = idx_map[(x1 ^ y1, (x2 + y2) % mod)]
            c3 = idx_map[(x1 ^ mul[alpha][y1], (x2 + 2 * y2) % mod)]
            words.append((c0, c1, c2, c3))

    # 3. 6r heavy 2-faces: matching pair (k_val, l_val) with k_val ^ l_val == 1
    # For each free axis i, cyclic order of [4] \ {i} is (i+1, i+2, i+3) mod 4.
    for i, j in combinations(range(4), 2):
        k, l = [ax for ax in range(4) if ax not in (i, j)]
        # Origin bit of directed edge between k, l in cyclic list of [4] \ {free}
        cyc_i = [(i + 1) % 4, (i + 2) % 4, (i + 3) % 4]
        cyc_j = [(j + 1) % 4, (j + 2) % 4, (j + 3) % 4]

        def edge_origin(cyc, a, b):
            pa, pb = cyc.index(a), cyc.index(b)
            if (pa + 1) % 3 == pb:
                return a
            assert (pb + 1) % 3 == pa
            return b

        orig_i = edge_origin(cyc_i, k, l)
        orig_j = edge_origin(cyc_j, k, l)

        for kv in range(r):
            lv = kv ^ 1
            fixed = {k: kv, l: lv}
            bi = fixed[orig_i] & 1
            bj = fixed[orig_j] & 1
            hi = half[bi]
            hj = half[bj]
            for t in range(m):
                w = [0, 0, 0, 0]
                w[i] = hi[t]
                w[j] = hj[t]
                w[k] = kv
                w[l] = lv
                words.append(tuple(w))

    expected_size = q * q + r * (q - r)
    assert len(words) == expected_size, (len(words), expected_size)
    return q, r, m, words


def verify_gk(r: int, poly: int):
    q, r, m, words = build_gk(r, poly)
    word_set = set(words)
    assert len(word_set) == len(words), "duplicate words"

    # Line-simplicity: every 1-line has <= 1 word
    for ax in range(4):
        other = tuple(i for i in range(4) if i != ax)
        seen = set()
        for w in words:
            key = tuple(w[i] for i in other)
            assert key not in seen, f"line-simplicity failed on axis {ax}"
            seen.add(key)

    # 2-face counts and blocking
    # face_key = (free_pair (i,j), fixed_vals (v_k, v_l))
    face_words = defaultdict(list)
    for w in words:
        for i, j in combinations(range(4), 2):
            k, l = [ax for ax in range(4) if ax not in (i, j)]
            face_words[((i, j), (w[k], w[l]))].append(w)

    total_faces = 6 * q * q
    assert len(face_words) == total_faces, "not all 2-faces blocked"

    # Heavy faces: m_F >= 0.49*q (also check against m+1 and r+1)
    heavy = set()
    heavy_by_line = defaultdict(list)  # (dir_ax, fixed_3tuple) -> list of face_keys
    for fkey, ws in face_words.items():
        if len(ws) > r + 1:
            assert len(ws) == m + 1
            heavy.add(fkey)
            (i, j), (vk, vl) = fkey
            k, l = [ax for ax in range(4) if ax not in (i, j)]
            # For every i-line and j-line inside F
            fixed_map = {k: vk, l: vl}
            for free_ax, other_free in ((i, j), (j, i)):
                for val in range(q):
                    fm = dict(fixed_map)
                    fm[other_free] = val
                    key3 = tuple(fm[ax] for ax in range(4) if ax != free_ax)
                    heavy_by_line[(free_ax, key3)].append(fkey)

    assert len(heavy) == 6 * r
    max_deg = max(len(v) for v in heavy_by_line.values())
    assert max_deg == 2

    # 3-cubes: (free_triple, fixed_ax, fixed_val) -> indexed as (fixed_ax, fixed_val)
    cube_words = defaultdict(list)
    for w in words:
        for fx in range(4):
            cube_words[(fx, w[fx])].append(w)

    cube_heavy = defaultdict(list)
    for fkey in heavy:
        (i, j), (vk, vl) = fkey
        k, l = [ax for ax in range(4) if ax not in (i, j)]
        cube_heavy[(k, vk)].append(fkey)
        cube_heavy[(l, vl)].append(fkey)

    # Identify regular 3-cubes: exactly 1 heavy face per orientation (3 total)
    # and check regularity parameters eta_q.
    reg_cubes = []
    max_k_dev = 0.0
    max_f_gap = 0.0
    for ckey in sorted(cube_heavy):
        hfaces = cube_heavy[ckey]
        orients = {f[0] for f in hfaces}
        if len(hfaces) == 3 and len(orients) == 3:
            fx, fv = ckey
            ws = cube_words[ckey]
            ku = len(ws) - q
            k_dev = abs(ku / q - 0.5)
            f_gap = max((ku - (len(face_words[f]) - 1)) / q for f in hfaces)
            max_k_dev = max(max_k_dev, k_dev)
            max_f_gap = max(max_f_gap, f_gap)
            reg_cubes.append(ckey)

    assert len(reg_cubes) == 4 * r

    # Check Lemma FW (1), (2), (3) and Lemma LP on all regular 3-cubes
    sum_f_u = 0
    max_f_u = 0
    sum_delta = 0
    fw2_total = 0
    fw2_incl = 0
    fw2_eq = 0
    fw2_bound_ok = 0

    reg_cube_info = {}
    for ckey in reg_cubes:
        fx, fv = ckey
        triple = [ax for ax in range(4) if ax != fx]
        hfaces = cube_heavy[ckey]
        # Map orientation -> heavy face key
        hf_map = {f[0]: f for f in hfaces}
        hf_words = set()
        for f in hfaces:
            hf_words.update(face_words[f])
        all_ws = set(cube_words[ckey])
        phi_u = all_ws - hf_words
        f_u = len(phi_u)
        sum_f_u += f_u
        max_f_u = max(max_f_u, f_u)

        # Projections and corner values t_k
        proj = {}
        t_val = {}
        delta = {}
        for k in triple:
            others = tuple(ax for ax in triple if ax != k)
            # heavy face without k
            f_opp = hf_map[others]
            t_val[k] = face_words[f_opp][0][k]
            # two heavy faces using k
            f1 = hf_map[tuple(sorted((k, others[0])))]
            f2 = hf_map[tuple(sorted((k, others[1])))]
            p_union = {w[k] for w in face_words[f1]} | {w[k] for w in face_words[f2]}
            proj[k] = p_union
            delta[k] = set(range(q)) - p_union
            sum_delta += len(delta[k])

            # Check FW (2): Delta_k \ {t_k} == {x_k : x in Phi_U, x_k not in proj[k]} \ {t_k}
            lhs = delta[k] - {t_val[k]}
            rhs = {x[k] for x in phi_u if x[k] not in proj[k]} - {t_val[k]}
            fw2_total += 1
            if lhs <= rhs:
                fw2_incl += 1
            if lhs == rhs:
                fw2_eq += 1

        if sum(len(delta[k]) for k in triple) <= 3 * f_u + 3:
            fw2_bound_ok += 1

        reg_cube_info[ckey] = (triple, hf_map, phi_u, proj, t_val, delta)

    # Check FW (1) with eta_q = max(max_k_dev, max_f_gap)
    eta_q = max(max_k_dev, max_f_gap)
    fw1_bound = 5 * eta_q * q
    fw1_ok = max_f_u <= fw1_bound

    # Points on >= 1 heavy face: compute G(y), O(y), Z(y), W(y), and FW(3)/LP/AS
    pts = set()
    for fkey in heavy:
        (i, j), (vk, vl) = fkey
        k, l = [ax for ax in range(4) if ax not in (i, j)]
        for vi in range(q):
            for vj in range(q):
                pt = [0, 0, 0, 0]
                pt[i] = vi
                pt[j] = vj
                pt[k] = vk
                pt[l] = vl
                pts.add(tuple(pt))

    # Precompute occupied lines
    occ_lines = set()
    for w in words:
        for ax in range(4):
            occ_lines.add((ax, tuple(w[c] for c in range(4) if c != ax)))

    # Map heavy degree-2 lines to their 2 heavy faces and unique 3-cube
    deg2_lines = {}
    for lkey, fkeys in heavy_by_line.items():
        if len(fkeys) == 2:
            ax, key3 = lkey
            # Check empty line
            if lkey in occ_lines:
                continue
            # Fixed coordinates of the two faces share 2 coordinates, giving the 3-cube
            f1, f2 = fkeys
            a = [c for c in f1[0] if c != ax][0]
            b = [c for c in f2[0] if c != ax][0]
            fx = [c for c in range(4) if c not in (ax, a, b)][0]
            full_map = {}
            for idx_p, c in enumerate(c for c in range(4) if c != ax):
                full_map[c] = key3[idx_p]
            ckey = (fx, full_map[fx])
            if ckey in reg_cube_info:
                deg2_lines[lkey] = (ckey, ax, a, b)

    # Check FW (3), LP, AS
    n_corners = 0
    n_genuine = 0
    n_witnesses = 0
    n_wit_3loch = 0
    n_wit_nonloch_partner_ok = 0
    fw3_ok = 0
    z_by_point = defaultdict(list)

    for y in pts:
        if y in word_set:
            continue
        # Occupied directions at y
        occ_dirs = {
            ax for ax in range(4)
            if (ax, tuple(y[c] for c in range(4) if c != ax)) in occ_lines
        }
        for ax in range(4):
            lkey = (ax, tuple(y[c] for c in range(4) if c != ax))
            if lkey not in deg2_lines:
                continue
            ckey, i, a, b = deg2_lines[lkey]
            triple, hf_map, phi_u, proj, t_val, delta = reg_cube_info[ckey]
            is_z = (a not in occ_dirs) and (b not in occ_dirs)
            assert is_z == (y[i] in delta[i]), "PB (3) mismatch"
            if not is_z:
                continue
            z_by_point[y].append((i, a, b))
            if y[i] == t_val[i]:
                n_corners += 1
            else:
                n_genuine += 1
                # ab-face through y: fixed coords are i and fx
                fx = ckey[0]
                ab_pair = tuple(sorted((a, b)))
                ab_fixed = tuple(y[c] for c in sorted((i, fx)))
                s_slice = set(face_words[(ab_pair, ab_fixed)])
                assert s_slice, "ab-face not blocked"
                all_good = True
                for x in s_slice:
                    dist = sum(1 for c in range(4) if x[c] != y[c])
                    if x not in phi_u or dist != 2 or x[i] in proj[i]:
                        all_good = False
                    n_witnesses += 1
                    n_loch = sum(1 for k in triple if x[k] not in proj[k])
                    if n_loch == 3:
                        n_wit_3loch += 1
                    else:
                        # Check LP light distance-2 partner
                        for k in triple:
                            if x[k] in proj[k]:
                                others = tuple(ax2 for ax2 in triple if ax2 != k)
                                f1 = hf_map[tuple(sorted((k, others[0])))]
                                f2 = hf_map[tuple(sorted((k, others[1])))]
                                found = any(
                                    w[k] == x[k] and sum(1 for c in range(4) if w[c] != x[c]) == 2
                                    for w in (face_words[f1] + face_words[f2])
                                )
                                if found:
                                    n_wit_nonloch_partner_ok += 1
                if all_good:
                    fw3_ok += 1

    # AS check
    pts_z2 = 0
    z_pairs = 0
    z_pairs_share = 0
    cy_ok = 0
    for y, incs in z_by_point.items():
        if len(incs) < 2:
            continue
        pts_z2 += 1
        for p1, p2 in combinations(incs, 2):
            z_pairs += 1
            if set(p1) & set(p2):
                z_pairs_share += 1
        # Compute W(y) = all deg-2 empty lines at y in M = deg2_lines
        w_y = sum(
            1 for ax in range(4)
            if (ax, tuple(y[c] for c in range(4) if c != ax)) in deg2_lines
        )
        # Actual C_y over all ways in deg2_lines through y
        ways = [
            (ax, deg2_lines[(ax, tuple(y[c] for c in range(4) if c != ax))][2],
             deg2_lines[(ax, tuple(y[c] for c in range(4) if c != ax))][3])
            for ax in range(4)
            if (ax, tuple(y[c] for c in range(4) if c != ax)) in deg2_lines
        ]
        c_y = sum(1 for w1, w2 in combinations(ways, 2) if set(w1) & set(w2))
        if c_y <= 9 * w_y:  # all degrees <= 2
            cy_ok += 1

    # Astra §4 remark check: in GK, H_X <= 2 for every 2-face X (even non-heavy)
    max_hx = 0
    for i, j in combinations(range(4), 2):
        k, l = [ax for ax in range(4) if ax not in (i, j)]
        # Heavy I-faces indexed by (vk, vl)
        heavy_kl = {fkey[1] for fkey in heavy if fkey[0] == (i, j)}
        by_k = defaultdict(set)
        by_l = defaultdict(set)
        for vk, vl in heavy_kl:
            by_k[vk].add(vl)
            by_l[vl].add(vk)
        for vk in range(q):
            for vl in range(q):
                rk = len(by_l[vl] - {vk})
                rl = len(by_k[vk] - {vl})
                bx_upper = (1 if rk > 0 else 0) + (1 if rl > 0 else 0)
                hx_upper = bx_upper + max(0, rk - 1) + max(0, rl - 1)
                max_hx = max(max_hx, hx_upper)

    print(f"=== GK q={q} (r={r}, m={m}, |S|={len(words)}) ===")
    print(f"  heavy_faces={len(heavy)} max_line_deg={max_deg} reg_cubes={len(reg_cubes)}")
    print(f"  eta_q={eta_q:.6f} sum_f_U={sum_f_u} max_f_U={max_f_u} fw1_bound={fw1_bound:.6f} fw1_ok={fw1_ok}")
    print(f"  sum_delta={sum_delta} fw2_incl={fw2_incl}/{fw2_total} fw2_eq={fw2_eq}/{fw2_total} fw2_sum_bound={fw2_bound_ok}/{len(reg_cubes)}")
    print(f"  corners={n_corners} genuine={n_genuine} fw3_ok={fw3_ok}/{n_genuine}")
    print(f"  witnesses={n_witnesses} wit_3loch={n_wit_3loch} nonloch_partner_ok={n_wit_nonloch_partner_ok}")
    print(f"  pts_Z>=2={pts_z2} Z_pairs={z_pairs} share_axis={z_pairs_share}/{z_pairs} Cy_ok={cy_ok}/{pts_z2}")
    print(f"  Astra_GK_max_HX_upper={max_hx}")


def main():
    verify_gk(4, 0b111)    # GF(4): x^2 + x + 1
    verify_gk(8, 0b1011)   # GF(8): x^3 + x + 1


if __name__ == "__main__":
    main()
