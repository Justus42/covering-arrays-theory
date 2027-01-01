#!/usr/bin/env python3
"""Independent construction and point-level audit of the GK 4-cube for q=16 (r=4)
(and optionally q=64, r=8) from LEMMA_Z_RC_DOPPELLOCH_DOT.md §3, checking all claims
of LEMMA_Z_DOPPELLOCH_WAECHTER_OPUS.md §1 (PB, ZG, D-V witnesses, injectivity,
special alphabet, max Z, and pairwise distinctness of y'_s at fixed y).

Pure Python standard library, deterministic.
"""
import sys
from collections import Counter
from itertools import combinations


def build_gf(h):
    """Build GF(2^h) for h=2 (x^2+x+1) or h=3 (x^3+x+1)."""
    r = 1 << h
    poly = {2: 0b111, 3: 0b1011}[h]
    mul = [[0] * r for _ in range(r)]
    for a in range(r):
        for b in range(r):
            res = 0
            x, y = a, b
            while y:
                if y & 1:
                    res ^= x
                x <<= 1
                if x & r:
                    x ^= poly
                y >>= 1
            mul[a][b] = res
    return r, mul


def build_gk(h):
    """Construct GK 4-cube directly from LEMMA_Z_RC_DOPPELLOCH_DOT.md §3:
    q = r^2, r = 2^h >= 4.
    Alphabet: A = [0..r-1] special, O = [r..q-1] ordinary split into O0, O1 of size m=(q-r)/2.
    """
    r, mul = build_gf(h)
    q = r * r
    N = q - r
    m = N // 2
    A = list(range(r))
    O0 = list(range(r, r + m))
    O1 = list(range(r + m, q))
    O = O0 + O1
    alpha = 2 % r
    assert alpha not in (0, 1)

    S = set()

    # 1. Special OA(r^2; 2, 4, r): (x, y, x+y, x+alpha*y) over F_r
    for x in range(r):
        for y in range(r):
            S.add((x, y, x ^ y, x ^ mul[alpha][y]))

    # 2. Ordinary OA(N^2; 2, 4, N): direct product of OA(r^2;2,4,r) and Z/(r-1) (x, y, x+y, x+2y)
    # Note: r-1 is odd (3 for r=4, 7 for r=8), so 2 is invertible mod (r-1).
    mod = r - 1
    assert mod % 2 == 1
    def o_enc(u, v):
        return r + u * mod + v

    for x1 in range(r):
        for y1 in range(r):
            c1 = (x1, y1, x1 ^ y1, x1 ^ mul[alpha][y1])
            for x2 in range(mod):
                for y2 in range(mod):
                    c2 = (x2, y2, (x2 + y2) % mod, (x2 + 2 * y2) % mod)
                    S.add(tuple(o_enc(c1[k], c2[k]) for k in range(4)))

    # 3. Heavy matching 2-flats (6r total).
    # Matched pair in A: (c, b) <-> (c, 1-b), i.e. s <-> s^1.
    # For each free pair {i, j} with fixed pair {k, l} (k < l):
    # Orient the 3 axes other than i cyclically using the fixed cyclic order on [0,1,2,3]\{i}.
    # In that cyclic order, edge between k and l starts at orig_i; its bit determines O_{beta_i}.
    for i, j in combinations(range(4), 2):
        fixed = [x for x in range(4) if x not in (i, j)]
        k, l = fixed

        def orig_bit_for(free_ax, s_k, s_l):
            cyc = [x for x in range(4) if x != free_ax]
            pos_k = cyc.index(k)
            pos_l = cyc.index(l)
            # In a 3-cycle, edge goes from a to b if (pos_b - pos_a) % 3 == 1
            if (pos_l - pos_k) % 3 == 1:
                return s_k & 1
            else:
                assert (pos_k - pos_l) % 3 == 1
                return s_l & 1

        for sk in A:
            sl = sk ^ 1
            bi = orig_bit_for(i, sk, sl)
            bj = orig_bit_for(j, sk, sl)
            Hi = O0 if bi == 0 else O1
            Hj = O0 if bj == 0 else O1
            for t in range(m):
                w = [0, 0, 0, 0]
                w[k] = sk
                w[l] = sl
                w[i] = Hi[t]
                w[j] = Hj[t]
                S.add(tuple(w))

    return r, q, m, A, S


def audit_gk(h):
    r, q, m, A, S = build_gk(h)
    A_set = set(A)
    expected_n = q * q + r * (q - r)
    assert len(S) == expected_n, f"{len(S)} != {expected_n}"

    # Verify line-simplicity (every 3-projection is injective) and blocking (every 2-projection full)
    flat_counts = {}
    for i, j in combinations(range(4), 2):
        fix = [x for x in range(4) if x not in (i, j)]
        cnt = Counter((w[fix[0]], w[fix[1]]) for w in S)
        assert len(cnt) == q * q, f"Unblocked 2-flat in ({i},{j})"
        for key, val in cnt.items():
            flat_counts[(i, j, key[0], key[1])] = val

    # Verify line-simplicity via 3-projections (each line has <= 1 word)
    for d in range(4):
        fix = [x for x in range(4) if x != d]
        seen = set()
        for w in S:
            k = (w[fix[0]], w[fix[1]], w[fix[2]])
            assert k not in seen, f"Two words on same {d}-line!"
            seen.add(k)

    # Identify heavy 2-flats: exact size m+1 (all others <= r+1 < m+1)
    heavy = set()
    for fk, val in flat_counts.items():
        if val == m + 1:
            heavy.add(fk)
        else:
            assert val <= r + 1 < m + 1
    assert len(heavy) == 6 * r

    # Precompute words per heavy flat and projections
    heavy_words = {fk: [] for fk in heavy}
    for w in S:
        for i, j in combinations(range(4), 2):
            fix = [x for x in range(4) if x not in (i, j)]
            fk = (i, j, w[fix[0]], w[fix[1]])
            if fk in heavy_words:
                heavy_words[fk].append(w)

    # Helper: occupied lines (keyed by (direction, fixed 3-tuple))
    occ_lines = set()
    for w in S:
        for d in range(4):
            fix = [x for x in range(4) if x != d]
            occ_lines.add((d, (w[fix[0]], w[fix[1]], w[fix[2]])))

    def is_occ(y, d):
        fix = [x for x in range(4) if x != d]
        return (d, (y[fix[0]], y[fix[1]], y[fix[2]])) in occ_lines

    def get_line_word(y, d):
        # Return the unique word in S on the d-line through y
        fix = [x for x in range(4) if x != d]
        target = (y[fix[0]], y[fix[1]], y[fix[2]])
        return line_to_word.get((d, target))

    line_to_word = {}
    for w in S:
        for d in range(4):
            fix = [x for x in range(4) if x != d]
            line_to_word[(d, (w[fix[0]], w[fix[1]], w[fix[2]]))] = w

    # Verify all heavy flat expansions are regular (each heavy flat lies in exact 2 regular 3-cuts)
    heavy_proj = {}
    for fk, ws in heavy_words.items():
        i, j, vk, vl = fk
        heavy_proj[fk] = (
            {w[i] for w in ws},
            {w[j] for w in ws},
        )

    # Collect all points y that lie on at least one heavy 2-flat
    pts = set()
    for fk in heavy:
        i, j, vk, vl = fk
        for vi in range(q):
            for vj in range(q):
                y = [0, 0, 0, 0]
                fix = [x for x in range(4) if x not in (i, j)]
                y[fix[0]] = vk
                y[fix[1]] = vl
                y[i] = vi
                y[j] = vj
                pts.add(tuple(y))

    # For each y in pts, compute G(y), O(y), W(y), Z(y), T(y)
    hist = Counter()
    sum_W = 0
    sum_Z = 0
    max_W = 0
    max_Z = 0
    z_inc = 0
    d_proj_both = 0
    in_A = 0
    corners = 0
    real_dh = 0
    dv_witness_ok = 0
    dv_distinct_yprime_per_y = True
    dv_yprime_determines_z_always = True
    witness_imgs = set()
    yprime_i_to_z = {}

    for y in pts:
        if y in S:
            continue
        # Edges of G(y)
        edges = []
        adj = {d: [] for d in range(4)}
        for i, j in combinations(range(4), 2):
            fix = [x for x in range(4) if x not in (i, j)]
            if (i, j, y[fix[0]], y[fix[1]]) in heavy:
                edges.append((i, j))
                adj[i].append(j)
                adj[j].append(i)
        O_y = {d for d in range(4) if is_occ(y, d)}

        W_y = 0
        Z_y = 0
        T_y = 0
        yprimes_at_y = set()
        for d in range(4):
            if len(adj[d]) == 2:
                if d in O_y:
                    T_y += 1
                else:
                    W_y += 1
                    a, b = adj[d]
                    # Check PB (3): N(d) intersect O(y) == empty
                    if a not in O_y and b not in O_y:
                        Z_y += 1
                        z_inc += 1
                        # Check both projections of heavy flats E_{da}, E_{db} miss y[d]
                        ea = (min(d, a), max(d, a))
                        eb = (min(d, b), max(d, b))
                        fka = (ea[0], ea[1], y[[x for x in range(4) if x not in ea][0]], y[[x for x in range(4) if x not in ea][1]])
                        fkb = (eb[0], eb[1], y[[x for x in range(4) if x not in eb][0]], y[[x for x in range(4) if x not in eb][1]])
                        pi_a = heavy_proj[fka][0] if d == ea[0] else heavy_proj[fka][1]
                        pi_b = heavy_proj[fkb][0] if d == eb[0] else heavy_proj[fkb][1]
                        assert (y[d] in pi_a) == (a in O_y)
                        assert (y[d] in pi_b) == (b in O_y)
                        if y[d] not in pi_a and y[d] not in pi_b:
                            d_proj_both += 1
                        if y[d] in A_set:
                            in_A += 1
                        # Corner iff ab-flat through y is heavy
                        eab = (min(a, b), max(a, b))
                        fix_ab = [x for x in range(4) if x not in eab]
                        fk_ab = (eab[0], eab[1], y[fix_ab[0]], y[fix_ab[1]])
                        if fk_ab in heavy:
                            corners += 1
                        else:
                            real_dh += 1
                            # Find the unique word z in the ab-flat through y
                            found_z = None
                            for va in range(q):
                                for vb in range(q):
                                    cand = list(y)
                                    cand[a] = va
                                    cand[b] = vb
                                    t_c = tuple(cand)
                                    if t_c in S:
                                        assert found_z is None
                                        found_z = t_c
                            assert found_z is not None
                            # Distance 2 check
                            diff = [x for x in range(4) if found_z[x] != y[x]]
                            assert diff == sorted([a, b])
                            # Check z is not in any of the 3 heavy flats of cube U = {d, a, b}
                            t_cube = y[fix_ab[0]] ^ 1 if fix_ab[0] != d else y[fix_ab[1]] ^ 1
                            # In GK, heavy ab-flat of cube U (fixed other coord c_other = y[c_other]) is at d = y[c_other]^1
                            c_other = [x for x in range(4) if x not in (d, a, b)][0]
                            t_val = y[c_other] ^ 1
                            yp = list(found_z)
                            yp[d] = t_val
                            yp_t = tuple(yp)
                            assert yp_t not in S
                            # Verify z not in E_{da}, E_{db}, E_{ab}
                            assert (ea[0], ea[1], found_z[[x for x in range(4) if x not in ea][0]], found_z[[x for x in range(4) if x not in ea][1]]) not in heavy
                            assert (eb[0], eb[1], found_z[[x for x in range(4) if x not in eb][0]], found_z[[x for x in range(4) if x not in eb][1]]) not in heavy
                            assert (eab[0], eab[1], found_z[fix_ab[0]], found_z[fix_ab[1]]) not in heavy
                            dv_witness_ok += 1
                            witness_imgs.add((found_z, d, (min(a, b), max(a, b))))
                            if yp_t in yprimes_at_y:
                                dv_distinct_yprime_per_y = False
                            yprimes_at_y.add(yp_t)
                            prev = yprime_i_to_z.get((yp_t, d))
                            if prev is not None and prev != found_z:
                                dv_yprime_determines_z_always = False
                            yprime_i_to_z[(yp_t, d)] = found_z

        if W_y > 0 or T_y > 0:
            hist[(W_y, Z_y, T_y)] += 1
        sum_W += W_y
        sum_Z += Z_y
        if W_y > max_W:
            max_W = W_y
        if Z_y > max_Z:
            max_Z = Z_y

    print(f"GK q={q} r={r}: |S|={len(S)}, heavy_pts={len(pts)}, sum_W={sum_W}, sum_Z={sum_Z}, max_W={max_W}, max_Z={max_Z}")
    print(f"GK q={q} r={r}: (W,Z,T)-hist={sorted(hist.items())}")
    print(f"GK q={q} r={r}: Z={z_inc}, both_proj_miss={d_proj_both}, in_A={in_A}, corners={corners}, real_dh={real_dh}, dv_ok={dv_witness_ok}, distinct_imgs={len(witness_imgs)}")
    print(f"GK q={q} r={r}: y'_s pairwise distinct per y = {dv_distinct_yprime_per_y}; (y',i) determines z globally = {dv_yprime_determines_z_always}")


def main():
    hs = [int(a) for a in sys.argv[1:]] or [2, 3]
    for h in hs:
        audit_gk(h)


if __name__ == "__main__":
    main()
