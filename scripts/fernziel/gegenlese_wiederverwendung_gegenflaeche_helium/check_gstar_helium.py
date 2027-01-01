#!/usr/bin/env python3
"""Independent verification of Dot's G-star, GE-star, and G-Multipath models
(LEMMA_Z_GEGENFLAECHE_TRANSPORT_DOT.md, Nachtrag 442, §4) and the
counterexamples to Astra 441 §1 lines 81-82.

Written from scratch from the mathematical specifications (no code reused
from scripts/fernziel/lemma_z_gegenflaeche_transport_dot/check.py).
Pure Python standard library, deterministic, no timings in output.
"""

from collections import Counter, defaultdict
from itertools import combinations
from math import comb, isqrt


def check_astra_441_s1_counterexamples():
    """Verify counterexamples to Astra 441 §1 lines 81-82."""
    # Case A: K=4, e=3 explained directions with r_j=10 each, u=20 unexplained with r_j=1 each.
    K = 4
    r_exp = [10, 10, 10]
    r_unexp = [1] * 20
    e = len(r_exp)
    D = sum(r_exp) + sum(r_unexp)
    C_X = e * e + sum(r * r for r in r_exp) + sum(r * r for r in r_unexp)
    R_X = D * D / C_X
    unexp_neighbors = sum(r_unexp)
    claimed_lb = (1.0 - 1.0 / (K ** 0.5)) * D
    H = D - e
    assert R_X > K and D > K and e < D / (K ** 0.5) and H > K / 2
    assert unexp_neighbors < claimed_lb, (unexp_neighbors, claimed_lb)
    print(
        f"astra441_s1_ce1 K={K} e={e} u={len(r_unexp)} D={D} C={C_X} "
        f"R={R_X:.2f} unexp_nb={unexp_neighbors} claimed_gt={claimed_lb:.1f} H={H}"
    )

    # Case B: K=50, e=100 explained directions with r_j=100 each, u=0 unexplained.
    K = 50
    r_exp = [100] * 100
    r_unexp = []
    e = len(r_exp)
    D = sum(r_exp)
    C_X = e * e + sum(r * r for r in r_exp)
    R_X = D * D / C_X
    claimed_dirs = (K ** 0.5 - 1.0) ** 2
    H = D - e
    assert R_X > K and D > K and e < D / (K ** 0.5) and H > K / 2
    assert len(r_unexp) == 0 < claimed_dirs
    print(
        f"astra441_s1_ce2 K={K} e={e} u={len(r_unexp)} D={D} C={C_X} "
        f"R={R_X:.2f} unexp_dirs=0 claimed_gt={claimed_dirs:.2f} H={H}"
    )


def build_gstar(q, add_opposite=True, extend_e=False):
    """Independently build G-star (and optionally opposite I-path / GE-star)."""
    assert q % 2 == 0
    r = q // 2
    d = max(3, isqrt(r))
    assert r > 2 * d + 1
    n = q + 2
    # Axes: 0=j, 1=v, 2..q+1 = k_0..k_{q-1}.
    words = set()

    def mk(j_val, v_val, extra):
        arr = [0] * n
        arr[0] = j_val
        arr[1] = v_val
        for ax, val in extra:
            arr[ax] = val
        return tuple(arr)

    # Base face G: (a, a) for a in {0, ..., r-1}
    for a in range(r):
        words.add(mk(a, a, ()))

    star_count = len(words)
    witness_g = {}
    holes_j = {}

    for t in range(q):
        kt = 2 + t
        if t < r:
            for idx in range(r):
                words.add(mk(r + idx, t, ((kt, 1 + idx),)))
                words.add(mk(t, r + idx, ((kt, r + idx),)))
        else:
            dt = [r + (t - r + step) % r for step in range(1, d + 1)]
            dt_set = set(dt)
            ct = [x for x in range(r, q) if x != t and x not in dt_set]
            c = len(ct)
            for idx, a in enumerate(ct):
                words.add(mk(a, t, ((kt, 1 + idx),)))
                words.add(mk(t, a, ((kt, c + 1 + idx),)))
            pairs = []
            for a in dt:
                pairs.append((a, dt[0]))
            for b in dt[1:]:
                pairs.append((dt[0], b))
            pairs.append((dt[2], dt[1]))
            pairs.append((dt[1], dt[2]))
            assert len(pairs) == 2 * d + 1 and len(set(pairs)) == 2 * d + 1
            for idx, (a, b) in enumerate(pairs):
                w = mk(a, b, ((kt, 2 * c + 1 + idx),))
                words.add(w)
                if a == dt[0] and b == dt[0]:
                    witness_g[t] = w
            holes_j[t] = dt[0]

    star_words = set(words)
    opp_info = []
    if add_opposite:
        ax_i, ax_u, ax_b = 2, 3, 4
        lo = list(range(2, r + 1))
        hi = list(range(r + 1, 2 * r))
        assert len(lo) == len(hi) == r - 1
        for t in range(r, q):
            y = [0] * n
            y[0] = holes_j[t]
            y[1] = t
            y = tuple(y)
            # Three matchings + witness (0, 1, 1)
            for x in lo:
                w = list(y)
                w[ax_i], w[ax_u], w[ax_b] = x, x, 0
                words.add(tuple(w))
            for idx, x in enumerate(hi):
                w = list(y)
                w[ax_i], w[ax_u], w[ax_b] = x, 0, lo[idx]
                words.add(tuple(w))
                w2 = list(y)
                w2[ax_i], w2[ax_u], w2[ax_b] = 1, x, x
                words.add(tuple(w2))
            zw = list(y)
            zw[ax_i], zw[ax_u], zw[ax_b] = 0, 1, 1
            zw = tuple(zw)
            words.add(zw)
            opp_info.append((y, 2 + t, witness_g[t], zw))

            if extend_e:
                free_k = [ax for ax in range(2, n) if ax not in (ax_i, ax_u, ax_b)]
                assert len(free_k) == q - 3
                comp = [x for x in range(q) if x not in lo]
                lo_set = set(lo)
                for kk, omega in zip(free_k, range(2, q)):
                    # Find at most one star word matching y[:2] with single nonzero ext coord kk.
                    clash = []
                    for sw in star_words:
                        if sw[0] == y[0] and sw[1] == y[1] and sw[kk] != 0:
                            if sum(1 for ax in range(2, n) if sw[ax] != 0) == 1:
                                clash.append(sw[kk])
                    assert len(clash) <= 1
                    forbid = clash[0] if clash else None
                    if omega in lo_set:
                        c2 = list(comp)
                        k1 = list(range(1, r + 2))
                        k2 = list(range(r - 1, q))
                        p2, k3 = [], []
                    else:
                        d_list = [x for x in comp if x != 0 and x != omega][:d]
                        d_s = set(d_list)
                        c2 = [x for x in comp if x != omega and x not in d_s]
                        c = len(c2)
                        k1 = list(range(1, c + 1))
                        k2 = list(range(c + 1, 2 * c + 1))
                        p2 = [(x, d_list[0]) for x in d_list] + [
                            (d_list[0], x) for x in d_list[1:]
                        ]
                        k3 = list(range(2 * c + 1, q))
                        assert len(p2) == len(k3) == 2 * d - 1
                    assert c2[0] == 0
                    if forbid is not None:
                        if k1[0] == forbid:
                            k1[0], k1[1] = k1[1], k1[0]
                        if k2[0] == forbid:
                            k2[0], k2[1] = k2[1], k2[0]
                    for val, kv in zip(c2, k1):
                        w = list(y)
                        w[ax_i], w[ax_u], w[kk] = val, omega, kv
                        words.add(tuple(w))
                    for val, kv in zip(c2, k2):
                        w = list(y)
                        w[ax_i], w[ax_u], w[kk] = omega, val, kv
                        words.add(tuple(w))
                    for (vi, vu), kv in zip(p2, k3):
                        w = list(y)
                        w[ax_i], w[ax_u], w[kk] = vi, vu, kv
                        words.add(tuple(w))

    return words, star_words, opp_info, (2, 3, 4)


def build_multipath(q):
    """Independently build G-Multipath (§4.3)."""
    r = q // 2
    d0 = max(3, isqrt(r))
    m = r // 3
    words, star_words, opp_info, _ = build_gstar(q, add_opposite=True, extend_e=False)
    # Replace the single triple with m disjoint triples on d0 points.
    words = set(star_words)
    n = q + 2
    lo = list(range(2, r + 1))
    hi = list(range(r + 1, 2 * r))
    triples = [(2 + 3 * s, 3 + 3 * s, 4 + 3 * s) for s in range(m)]
    marks = []
    for y, kt, zg, _ in opp_info[:d0]:
        for ax_i, ax_u, ax_b in triples:
            assert {ax_i, ax_u, ax_b}.isdisjoint({0, 1, kt})
            for x in lo:
                w = list(y)
                w[ax_i], w[ax_u], w[ax_b] = x, x, 0
                words.add(tuple(w))
            for idx, x in enumerate(hi):
                w = list(y)
                w[ax_i], w[ax_u], w[ax_b] = x, 0, lo[idx]
                words.add(tuple(w))
                w2 = list(y)
                w2[ax_i], w2[ax_u], w2[ax_b] = 1, x, x
                words.add(tuple(w2))
            zw = list(y)
            zw[ax_i], zw[ax_u], zw[ax_b] = 0, 1, 1
            zw = tuple(zw)
            words.add(zw)
            marks.append((y, kt, zg, zw, (ax_i, ax_u, ax_b)))
    return words, star_words, marks, triples, d0


def check_line_simplicity_hash(words, n):
    """Exact line-simplicity check via deleting one coordinate at a time."""
    for ax in range(n):
        seen = set()
        for w in words:
            key = w[:ax] + w[ax + 1 :]
            assert key not in seen, (ax, key)
            seen.add(key)


def hamming(a, b):
    return sum(1 for x, y in zip(a, b) if x != y)


def slice_words(words, base, free_axes):
    fs = set(free_axes)
    fixed_idx = [ax for ax in range(len(base)) if ax not in fs]
    target = tuple(base[ax] for ax in fixed_idx)
    return [w for w in words if tuple(w[ax] for ax in fixed_idx) == target]


def compute_sphere_stats_by_2faces(words, n, heavy_thresh):
    """Exact sphere intersection stats and heavy-face line degrees via 2-faces."""
    word_set = set(words)
    # Count unordered distance-2 pairs sharing each point z as midpoint.
    mid_pairs = Counter()
    heavy_faces = set()
    for a, b in combinations(range(n), 2):
        groups = defaultdict(list)
        for w in words:
            key = w[:a] + w[a + 1 : b] + w[b + 1 :]
            groups[key].append(w)
        for key, grp in groups.items():
            if len(grp) >= heavy_thresh:
                heavy_faces.add((a, b, key))
            if len(grp) >= 2:
                # Line-simplicity guarantees all a-coords distinct and all b-coords distinct.
                assert len({w[a] for w in grp}) == len(grp) == len({w[b] for w in grp})
                for w1, w2 in combinations(grp, 2):
                    m1 = list(w1)
                    m1[a] = w2[a]
                    m2 = list(w1)
                    m2[b] = w2[b]
                    mid_pairs[tuple(m1)] += 1
                    mid_pairs[tuple(m2)] += 1
    high_sum = 0
    h_max = 1
    for z, cnt in mid_pairs.items():
        h = (1 + isqrt(1 + 8 * cnt)) // 2
        assert h * (h - 1) // 2 == cnt
        assert z not in word_set
        if h > h_max:
            h_max = h
        if h >= 3:
            high_sum += h * h
    line_deg = Counter()
    for a, b, key in heavy_faces:
        # Reconstruct template
        tpl = list(key)
        tpl.insert(a, 0)
        tpl.insert(b, 0)
        for sym in range(n - 2):
            tpl[b] = sym
            line_deg[(a, tuple(tpl[:a] + tpl[a + 1 :]))] += 1
            tpl[b] = 0
            tpl[a] = sym
            line_deg[(b, tuple(tpl[:b] + tpl[b + 1 :]))] += 1
            tpl[a] = 0
    return high_sum, h_max, heavy_faces, line_deg


def verify_model(q, extend_e=False):
    r = q // 2
    d = max(3, isqrt(r))
    n = q + 2
    thresh = r - d - 1
    words, star, opp_info, triple_i = build_gstar(q, add_opposite=True, extend_e=extend_e)

    # 1. Exact line-simplicity (hash for all q, plus brute-force for q=16).
    check_line_simplicity_hash(words, n)
    if q == 16:
        wlist = list(words)
        for idx, x in enumerate(wlist):
            for y in wlist[idx + 1 :]:
                assert hamming(x, y) >= 2

    # 2. All q regular extensions of G.
    zero = (0,) * n
    assert len(slice_words(words, zero, (0, 1))) == r
    g_port_lines = []
    for t in range(q):
        kt = 2 + t
        cube = slice_words(words, zero, (0, 1, kt))
        assert set(cube) == set(slice_words(star, zero, (0, 1, kt)))
        expected_sz = 3 * r if t < r else 3 * r - 1
        assert len(cube) == expected_sz
        # Blocked in all 3 axes (every symbol 0..q-1 appears).
        heavy_axes = []
        for ax in (0, 1, kt):
            cnt = Counter(w[ax] for w in cube)
            assert set(cnt.keys()) == set(range(q))
            for sym, c in cnt.items():
                if c >= thresh:
                    heavy_axes.append((ax, sym))
        assert sorted(heavy_axes) == sorted([(0, t), (1, t), (kt, 0)])
        pt = [0] * n
        pt[0], pt[1] = t, t
        g_port_lines.append((0, tuple(pt[1:])))
        g_port_lines.append((1, tuple(pt[:1] + pt[2:])))

    # 3. Genuine double-holes, witnesses, and WT (distance 3 or 4, distinct h=1 projections).
    projs = []
    e_port_lines = []
    for y, kt, zg, ze in opp_info:
        assert zg in words and ze in words
        assert {ax for ax in range(n) if y[ax] != zg[ax]} == {1, kt}
        assert {ax for ax in range(n) if y[ax] != ze[ax]} == {triple_i[1], triple_i[2]}
        for ax in (0, 1, kt, *triple_i):
            assert not slice_words(words, y, (ax,))
        cube_i = slice_words(words, y, triple_i)
        assert len(cube_i) == 3 * r - 2
        for ax in triple_i:
            cnt = Counter(w[ax] for w in cube_i)
            assert set(cnt.keys()) == set(range(q))
            assert sum(1 for c in cnt.values() if c >= thresh) == 1
        pt_e = list(y)
        pt_e[triple_i[0]], pt_e[triple_i[1]] = 1, 0
        e_port_lines.append((triple_i[0], tuple(pt_e[: triple_i[0]] + pt_e[triple_i[0] + 1 :])))
        e_port_lines.append((triple_i[1], tuple(pt_e[: triple_i[1]] + pt_e[triple_i[1] + 1 :])))
        if extend_e:
            for kk, omega in zip([ax for ax in range(2, n) if ax not in triple_i], range(2, q)):
                cube_ek = slice_words(words, y, (triple_i[0], triple_i[1], kk))
                hh = []
                for ax in (triple_i[0], triple_i[1], kk):
                    cnt = Counter(w[ax] for w in cube_ek)
                    assert set(cnt.keys()) == set(range(q))
                    for sym, c in cnt.items():
                        if c >= thresh:
                            hh.append((ax, sym))
                assert sorted(hh) == sorted(
                    [(triple_i[0], omega), (triple_i[1], omega), (kk, 0)]
                )
                pt_ek = list(y)
                pt_ek[triple_i[0]], pt_ek[triple_i[1]] = omega, omega
                e_port_lines.append(
                    (triple_i[0], tuple(pt_ek[: triple_i[0]] + pt_ek[triple_i[0] + 1 :]))
                )
                e_port_lines.append(
                    (triple_i[1], tuple(pt_ek[: triple_i[1]] + pt_ek[triple_i[1] + 1 :]))
                )
        proj = zg[:kt] + (0,) + zg[kt + 1 :]
        projs.append(proj)
    assert len(set(projs)) == len(opp_info)
    # Check WT pairwise witness distances (all 4 here).
    wt_dists = {
        hamming(z1, z2)
        for (_, _, z1, _), (_, _, z2, _) in combinations(opp_info, 2)
    }
    assert wt_dists == {4}
    # Check h(proj) == 1 in FULL word set.
    for p in projs:
        assert sum(1 for w in words if hamming(w, p) <= 1) == 1

    # 4. Non-blocking witness in full dimension [q]^{q+2}.
    nb = [0] * n
    outside = [ax for ax in range(2, n) if ax not in triple_i]
    for ax in outside[:3]:
        nb[ax] = 1
    assert not slice_words(words, tuple(nb), (0, 1))

    # 5. Sphere stats and degree-2 ports.
    high_sum, h_max, heavy_faces, line_deg = compute_sphere_stats_by_2faces(words, n, thresh)
    all_ports = g_port_lines + e_port_lines
    deg2 = sum(1 for ln in all_ports if line_deg[ln] == 2)
    assert deg2 == len(all_ports)
    # Check distinct j-lines in G have distinct third port axes d (already guaranteed by construction).
    assert len({y[1] for y, _, _, _ in opp_info}) == len(opp_info)
    assert len({kt for _, kt, _, _ in opp_info}) == len(opp_info)
    print(
        f"helium_check q={q} extend_e={int(extend_e)} words={len(words)} "
        f"star={len(star)} g_ext={q} marks={len(opp_info)} wt_dists={sorted(wt_dists)} "
        f"ports_deg2={deg2}/{len(all_ports)} heavy={len(heavy_faces)} "
        f"high={high_sum} hmax={h_max} h1_projs=OK nonblock=OK"
    )


def verify_multipath(q):
    r = q // 2
    d = max(3, isqrt(r))
    n = q + 2
    thresh = r - d - 1
    words, star, marks, triples, d0 = build_multipath(q)
    check_line_simplicity_hash(words, n)
    zero = (0,) * n
    for t in range(q):
        assert set(slice_words(words, zero, (0, 1, 2 + t))) == set(
            slice_words(star, zero, (0, 1, 2 + t))
        )
    for y, kt, zg, ze, tr in marks:
        assert zg in words and ze in words
        assert {ax for ax in range(n) if y[ax] != zg[ax]} == {1, kt}
        assert {ax for ax in range(n) if y[ax] != ze[ax]} == {tr[1], tr[2]}
        assert len(slice_words(words, y, tr)) == 3 * r - 2
        for ax in (0, 1, kt, *tr):
            assert not slice_words(words, y, (ax,))
    # Non-blocking: pick 1 nonzero coord in each of 3 distinct triples.
    nb = [0] * n
    for tr in triples[:3]:
        nb[tr[0]] = 1
    assert not slice_words(words, tuple(nb), (0, 1))
    # Raw port-pair weight for each distinct pair of G-rows = m / d0.
    pair_w = Counter()
    for tr in triples:
        pts = [y for y, _, _, _, t0 in marks if t0 == tr]
        assert len(pts) == d0
        for y1, y2 in combinations(pts, 2):
            pair_w[(y1[1], y2[1])] += 1
    assert len(pair_w) == comb(d0, 2) and set(pair_w.values()) == {len(triples)}
    high_sum, h_max, heavy_faces, line_deg = compute_sphere_stats_by_2faces(words, n, thresh)
    assert all(line_deg[(0, y[1:])] == 2 for y, _, _, _, _ in marks)
    assert all(
        line_deg[(tr[0], y[: tr[0]] + y[tr[0] + 1 :])] == 2 for y, _, _, _, tr in marks
    )
    print(
        f"helium_multi q={q} words={len(words)} m={len(triples)} d0={d0} "
        f"marks={len(marks)} raw_weight={len(triples)}/{d0} "
        f"heavy={len(heavy_faces)} high={high_sum} hmax={h_max} nonblock=OK"
    )


if __name__ == "__main__":
    check_astra_441_s1_counterexamples()
    verify_model(16, extend_e=False)
    verify_model(32, extend_e=False)
    verify_model(16, extend_e=True)
    verify_multipath(32)
