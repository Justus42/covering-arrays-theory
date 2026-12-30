"""Independent check of Lemma P0, A4 invariants (Teilsatz H_ent), and numerical bounds.

Does not import any module from scripts/fernziel/. Standard library only.
"""

import itertools
import random


def norm_pt(v, p):
    for c in v:
        if c % p != 0:
            inv = pow(c % p, -1, p)
            return tuple((x * inv) % p for x in v)
    raise ValueError("zero vector")


def pg_points(dim, p):
    pts = []
    for lead in range(dim):
        for tail in itertools.product(range(p), repeat=dim - 1 - lead):
            pts.append((0,) * lead + (1,) + tail)
    return pts


def mat_vec(M, v, p):
    return tuple(sum(M[i][j] * v[j] for j in range(len(v))) % p for i in range(len(M)))


def det_mod(M, p):
    n = len(M)
    A = [[M[i][j] % p for j in range(n)] for i in range(n)]
    d = 1
    for col in range(n):
        piv = None
        for r in range(col, n):
            if A[r][col] != 0:
                piv = r
                break
        if piv is None:
            return 0
        if piv != col:
            A[col], A[piv] = A[piv], A[col]
            d = (-d) % p
        d = (d * A[col][col]) % p
        inv = pow(A[col][col], -1, p)
        for r in range(col + 1, n):
            if A[r][col] != 0:
                f = (A[r][col] * inv) % p
                for c in range(col, n):
                    A[r][c] = (A[r][c] - f * A[col][c]) % p
    return d


def rank_mod(rows, p):
    if not rows:
        return 0
    m = len(rows[0])
    A = [[x % p for x in row] for row in rows]
    r = 0
    for col in range(m):
        piv = None
        for i in range(r, len(A)):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][col], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [(A[i][c] - f * A[r][c]) % p for c in range(m)]
        r += 1
    return r


def nullspace_mod(rows, p, m):
    A = [[x % p for x in row] for row in rows]
    pivs = []
    r = 0
    for col in range(m):
        piv = None
        for i in range(r, len(A)):
            if A[i][col] != 0:
                piv = i
                break
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][col], -1, p)
        A[r] = [(x * inv) % p for x in A[r]]
        for i in range(len(A)):
            if i != r and A[i][col] != 0:
                f = A[i][col]
                A[i] = [(A[i][c] - f * A[r][c]) % p for c in range(m)]
        pivs.append(col)
        r += 1
    free = [c for c in range(m) if c not in pivs]
    basis = []
    for fc in free:
        v = [0] * m
        v[fc] = 1
        for ri, pc in enumerate(pivs):
            v[pc] = (-A[ri][fc]) % p
        basis.append(tuple(v))
    return basis


def lines_pg3(p):
    """All (p^2+1)*(p^2+p+1) lines of PG(3,p) as tuples of point indices."""
    pts = pg_points(4, p)
    idx = {v: i for i, v in enumerate(pts)}
    # A line is uniquely represented by its 2x4 RREF matrix.
    lines = []
    # Pivot columns (c1, c2) with 0 <= c1 < c2 < 4
    for c1 in range(4):
        for c2 in range(c1 + 1, 4):
            free = [c for c in range(4) if c != c1 and c != c2]
            f1_vals = [f for f in free if f > c1]
            f2_vals = [f for f in free if f > c2]
            for a1 in itertools.product(range(p), repeat=len(f1_vals)):
                for a2 in itertools.product(range(p), repeat=len(f2_vals)):
                    r1 = [0] * 4
                    r1[c1] = 1
                    for f, val in zip(f1_vals, a1):
                        r1[f] = val
                    r2 = [0] * 4
                    r2[c2] = 1
                    for f, val in zip(f2_vals, a2):
                        r2[f] = val
                    if r1[c2] != 0:
                        continue
                    # Enumerate the p+1 points on span(r1, r2)
                    line = [idx[norm_pt(r1, p)]]
                    for t in range(p):
                        vec = tuple((t * r1[j] + r2[j]) % p for j in range(4))
                        line.append(idx[norm_pt(vec, p)])
                    lines.append(tuple(line))
    return pts, idx, lines


def secants_and_stats(K, p, pg3_cache):
    pts, idx, lines = pg3_cache[p]
    Kidx = {idx[norm_pt(k, p)] for k in K}
    sec_lines = []
    on_sec = set()
    sec_cnt = {}
    for L in lines:
        c = sum(1 for x in L if x in Kidx)
        if c >= 2:
            sec_lines.append(L)
            on_sec.update(L)
            for x in L:
                if x not in Kidx:
                    sec_cnt[x] = sec_cnt.get(x, 0) + 1
    Z = set(range(len(pts))) - on_sec - Kidx
    safe_cnt = {}
    n_safe = 0
    for L in lines:
        if all(x in Z for x in L):
            n_safe += 1
            for x in L:
                safe_cnt[x] = safe_cnt.get(x, 0) + 1
    N = max(safe_cnt.values()) if safe_cnt else 0
    sigma = max(sec_cnt.values()) if sec_cnt else 0
    return sec_lines, Z, n_safe, N, sigma


def check_BG_and_conflicts(K, W, p):
    """Direct check of (B), (G), delta, conflict graph edges, sum(W), and affine 2-flat."""
    # Representatives of K
    n = len(K)
    assert len(W) >= p * p
    delta = len(W) - p * p
    # (G): no difference in <k_i> \ {0}
    G_ok = True
    diffs = set()
    for i in range(len(W)):
        wi = W[i]
        for j in range(i + 1, len(W)):
            wj = W[j]
            d = tuple((wi[c] - wj[c]) % p for c in range(4))
            diffs.add(norm_pt(d, p))
    Knorm = {norm_pt(k, p) for k in K}
    if diffs & Knorm:
        G_ok = False
    # (B): for each pair (i, j), W + span(k_i, k_j) = F_p^4
    B_ok = True
    sec_ann = []
    seen_u = set()
    for i in range(n):
        for j in range(i + 1, n):
            u = tuple(sorted([norm_pt(K[i], p), norm_pt(K[j], p)]))
            if u in seen_u:
                continue
            seen_u.add(u)
            ann = nullspace_mod([K[i], K[j]], p, 4)
            if len(ann) != 2:
                continue
            sec_ann.append(ann)
            cosets = {
                (sum(ann[0][c] * w[c] for c in range(4)) % p,
                 sum(ann[1][c] * w[c] for c in range(4)) % p)
                for w in W
            }
            if len(cosets) != p * p:
                B_ok = False
    # Conflicts: pairs with w1 - w2 in some U_ab \ {0}
    edges = []
    for i in range(len(W)):
        for j in range(i + 1, len(W)):
            d = tuple((W[i][c] - W[j][c]) % p for c in range(4))
            if any(sum(a0[c] * d[c] for c in range(4)) % p == 0 and
                   sum(a1[c] * d[c] for c in range(4)) % p == 0
                   for a0, a1 in sec_ann):
                edges.append((i, j))
    wsum = tuple(sum(w[c] for w in W) % p for c in range(4))
    # Affine 2-flat test (when |W| == p^2)
    is_flat = False
    if len(W) == p * p:
        shifted = [tuple((w[c] - W[0][c]) % p for c in range(4)) for w in W[1:]]
        is_flat = rank_mod(shifted, p) == 2
    return B_ok, G_ok, delta, edges, wsum, is_flat


def check_lemma_p0():
    print("== Lemma P0: Invarianz unter GL(4,p), Spaltenskalaren, Permutation, Translation")
    rng = random.Random(20261229)
    pg3_cache = {}
    for p, fam in [(7, "normkurve"), (7, "kegel_plus"), (11, "normkurve")]:
        pg3_cache[p] = lines_pg3(p)
        if fam == "normkurve":
            K = [(1, t, (t * t) % p, (t * t * t) % p) for t in range(p)]
        else:
            K = [(1, t, (t * t) % p, 0) for t in range(p - 1)] + [(0, 0, 0, 1)]
        # Build test W sets: safe 2-flat, 2-flat + point, random p^2, random p^2 + 2
        tests = []
        if fam == "normkurve":
            # Find a safe 2-space V: pick any safe line from secants_and_stats
            _, Z, _, _, _ = secants_and_stats(K, p, pg3_cache)
            pts, _, lines = pg3_cache[p]
            safe_line = next(L for L in lines if all(x in Z for x in L))
            b1 = pts[safe_line[0]]
            b2 = pts[safe_line[1]]
            flat = [tuple((s * b1[c] + t * b2[c]) % p for c in range(4))
                    for s in range(p) for t in range(p)]
            tests.append(("sichere_2flaeche", flat))
            extra = tuple(rng.randrange(p) for _ in range(4))
            while extra in flat:
                extra = tuple(rng.randrange(p) for _ in range(4))
            tests.append(("2flaeche+punkt", flat + [extra]))
        all_v = list(itertools.product(range(p), repeat=4))
        tests.append(("zufall_p2", rng.sample(all_v, p * p)))
        tests.append(("zufall_p2+2", rng.sample(all_v, p * p + 2)))

        # Random g in GL(4,p), scalars lam_i, permutation sigma, translation y != 0
        while True:
            g = [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
            if det_mod(g, p) != 0:
                break
        perm = list(range(p))
        rng.shuffle(perm)
        lams = [rng.randrange(1, p) for _ in range(p)]
        y = tuple(rng.randrange(p) for _ in range(4))
        if y == (0, 0, 0, 0):
            y = (1, 0, 0, 0)
        Kp = [tuple((pow(lams[i], -1, p) * c) % p for c in mat_vec(g, K[perm[i]], p)) for i in range(p)]

        _, _, ns1, N1, sig1 = secants_and_stats(K, p, pg3_cache)
        _, _, ns2, N2, sig2 = secants_and_stats(Kp, p, pg3_cache)
        assert (ns1, N1, sig1) == (ns2, N2, sig2)

        # Check ker Lambda' == D * P (ker Lambda)
        Lambda = [[K[j][i] for j in range(p)] for i in range(4)]
        Lambdap = [[Kp[j][i] for j in range(p)] for i in range(4)]
        ker = nullspace_mod(Lambda, p, p)
        kerp_mapped = [tuple((lams[i] * v[perm[i]]) % p for i in range(p)) for v in ker]
        # Verify every mapped kernel vector lies in ker Lambda' and dimensions match
        assert len(ker) == p - 4
        assert rank_mod(Lambdap, p) == 4
        for x in kerp_mapped:
            assert mat_vec(Lambdap, x, p) == (0, 0, 0, 0)
        assert rank_mod(kerp_mapped, p) == p - 4

        # Check W -> gW + y invariance, including Sigma W' = g(Sigma W) + delta*y
        for name, W in tests:
            Wp = [tuple((mat_vec(g, w, p)[c] + y[c]) % p for c in range(4)) for w in W]
            r1 = check_BG_and_conflicts(K, W, p)
            r2 = check_BG_and_conflicts(Kp, Wp, p)
            B1, G1, d1, e1, s1, f1 = r1
            B2, G2, d2, e2, s2, f2 = r2
            assert (B1, G1, d1, e1, f1) == (B2, G2, d2, e2, f2), (name, r1, r2)
            expected_s2 = tuple((mat_vec(g, s1, p)[c] + d1 * y[c]) % p for c in range(4))
            assert s2 == expected_s2
            # For y=0 check Sigma W' = g(Sigma W)
            W0 = [mat_vec(g, w, p) for w in W]
            assert check_BG_and_conflicts(Kp, W0, p)[4] == mat_vec(g, s1, p)
            # Check T' = D*P(T) on 100 random kernel+shift vectors
            # Pick a particular solution x_0 for W[0]: Lambda(x_0) = W[0]
            # (check Lambda'(x') = g(Lambda(x)) directly for random x in F_p^p)
            for _ in range(25):
                z = tuple(rng.randrange(p) for _ in range(p))
                x = tuple((lams[i] * z[perm[i]]) % p for i in range(p))
                assert mat_vec(Lambdap, x, p) == mat_vec(g, mat_vec(Lambda, z, p), p)
        print(f"  P0 {fam} p={p}: OK (4 Testmengen, ker Lambda' = D*P(ker Lambda), SigmaW' = g(SigmaW)+delta*y, sichere={ns1}, N={N1}, sigma={sig1})")


def F_quad(r, p):
    r %= p
    return r * (p - r)


def bilanz_T(K, p):
    budget = p * p * (p - 1) + 2 * p
    forms = pg_points(4, p)
    worst = None
    for a in range(len(K)):
        cnt = [0] * p
        ka = K[a]
        others = [K[b] for b in range(len(K)) if b != a]
        for u in forms:
            if (u[0] * ka[0] + u[1] * ka[1] + u[2] * ka[2] + u[3] * ka[3]) % p != 0:
                continue
            prod = 1
            for kb in others:
                val = (u[0] * kb[0] + u[1] * kb[1] + u[2] * kb[2] + u[3] * kb[3]) % p
                if val == 0:
                    prod = 0
                    break
                prod = (prod * val) % p
            if prod:
                cnt[prod] += 1
        m = min(sum(cnt[v] * F_quad(c * v, p) for v in range(1, p) if cnt[v]) for c in range(1, p))
        if worst is None or m < worst:
            worst = m
    return worst, budget


def lam_nu(K, p):
    lam = 2
    for a, b in itertools.combinations(K, 2):
        n = sum(1 for k in K if rank_mod([a, b, k], p) <= 2)
        if n > lam:
            lam = n
    nu = 3
    cop = 0
    for q in itertools.combinations(range(len(K)), 4):
        if det_mod([K[i] for i in q], p) == 0:
            cop += 1
    if cop:
        for tri in itertools.combinations(K, 3):
            if rank_mod(list(tri), p) < 3:
                continue
            u = nullspace_mod(list(tri), p, 4)[0]
            n = sum(1 for k in K if sum(u[c] * k[c] for c in range(4)) % p == 0)
            if n > nu:
                nu = n
    return lam, nu, cop


def check_a4():
    print("== A4: Bausteine von Teilsatz H_ent (unabhaengige Nachrechnung)")
    rng = random.Random(17)
    pg3_cache = {}
    for p in (13, 17, 19):
        pg3_cache[p] = lines_pg3(p)
        budget = p * p * (p - 1) + 2 * p
        print(f"A4 p={p}: budget={budget}")
        while True:
            g = [[rng.randrange(p) for _ in range(4)] for _ in range(4)]
            if det_mod(g, p) != 0:
                break
        fams = [
            ("normkurve", [norm_pt((1, t, (t * t) % p, (t * t * t) % p), p) for t in range(p)]),
            ("normkurve_proj", [norm_pt(mat_vec(g, (1, t, (t * t) % p, (t * t * t) % p), p), p) for t in range(p)]),
            ("moment4", [norm_pt((1, t, (t * t) % p, pow(t, 4, p)), p) for t in range(p)]),
            ("kegel_plus", [norm_pt((1, t, (t * t) % p, 0), p) for t in range(p - 1)] + [(0, 0, 0, 1)]),
            ("linie_plus2", [norm_pt((1, t, 0, 0), p) for t in range(p - 2)] + [(0, 0, 1, 0), (0, 0, 0, 1)]),
            ("linie_plus3", [norm_pt((1, t, 0, 0), p) for t in range(p - 3)] + [(0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 1, 1)]),
        ]
        for name, K in fams:
            assert len(set(K)) == p and rank_mod(K, p) == 4
            lam, nu, cop = lam_nu(K, p)
            if lam == 2:
                mn, _ = bilanz_T(K, p)
                t_ok = mn > budget
                mn_str = str(mn)
            else:
                mn_str, t_ok = "-", False
            _, _, ns, N, sigma = secants_and_stats(K, p, pg3_cache)
            ly = N * (N - 2) < p - 1
            wahl = 2 * nu - 1 < p
            s7 = p > 4 * sigma + 2
            h0 = (lam == 2) and t_ok and ly and wahl
            h1 = h0 and s7
            print(f"  {name}: lam={lam}, nu={nu}, cop={cop}, minT={mn_str}, T={t_ok}, ns={ns}, N={N}, Y={ly}, Wahl={wahl}, sig={sigma}, sigOK={s7}, H0={h0}, H1={h1}")


def is_prime(n):
    return n >= 2 and all(n % d != 0 for d in range(2, int(n**0.5) + 1))


def check_thresholds():
    print("== Literatur-Schwellenwerte (exakt geprueft)")
    primes = [n for n in range(3, 200) if is_prime(n)]
    # 1. Hirschfeld-Thas Thm 4.4(i): k > q - sqrt(q)/4 + n - 1/4 for n=3, k=q=p
    ht_first = next(p for p in primes if 4 * 0 + p**0.5 > 11)
    # 2. Segre / Hirschfeld-Thas Thm 3.6(ii): p-1 > p - sqrt(p)/4 + 25/16
    seg_first = next(p for p in primes if 16 * (p**0.5 / 4) > 41)
    # 3. Voloch 1990: p-1 > 44p/45 + 8/9 <=> p > 85
    vol_first = next(p for p in primes if 45 * (p - 1) > 44 * p + 40)
    # 4. Ball-Lavrauw Thm 3: |A| >= p - sqrt(p) + 7/2
    bl_p_first = next(p for p in primes if 2 * p**0.5 >= 7)
    bl_pm1_first = next(p for p in primes if 2 * p**0.5 >= 9)
    # 5. Ball-Lavrauw Thm 1 condition (1) inside Thm 3 proof for p prime, t = floor(sqrt(p) - 3/2)
    cond1_ok = True
    for p in primes:
        if p < 23:
            continue
        t = int(p**0.5 - 1.5)
        assert 1 <= t < p  # so p^{floor(log_p t)} == 1
        # Check t + 2 <= (t+2)(t+1)/2 and (t+1)^2 < p - 1
        if not (t + 2 <= (t + 2) * (t + 1) // 2 and (t + 1) ** 2 < p - 1):
            cond1_ok = False
    # 6. Conic counts (p-2)*C(p-3, k-4)
    from math import comb
    con_counts = {
        (p, k): (p - 2) * comb(p - 3, k - 4)
        for p, k in [(7, 6), (7, 7), (11, 10), (11, 11), (13, 12), (13, 13), (17, 16)]
    }
    print(f"  HT Thm.4.4(i) p>=: {ht_first}")
    print(f"  HT Thm.3.6(ii) p>=: {seg_first}")
    print(f"  Voloch 1990 p>=: {vol_first}")
    print(f"  BL Thm.3 (k=p) p>=: {bl_p_first}, (k=p-1) p>=: {bl_pm1_first}")
    print(f"  BL Thm.3 Beweis-Bedingung (1) + Bezout (23<=p<200): {cond1_ok}")
    print(f"  Konische Zahlen (p-2)*C(p-3,k-4): {con_counts}")


def main():
    check_thresholds()
    check_lemma_p0()
    check_a4()


if __name__ == "__main__":
    main()
