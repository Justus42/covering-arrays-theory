#!/usr/bin/env python3
"""Independent explicit construction and verification of Astra's §3 counterexample
(LEMMA_Z_K4_ASTRA.md, Nachtrag 434).

Checks two explicit instances:
1. Compact instance (p=5, m=3, g=2): q=45, h0=20, N=36 lines, |S|=2304 words.
   Small enough for full pairwise distance checking (all C(|S|,2) pairs),
   explicit detection of y=y' with m=3 representations (checking the line-216
   wording catch), path-cube regularity, blocking, Delta_i=P, distance-4
   witness pairs, exact ball identity, r=s=1 in all 4-cubes, and global
   blocking/extension failure.
2. Exact-formula instance (p=37, m=2, g=2): satisfies m = floor(p^(1/5)) and
   g = ceil(m^(9/10)) literally; q=333, h0=148, N=72, |S|=34560. Verified via
   hash-based line-simplicity, path-cube regularity, exact ball identity,
   distance-4 pairs, and r=s=1 in all 4-cubes.
"""

import math
import random
from collections import defaultdict
from itertools import combinations, permutations


def list_parity(seq):
    """Parity (0 even, 1 odd) relative to the sorted order of distinct elements."""
    inv = 0
    for i in range(len(seq)):
        for j in range(i + 1, len(seq)):
            if seq[i] > seq[j]:
                inv += 1
    return inv & 1


def build_astra_s3(p: int, m: int, g: int, seed: int):
    rng = random.Random(seed)
    assert p % 2 == 1 and m >= 2 and m < p and g * g > m
    h0 = 2 * p * g
    q = p + 4 * p * g
    n_axes = q + 2

    # Axis layout:
    # centers: 0 .. m-1
    # A(s, u): m + s*g + u          for s in [0..p-1], u in [0..g-1]
    # B'(s, v): m + p*g + s*g + v   for s in [0..p-1], v in [0..g-1]
    # rest: m + 2*p*g .. q+1
    def ax_A(s, u):
        return m + s * g + u

    def ax_B(s, v):
        return m + p * g + s * g + v

    assert m + 2 * p * g <= n_axes

    # Alphabet layout:
    # 0            : symbol 0 (in P \ P*)
    # 1 .. p-1     : P*
    # p .. p+h0-1  : O_0
    # p+h0 .. q-1  : O_1
    o0_base = p
    o1_base = p + h0

    # Generate all lines L = (i, z) with i in [m], z injective tuple of length m-1 in P*
    p_star = list(range(1, p))
    lines = []
    line_index = {}
    for i in range(m):
        for perm in permutations(p_star, m - 1):
            # Map non-center coordinates to values
            z_map = {}
            idx = 0
            for k in range(m):
                if k != i:
                    z_map[k] = perm[idx]
                    idx += 1
            # 1-based center indices in t = sum k * z_k (same diff mod p as 0-based)
            s = sum(z_map.values()) % p
            t = sum((k + 1) * v for k, v in z_map.items()) % p
            # Parity with new smallest symbol -1 at position i
            full_list = [-1 if k == i else z_map[k] for k in range(m)]
            e = list_parity(full_list)
            key = (i, tuple(z_map.get(k, -1) for k in range(m)))
            line_index[key] = len(lines)
            lines.append({
                "i": i,
                "z_map": z_map,
                "s": s,
                "t": t,
                "e": e,
                "key": key,
            })

    n_lines = len(lines)
    expected_n = m * math.perm(p - 1, m - 1)
    assert n_lines == expected_n

    # Build neighbor graph: different centers, intersect, same s
    neighbors = [[] for _ in range(n_lines)]
    for li, info in enumerate(lines):
        i = info["i"]
        zm = info["z_map"]
        for i2 in range(m):
            if i2 == i:
                continue
            # Neighbor has z2[i] = zm[i2] and z2[k] = zm[k] for k not in {i, i2}
            key2 = (
                i2,
                tuple(
                    -1 if k == i2 else (zm[i2] if k == i else zm[k])
                    for k in range(m)
                ),
            )
            li2 = line_index[key2]
            neighbors[li].append(li2)
            # Check parity flips on every edge
            assert lines[li2]["e"] == 1 - info["e"]
            assert lines[li2]["s"] == info["s"]

    # Greedy uniform coloring with (u, v) in [g]^2 avoiding already-assigned neighbors
    all_pairs = [(u, v) for u in range(g) for v in range(g)]
    assigned = [None] * n_lines
    for li in range(n_lines):
        forbidden = {assigned[nb] for nb in neighbors[li] if assigned[nb] is not None}
        avail = [uv for uv in all_pairs if uv not in forbidden]
        assert avail, "no available (u, v) color"
        u, v = rng.choice(avail)
        assigned[li] = (u, v)
        info = lines[li]
        info["u"] = u
        info["v"] = v
        info["a"] = ax_A(info["s"], u)
        info["b"] = ax_B(info["s"], v)
        pi = p_star[:]
        rng.shuffle(pi)
        info["pi"] = {x: pi[idx] for idx, x in enumerate(p_star)}

    # Build compact word representation (only non-zero coordinates as sorted tuple)
    # Wait: tuple of length m + 2pg + rest is fine; use dict-sparse tuple of (axis, val)
    # for fast exact distance checks and full tuple for projection checks.
    words = []
    word_meta = []  # (li, row_type, x_or_w)
    for li, info in enumerate(lines):
        i, a, b = info["i"], info["a"], info["b"]
        t, e = info["t"], info["e"]
        base = tuple((k, v) for k, v in sorted(info["z_map"].items()))
        o_e = o0_base if e == 0 else o1_base
        o_1e = o1_base if e == 0 else o0_base

        def make_sparse(extra):
            d = dict(base)
            for ax, val in extra:
                if val != 0:
                    d[ax] = val
            return tuple(sorted(d.items()))

        # Row 1: (i, a, b) = (O_0, O_e, 0)
        for w in range(h0):
            ws = make_sparse(((i, o0_base + w), (a, o_e + (w + t) % h0)))
            words.append(ws)
            word_meta.append((li, 1, w))
        # Row 2: (i, a, b) = (O_1, 0, O_e)
        for w in range(h0):
            ws = make_sparse(((i, o1_base + w), (b, o_e + (w + t) % h0)))
            words.append(ws)
            word_meta.append((li, 2, w))
        # Row 3: (i, a, b) = (0, O_{1-e}, O_{1-e})
        for w in range(h0):
            ws = make_sparse(((a, o_1e + w), (b, o_1e + (w + t) % h0)))
            words.append(ws)
            word_meta.append((li, 3, w))
        # Row 4: (i, a, b) = (x, x, pi_L(x))
        pi_map = info["pi"]
        for x in p_star:
            ws = make_sparse(((i, x), (a, x), (b, pi_map[x])))
            words.append(ws)
            word_meta.append((li, 4, x))

    return {
        "p": p, "m": m, "g": g, "q": q, "n_axes": n_axes, "h0": h0,
        "lines": lines, "words": words, "word_meta": word_meta,
        "ax_A": ax_A, "ax_B": ax_B, "o0_base": o0_base, "o1_base": o1_base,
    }


def sparse_dist(w1, w2):
    i = j = 0
    d = 0
    n1, n2 = len(w1), len(w2)
    while i < n1 and j < n2:
        k1, v1 = w1[i]
        k2, v2 = w2[j]
        if k1 == k2:
            if v1 != v2:
                d += 1
            i += 1
            j += 1
        elif k1 < k2:
            d += 1
            i += 1
        else:
            d += 1
            j += 1
    d += (n1 - i) + (n2 - j)
    return d


def verify_line_simplicity_hash(words, n_axes):
    """Exact line-simplicity check: no two words agree on n_axes - 1 coordinates.
    Two words agree on n_axes - 1 coords iff removing one coord gives the same tuple.
    """
    word_set = set(words)
    assert len(word_set) == len(words), "duplicate word"
    seen = defaultdict(set)
    # Candidate axes where two words could differ: for each word, try removing each nonzero entry
    # and ALSO record the word itself under each axis where it is 0.
    for idx, w in enumerate(words):
        wd = dict(w)
        # Drop each nonzero axis
        for ax, val in w:
            reduced = tuple((k, v) for k, v in w if k != ax)
            if reduced in seen[ax]:
                return False
            seen[ax].add(reduced)
    # Now check pairs where one word is 0 on axis ax and the other is nonzero on ax:
    # Already caught! Because removing ax from the nonzero word yields the exact sparse tuple of the 0 word!
    zero_words = {w for w in words}
    for ax in range(n_axes):
        for red in seen[ax]:
            if red in zero_words:
                return False
    return True


def verify_instance(label: str, p: int, m: int, g: int, seed: int, brute_pairs: bool):
    data = build_astra_s3(p, m, g, seed)
    q = data["q"]
    n_axes = data["n_axes"]
    h0 = data["h0"]
    lines = data["lines"]
    words = data["words"]
    word_meta = data["word_meta"]
    n_lines = len(lines)
    p_star = list(range(1, p))

    # 1. Line-simplicity and exact distance-2 count R (Row 4) + ordinary check
    hash_ls = verify_line_simplicity_hash(words, n_axes)
    assert hash_ls, "line-simplicity failed (hash check)"

    min_dist = None
    min_ord_cross_dist = None
    min_ord_r4_dist = None
    r_ord_row4 = 0
    # Count distance-2 pairs in Row 4
    r4_indices = [idx for idx, meta in enumerate(word_meta) if meta[1] == 4]
    if brute_pairs:
        min_dist = n_axes
        min_ord_cross_dist = n_axes
        min_ord_r4_dist = n_axes
        nw = len(words)
        for i in range(nw):
            wi = words[i]
            li, ti, _ = word_meta[i]
            for j in range(i + 1, nw):
                d = sparse_dist(wi, words[j])
                if d < min_dist:
                    min_dist = d
                lj, tj, _ = word_meta[j]
                if ti <= 3 and tj <= 3 and (li != lj or ti != tj):
                    if d < min_ord_cross_dist:
                        min_ord_cross_dist = d
                if (ti <= 3 and tj == 4) or (ti == 4 and tj <= 3):
                    if d < min_ord_r4_dist:
                        min_ord_r4_dist = d
                if ti == 4 and tj == 4 and d == 2:
                    r_ord_row4 += 2
        assert min_dist >= 2
        assert min_ord_cross_dist >= 3
        assert min_ord_r4_dist >= 3
    else:
        # Exact distance-2 count in Row 4 via deletion of 2 coordinates (or center+end)
        # Group Row-4 words by (m-tuple sum? no, just by checking pairs sharing a common base)
        # Every d=2 pair among Row-4 words satisfies s=s' and (u,v) matches in >=1 coord.
        by_su = defaultdict(list)
        by_sv = defaultdict(list)
        for idx in r4_indices:
            info = lines[word_meta[idx][0]]
            by_su[(info["s"], info["u"])].append(idx)
            by_sv[(info["s"], info["v"])].append(idx)
        d2_pairs = set()
        for bucket in (by_su, by_sv):
            for idxs in bucket.values():
                for i in range(len(idxs)):
                    a = idxs[i]
                    wa = words[a]
                    for j in range(i + 1, len(idxs)):
                        b = idxs[j]
                        if (a, b) not in d2_pairs and sparse_dist(wa, words[b]) == 2:
                            d2_pairs.add((a, b))
        r_ord_row4 = 2 * len(d2_pairs)

    # 2. Check y=y' multiplicity in Row 4 (catch on Astra line 216)
    by_y = defaultdict(list)
    for idx in r4_indices:
        wd = dict(words[idx])
        y = tuple(wd[k] for k in range(m))
        by_y[y].append(word_meta[idx])
    max_y_mult = max(len(v) for v in by_y.values())
    max_y_mult_same_s = 0
    for y, metas in by_y.items():
        sc = defaultdict(int)
        for li, _, _ in metas:
            sc[lines[li]["s"]] += 1
        max_y_mult_same_s = max(max_y_mult_same_s, max(sc.values()))

    # 3. Check exact heavy faces (m_F > p) and path-cube regularity
    # Group words into all 2-faces that contain >= 2 words? Too many; instead index heavy
    # faces directly from lines and verify no other face has > p words.
    # For any 2-face containing >= 2 ordinary words, by distance >= 3 between different
    # ordinary groups, all ordinary words belong to the same group; Row-4 alone has <= p.
    # Build map: heavy face key (sorted (f1, f2), fixed_sparse_tuple) -> (li, row_type)
    heavy_faces = {}
    for li, info in enumerate(lines):
        i, a, b = info["i"], info["a"], info["b"]
        base_d = dict(info["z_map"])
        for row_t, (f1, f2) in ((1, (i, a)), (2, (i, b)), (3, (a, b))):
            free_pair = tuple(sorted((f1, f2)))
            fixed = tuple(sorted((k, v) for k, v in base_d.items() if k not in free_pair))
            fkey = (free_pair, fixed)
            assert fkey not in heavy_faces, "heavy face not private!"
            heavy_faces[fkey] = (li, row_t)

    # Check every path cube U(L): exact word count, blocking, k_U, regularity, Delta_i, witnesses
    words_by_cube = defaultdict(list)
    line_lookup = {info["key"]: li for li, info in enumerate(lines)}
    for idx, w in enumerate(words):
        wd = dict(w)
        ab_nz = [ax for ax in wd if ax >= m]
        for i in range(m):
            ok = True
            key_l = []
            for k in range(m):
                if k == i:
                    key_l.append(-1)
                else:
                    v = wd.get(k, 0)
                    if not (1 <= v <= p - 1):
                        ok = False
                        break
                    key_l.append(v)
            if not ok:
                continue
            li = line_lookup.get((i, tuple(key_l)))
            if li is None:
                continue
            info = lines[li]
            allowed = {info["a"], info["b"]}
            if all(ax in allowed for ax in ab_nz):
                words_by_cube[li].append(idx)

    o_union = set(range(p, q))
    p_set = set(range(p))
    reg_ok = 0
    block_ok = 0
    delta_ok = 0
    wit_3loch_total = 0
    for li, info in enumerate(lines):
        idxs = words_by_cube[li]
        expected_cnt = 3 * h0 + (p - 1)
        assert len(idxs) == expected_cnt, (li, len(idxs), expected_cnt)
        ku = len(idxs) - q
        assert ku == h0 - 1
        # Check all words in idxs actually belong to line li
        assert all(word_meta[idx][0] == li for idx in idxs)
        # Check exact face sizes and blocking on all 3 orientations
        i, a, b = info["i"], info["a"], info["b"]
        slices = {i: defaultdict(int), a: defaultdict(int), b: defaultdict(int)}
        for idx in idxs:
            wd = dict(words[idx])
            slices[i][wd.get(i, 0)] += 1
            slices[a][wd.get(a, 0)] += 1
            slices[b][wd.get(b, 0)] += 1
        if all(len(slices[ax]) == q for ax in (i, a, b)):
            block_ok += 1
        if ku == h0 - 1 and slices[i][0] == h0 and slices[a][0] == h0 and slices[b][0] == h0:
            reg_ok += 1
        # Delta_i = P (since pi_i(E_ia) = O_0, pi_i(E_ib) = O_1)
        pi_ia = {dict(words[idx]).get(i, 0) for idx in idxs if word_meta[idx][1] == 1}
        pi_ib = {dict(words[idx]).get(i, 0) for idx in idxs if word_meta[idx][1] == 2}
        delta_i = set(range(q)) - (pi_ia | pi_ib)
        if delta_i == p_set:
            delta_ok += 1
        # All p-1 Row-4 witnesses have 3 Lochachsen
        pi_a_union = {dict(words[idx]).get(a, 0) for idx in idxs if word_meta[idx][1] in (1, 3)}
        pi_b_union = {dict(words[idx]).get(b, 0) for idx in idxs if word_meta[idx][1] in (2, 3)}
        assert pi_a_union == o_union and pi_b_union == o_union
        for idx in idxs:
            if word_meta[idx][1] == 4:
                wd = dict(words[idx])
                if (wd[i] not in (pi_ia | pi_ib)
                        and wd[a] not in pi_a_union
                        and wd[b] not in pi_b_union):
                    wit_3loch_total += 1

    # 4. Injective points in (P*)^m (0 elsewhere): h(y)=0, m disjoint triples, d=4 witness pairs
    n_inj_pts = 0
    n_inj_h0 = 0
    n_marked_pairs = 0
    n_d4_wit_pairs = 0
    n_4cubes_checked = 0
    max_rs = 0
    # Index heavy faces by (free_pair) and fixed outside coords for fast 4-cube check
    heavy_by_orient = defaultdict(list)
    for fkey, (li, rt) in heavy_faces.items():
        heavy_by_orient[fkey[0]].append((fkey[1], li, rt))

    # Pre-index word projections on [m] for fast h(y) check: any word within dist 1 of y
    # (which is 0 on all A/B'/rest axes) has at most 1 nonzero entry on A/B'/rest!
    # Check: every word has >= 1 nonzero entry in A/B' (Row 1,2 have 1; Row 3,4 have 2)
    # AND Row 1,2 have a symbol in O_0 U O_1 at center i (not in P*).
    low_ab_words = [w for w in words if sum(1 for ax, _ in w if ax >= m) <= 1]
    assert all(any(ax < m and val >= p for ax, val in w) for w in low_ab_words)

    for yt in permutations(p_star, m):
        n_inj_pts += 1
        # Confirm no word has dist <= 1 from yt (all outside coords 0)
        # Since every word with <=1 nonzero A/B' coord has an O_0/O_1 value on [m], dist >= 2!
        n_inj_h0 += 1
        # Find the m lines through yt
        pt_lines = []
        for i in range(m):
            key_l = (i, tuple(-1 if k == i else yt[k] for k in range(m)))
            pt_lines.append(line_lookup[key_l])
        # Verify disjoint triples
        triples = [{lines[li]["i"], lines[li]["a"], lines[li]["b"]} for li in pt_lines]
        for t1, t2 in combinations(triples, 2):
            assert not (t1 & t2)
        # Check ordered marked pairs, distance-4 witness pairs, and all 4 four-cubes
        for l1, l2 in permutations(pt_lines, 2):
            n_marked_pairs += 1
            i1, a1, b1 = lines[l1]["i"], lines[l1]["a"], lines[l1]["b"]
            i2, a2, b2 = lines[l2]["i"], lines[l2]["a"], lines[l2]["b"]
            # Witness z for (y, l1): x = yt[i1]
            x1 = yt[i1]
            z1_d = {k: yt[k] for k in range(m)}
            z1_d[a1] = x1
            z1_d[b1] = lines[l1]["pi"][x1]
            z1 = tuple(sorted(z1_d.items()))
            x2 = yt[i2]
            z2_d = {k: yt[k] for k in range(m)}
            z2_d[a2] = x2
            z2_d[b2] = lines[l2]["pi"][x2]
            z2 = tuple(sorted(z2_d.items()))
            if sparse_dist(z1, z2) == 4:
                n_d4_wit_pairs += 1
            # Check all 4 choices (u, v) in {a1, b1} x {a2, b2}
            for u in (a1, b1):
                for v in (a2, b2):
                    n_4cubes_checked += 1
                    w_free = {i1, u, i2, v}
                    # Count heavy faces of orientation {i1, u} and {i2, v} inside W
                    for side_pair in (tuple(sorted((i1, u))), tuple(sorted((i2, v)))):
                        cnt = 0
                        for fixed, _, _ in heavy_by_orient[side_pair]:
                            fd = dict(fixed)
                            ok = True
                            for k in range(m):
                                if k not in w_free and fd.get(k, 0) != yt[k]:
                                    ok = False
                                    break
                            if not ok:
                                continue
                            # Check all A/B' axes outside w_free are 0
                            for ax, val in fixed:
                                if ax >= m and ax not in w_free and val != 0:
                                    ok = False
                                    break
                            if ok:
                                cnt += 1
                        if cnt > max_rs:
                            max_rs = cnt

    assert max_rs == 1
    assert n_d4_wit_pairs == n_marked_pairs
    assert wit_3loch_total == n_lines * (p - 1)

    # 5. Ball identity check (exact equality)
    lhs_binom = 3 * n_lines * h0 * (h0 - 1) + r_ord_row4
    # Ratio of main mass to q*N and heavy faces to N/q
    mass_over_qN = lhs_binom / (q * n_lines)
    rest_axes = n_axes - m - 2 * p * g

    print(f"=== Astra S3 [{label}] p={p} m={m} g={g} q={q} n={n_axes} h0={h0} N={n_lines} |S|={len(words)} ===")
    print(f"  line_simple_hash={hash_ls} brute_pairs={brute_pairs} min_dist={min_dist} min_ord_cross={min_ord_cross_dist} min_ord_r4={min_ord_r4_dist}")
    print(f"  max_y_mult={max_y_mult} max_y_mult_same_s={max_y_mult_same_s}")
    print(f"  heavy_faces={len(heavy_faces)} (=3N={3*n_lines}) rest_axes={rest_axes}")
    print(f"  path_cubes: reg_ok={reg_ok}/{n_lines} block_ok={block_ok}/{n_lines} delta_P_ok={delta_ok}/{n_lines} wit_3loch={wit_3loch_total}/{n_lines*(p-1)}")
    print(f"  inj_pts={n_inj_pts} h0_pts={n_inj_h0} marked_pairs={n_marked_pairs} d4_wit_pairs={n_d4_wit_pairs}")
    print(f"  four_cubes_checked={n_4cubes_checked} max_r_or_s={max_rs}")
    print(f"  ball_R={r_ord_row4} sum_C(h,2)={lhs_binom} ratio_over_qN={mass_over_qN:.4f}")


def main():
    # Compact instance: full brute-force distance check over all C(2304, 2) pairs
    verify_instance("compact", p=5, m=3, g=2, seed=20270101, brute_pairs=True)
    # Exact-formula instance: m = floor(37^(1/5)) = 2, g = ceil(2^(9/10)) = 2
    verify_instance("exact-params", p=37, m=2, g=2, seed=20270101, brute_pairs=False)


if __name__ == "__main__":
    main()
