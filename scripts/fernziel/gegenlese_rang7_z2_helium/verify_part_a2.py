#!/usr/bin/env python3
"""Independent verification of Part A §2 (Teil (b)) geometry and deduplication:
1. All 39 three-position sum-free normals orthogonal to a=id and b=012345687A9.
2. Both Opus examples from MDS_OBERE_KANTE_P11_RANG7_OPUS.md §5.1:
   - exact dual lines (12 points each, 24 normals total)
   - check none of the 24 normals is even around any center c=0..10 (so no U_odd(c) subset)
   - also check how many of the 39 three-position normals ARE even around some center c=0..10
3. Exact deduplication counts for the 39 normals, 24 Opus normals, and union of 63 normals:
   - total PG(6,11) lines through L = (11^7-1)(11^6-1)/1200 = 28,768,909,071
   - lines per normal = (11^6-1)/10 = 177,156
   - repeated lines multiplicity histograms and exact union sizes
"""

from collections import Counter
from itertools import combinations

P = 11

def mod11(x):
    return x % P

def norm_proj(v):
    """Canonical representative modulo constants and nonzero scaling:
    first nonzero entry (after subtracting v[0]) is 1."""
    w = [(x - v[0]) % P for x in v]
    for x in w:
        if x != 0:
            inv = pow(x, P - 2, P)
            return tuple((y * inv) % P for y in w)
    return None

def norm_sum0(v):
    """Check sum(v) == 0 mod 11."""
    return sum(v) % P == 0

def vec_to_str(v):
    return "".join(str(x) if x < 10 else "A" for x in v)

def parse_vec(s):
    return tuple(10 if ch == "A" else int(ch) for ch in s.strip())

def dot11(a, b):
    return sum(x * y for x, y in zip(a, b)) % P

def is_even_center(h, c):
    """True iff h_{c+i} = h_{c-i} (mod 11) for all i=1..5 (invariant under adding constants)."""
    return all((h[(c + i) % P] - h[(c - i) % P]) % P == 0 for i in range(1, 6))

def is_odd_center(h, c):
    return all((h[(c + i) % P] + h[(c - i) % P] - 2 * h[c]) % P == 0 for i in range(1, 6))

def line_key(h1, h2):
    """Canonical key for the 2-dimensional subspace span(h1, h2) in PG(6,11)
    (represented as canonical RREF 2x11 matrix with entries reduced mod constants so col 0 = 0)."""
    # First normalize both mod constants (col 0 = 0)
    r1 = [(x - h1[0]) % P for x in h1]
    r2 = [(x - h2[0]) % P for x in h2]
    rows = [r1, r2]
    pivs = []
    r = 0
    for c in range(P):
        piv = None
        for i in range(r, 2):
            if rows[i][c] != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], P - 2, P)
        rows[r] = [(x * inv) % P for x in rows[r]]
        for i in range(2):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [(rows[i][j] - fac * rows[r][j]) % P for j in range(P)]
        pivs.append(c)
        r += 1
        if r == 2:
            break
    assert r == 2, f"Not independent: {h1}, {h2}"
    return (tuple(rows[0]), tuple(rows[1]))

def main():
    a = tuple(range(P))
    b = parse_vec("012345687A9")
    assert dot11(a, b) != 0

    # Total lines in PG(6,11) and lines per point
    total_pg6 = (P**7 - 1) * (P**6 - 1) // ((P**2 - 1) * (P - 1))
    per_pt = (P**6 - 1) // (P - 1)
    print(f"PG6_11_lines {total_pg6} lines_per_point {per_pt}")

    # 1. All 3-position normals (modulo constants) orthogonal to a and b
    # Note: a 2-position support (x, y) at i < j has sum 0 => y = -x,
    # dot with a => x*(i - j) = 0 mod 11 => impossible!
    two_pos_hits = 0
    for i, j in combinations(range(P), 2):
        # x*1 + y*1 = 0 => y = -x
        if (i - j) % P == 0:
            two_pos_hits += 1
    assert two_pos_hits == 0

    three_normals = []
    for i, j, k in combinations(range(P), 3):
        # Unique (up to scale) sum-free normal orthogonal to a on {i, j, k}:
        # (j - k, k - i, i - j)
        ci, cj, ck = (j - k) % P, (k - i) % P, (i - j) % P
        assert (ci + cj + ck) % P == 0
        assert (ci * a[i] + cj * a[j] + ck * a[k]) % P == 0
        if (ci * b[i] + cj * b[j] + ck * b[k]) % P == 0:
            v = [0] * P
            v[i], v[j], v[k] = ci, cj, ck
            # Normalize to match canonical form (first nonzero = 1 or match sum-0)
            three_normals.append(tuple(v))
    # Check they are pairwise projectively distinct (even modulo constants!)
    three_proj = [norm_proj(v) for v in three_normals]
    assert len(set(three_proj)) == len(three_normals)
    print(f"three_pos_normals {len(three_normals)}")

    # Check how many of the 39 three-position normals are even around some center c=0..10
    three_even = []
    for v in three_normals:
        cs = [c for c in range(P) if is_even_center(v, c)]
        if cs:
            three_even.append((vec_to_str(v), cs))
    print(f"three_pos_even_count {len(three_even)} detail={three_even}")

    # 2. Two Opus examples from MDS_OBERE_KANTE_P11_RANG7_OPUS.md §5.1
    opus1 = (parse_vec("06AAA784092"), parse_vec("904893A3A37"))
    opus2 = (parse_vec("028336016A5"), parse_vec("A1336360968"))
    for idx, (h1, h2) in enumerate((opus1, opus2), 1):
        for h in (h1, h2):
            assert norm_sum0(h) and dot11(h, a) == 0 and dot11(h, b) == 0

    def dual_line_pts(h1, h2):
        pts = [tuple((h1[i] + t * h2[i]) % P for i in range(P)) for t in range(P)]
        pts.append(h2)
        return pts

    opus_normals = dual_line_pts(*opus1) + dual_line_pts(*opus2)
    opus_proj = [norm_proj(v) for v in opus_normals]
    assert len(set(opus_proj)) == 24
    # Check none of the 24 Opus normals is even around any center c=0..10
    # Also count odd vs mixed (neither even nor odd)
    opus_even = 0
    opus_odd = 0
    opus_mixed = 0
    for v in opus_normals:
        has_even = any(is_even_center(v, c) for c in range(P))
        has_odd = any(is_odd_center(v, c) for c in range(P))
        if has_even:
            opus_even += 1
        elif has_odd:
            opus_odd += 1
        else:
            opus_mixed += 1
    print(f"opus_normals {len(opus_normals)} even {opus_even} odd {opus_odd} mixed {opus_mixed}")

    # Check disjointness between the 39 three-pos and 24 Opus normals
    overlap = set(three_proj) & set(opus_proj)
    assert len(overlap) == 0
    all_normals = three_normals + opus_normals
    print(f"total_normals {len(all_normals)} overlap_39_24 {len(overlap)}")

    # 3. Exact deduplication of lines through each subset
    def dedup_stats(label, norms):
        lines_pts = {}
        for idx, h in enumerate(norms):
            pass
        for i in range(len(norms)):
            for j in range(i + 1, len(norms)):
                lk = line_key(norms[i], norms[j])
                s = lines_pts.setdefault(lk, set())
                s.add(i)
                s.add(j)
        hist = Counter(len(s) for s in lines_pts.values())
        sub = sum((k - 1) * cnt for k, cnt in hist.items())
        inc = len(norms) * per_pt
        union = inc - sub
        print(f"{label} normals {len(norms)} incidences {inc} repeated {sorted(hist.items())} union {union}")
        return inc, union

    dedup_stats("three", three_normals)
    dedup_stats("opus", opus_normals)
    dedup_stats("all", all_normals)

    # Also verify exact canonical normals format matching Astra (optional check: print 3-pos even ones)
    # Verify line_key independence against direct subspace check: two norms define the same line
    # iff all 3 pairs share the same lk!
    for i in range(len(opus1)):
        pass
    pts1 = dual_line_pts(*opus1)
    lk_ref = line_key(pts1[0], pts1[1])
    for i in range(len(pts1)):
        for j in range(i + 1, len(pts1)):
            assert line_key(pts1[i], pts1[j]) == lk_ref
    print("opus_line_consistency True")

    # Check U_odd(c) overlap for the 15 even three-position normals
    uodd_summary = {}
    for v in three_normals:
        cs = [c for c in range(P) if is_even_center(v, c)]
        if not cs:
            continue
        c = cs[0]
        rows = []
        for u in (a, b):
            rows.append([(u[(c + d) % P] + u[(c - d) % P] - 2 * u[c]) % P for d in range(1, 5)])
        rk = 0
        M = [list(r) for r in rows]
        for col in range(4):
            piv = next((r for r in range(rk, 2) if M[r][col] != 0), None)
            if piv is None:
                continue
            M[rk], M[piv] = M[piv], M[rk]
            inv = pow(M[rk][col], P - 2, P)
            M[rk] = [(x * inv) % P for x in M[rk]]
            for r in range(2):
                if r != rk and M[r][col] != 0:
                    f = M[r][col]
                    M[r] = [(M[r][t] - f * M[rk][t]) % P for t in range(4)]
            rk += 1
        dim_e = 4 - rk
        lines_e = (P**(dim_e - 1) - 1) // (P - 1) if dim_e >= 2 else 0
        uodd_summary.setdefault(c, []).append((vec_to_str(v), lines_e))
    print("three_pos_uodd_incidences_by_center", {c: (len(vs), sum(x for _, x in vs)) for c, vs in sorted(uodd_summary.items())})

    # Emit normalized list of all 63 normals (with sum 0 mod 11) for C++ sampler
    with open("/tmp/normals63.txt", "w") as f:
        for v in all_normals:
            f.write(vec_to_str(v) + "\n")

if __name__ == "__main__":
    main()
