#!/usr/bin/env python3
"""Independent verification of algebraic identities, bounds, and §4.2 helpers
for PR #883 (Lemma Z, corank 4, delta = 2: Hurdes A and B).
Pure Python 3 standard library; no code reused from scripts/fernziel/.
"""
import math
import random

def modinv(a, p):
    return pow(a % p, p - 2, p)

def is_qr(a, p):
    a %= p
    if a == 0:
        return False
    return pow(a, (p - 1) // 2, p) == 1

def proj_points(p, dim=3):
    pts = []
    if dim == 3:
        for b in range(p):
            for c in range(p):
                pts.append((1, b, c))
        for c in range(p):
            pts.append((0, 1, c))
        pts.append((0, 0, 1))
    elif dim == 4:
        for b in range(p):
            for c in range(p):
                for d in range(p):
                    pts.append((1, b, c, d))
        for c in range(p):
            for d in range(p):
                pts.append((0, 1, c, d))
        for d in range(p):
            pts.append((0, 0, 1, d))
        pts.append((0, 0, 0, 1))
    return pts

def free_forms(p):
    """Return list of (g0, g1, g2, is_generic) in P(H_0), where f_u(x)=x(g0+g1*x+g2*x^2)."""
    res = []
    for g in proj_points(p, 3):
        g0, g1, g2 = g
        ok = True
        for b in range(1, p):
            if (g0 + g1 * b + g2 * b * b) % p == 0:
                ok = False
                break
        if ok:
            is_gen = (g0 != 0 and g2 != 0)
            res.append((g0, g1, g2, is_gen))
    return res

def check_N_and_Psi(primes):
    print("=== 1. Explizite Formeln N_0 und Psi (unabhaengig berechnet) ===")
    for p in primes:
        ff = free_forms(p)
        specials = [(g0, g1, g2) for g0, g1, g2, gen in ff if not gen]
        generics = [(g0, g1, g2) for g0, g1, g2, gen in ff if gen]
        assert sorted(specials) == sorted([(1, 0, 0), (0, 1, 0), (0, 0, 1)])
        assert len(generics) == p * (p - 1) // 2
        # Check N_0 and Psi for all free forms (both generic and special)
        for g0, g1, g2 in generics:
            # Direct product N_0 = prod_{b=1}^{p-1} (g0*b + g1*b^2 + g2*b^3)
            N_dir = 1
            s0 = s1 = s2 = 0
            for b in range(1, p):
                val = (g0 * b + g1 * b * b + g2 * b * b * b) % p
                N_dir = (N_dir * val) % p
                inv = modinv(val, p)
                s0 = (s0 + b * inv) % p
                s1 = (s1 + b * b * inv) % p
                s2 = (s2 + b * b * b * inv) % p
            D = (g1 * g1 - 4 * g0 * g2) % p
            Q = (2 * g0 * g2 - g1 * g1) % p
            assert not is_qr(D, p)
            N_frm = (D * modinv(g0 * g2, p)) % p
            assert N_dir == N_frm, f"p={p} g={(g0,g1,g2)}: {N_dir} != {N_frm}"
            denom = modinv(g0 * g2 * D, p)
            psi_frm = ((g2 * Q * denom) % p, (g0 * g1 * g2 * denom) % p, (g0 * Q * denom) % p)
            assert (s0, s1, s2) == psi_frm, f"p={p} g={(g0,g1,g2)}: {(s0,s1,s2)} != {psi_frm}"
            # Euler identity g . Psi == -1 mod p
            assert (g0 * s0 + g1 * s1 + g2 * s2) % p == p - 1
        # Check special forms explicitly
        spec_psi = {}
        for g0, g1, g2 in specials:
            N_dir = 1
            s = [0, 0, 0]
            for b in range(1, p):
                val = (g0 * b + g1 * b * b + g2 * b * b * b) % p
                N_dir = (N_dir * val) % p
                inv = modinv(val, p)
                s[0] = (s[0] + b * inv) % p
                s[1] = (s[1] + b * b * inv) % p
                s[2] = (s[2] + b * b * b * inv) % p
            spec_psi[(g0, g1, g2)] = (N_dir, tuple(s))
        assert spec_psi[(1, 0, 0)] == (p - 1, (p - 1, 0, 0))
        assert spec_psi[(0, 1, 0)] == (1, (0, p - 1, 0))
        assert spec_psi[(0, 0, 1)] == (p - 1, (0, 0, p - 1))
        print(f"p={p:2d}: |F|={len(ff):3d} (3 Sonder + {len(generics):3d} gen.); N_0 und Psi exakt OK; Sonder-Psi OK")

def check_Z_structure(primes):
    print("=== 2. Ausnahmemenge Z: Sonderformen, generischer Teil, Geradenschnitt ===")
    for p in primes:
        ff = free_forms(p)
        # Precompute Psi for all free forms
        psi_map = []
        for g0, g1, g2, gen in ff:
            s0 = s1 = s2 = 0
            for b in range(1, p):
                val = (g0 * b + g1 * b * b + g2 * b * b * b) % p
                inv = modinv(val, p)
                s0 = (s0 + b * inv) % p
                s1 = (s1 + b * b * inv) % p
                s2 = (s2 + b * b * b * inv) % p
            psi_map.append((g0, g1, g2, gen, s0, s1, s2))
        all_v = proj_points(p, 3)
        max_spec = 0
        max_gen_non010 = 0
        gen_010 = 0
        max_total_Z = 0
        max_Z_line = 0
        for v in all_v:
            v0, v1, v2 = v
            Z = []
            nspec = 0
            ngen = 0
            for g0, g1, g2, gen, s0, s1, s2 in psi_map:
                lv = (v0 * g0 + v1 * g1 + v2 * g2) % p
                if lv == 0:
                    continue
                if ((v0 + lv * s0) % p == 0 and
                    (v1 + lv * s1) % p == 0 and
                    (v2 + lv * s2) % p == 0):
                    Z.append((g0, g1, g2))
                    if gen:
                        ngen += 1
                    else:
                        nspec += 1
            if nspec > max_spec:
                max_spec = nspec
            if v == (0, 1, 0):
                gen_010 = ngen
                assert nspec == 1
                expected = (p - 1) if (p % 4 == 3) else 0
                assert ngen == expected, f"p={p}: gen_010={ngen} != {expected}"
            else:
                if ngen > max_gen_non010:
                    max_gen_non010 = ngen
                if v0 != 0 and v2 != 0:
                    assert ngen <= 2
                else:
                    assert ngen == 0
            # Check collinearity of Z with all lines (only needed if len(Z) > max_Z_line)
            if len(Z) > max_total_Z:
                max_total_Z = len(Z)
            if len(Z) > max_Z_line:
                # Check all pairs of points in Z defining a line
                for i in range(len(Z)):
                    x0, x1, x2 = Z[i]
                    for j in range(i + 1, len(Z)):
                        y0, y1, y2 = Z[j]
                        # cross product = line equation
                        a0 = (x1 * y2 - x2 * y1) % p
                        a1 = (x2 * y0 - x0 * y2) % p
                        a2 = (x0 * y1 - x1 * y0) % p
                        cnt = sum(1 for z0, z1, z2 in Z if (a0 * z0 + a1 * z1 + a2 * z2) % p == 0)
                        if cnt > max_Z_line:
                            max_Z_line = cnt
        print(f"p={p:2d}: max|Z_spec|={max_spec} (<=1), max|Z_gen| (v!=010)={max_gen_non010}, "
              f"|Z_gen(0,1,0)|={gen_010:2d}, max|Z|={max_total_Z:2d} (<=p={p}), max|Z cap L|={max_Z_line} (<=3)")

def check_kappa_bounds(max_k=16):
    print("=== 3. Punktweise Ausnahmenschranken (§2.2, bis kappa=16) ===")
    # Enumerate integer vectors of sum 0 and sum of squares == k (up to permutation/signs)
    def gen_partitions(rem_k, max_abs, cur_sum, cur):
        if rem_k == 0:
            if cur_sum == 0:
                yield list(cur)
            return
        for a in range(1, min(max_abs, math.isqrt(rem_k)) + 1):
            for sgn in (a, -a):
                if cur_sum + sgn == 0 and rem_k - a * a == 0:
                    yield cur + [sgn]
                elif rem_k - a * a > 0:
                    # quick feasibility: remaining sum abs <= rem_k - a*a
                    if abs(cur_sum + sgn) <= rem_k - a * a:
                        yield from gen_partitions(rem_k - a * a, a, cur_sum + sgn, cur + [sgn])
    # Deduplicate by sorted tuple
    k4_mid_fail = False
    for k in range(4, max_k + 1, 2):
        # Better: generate non-increasing absolute values, assign signs
        def abs_parts(rem, max_a):
            if rem == 0:
                yield ()
                return
            for a in range(min(max_a, math.isqrt(rem)), 0, -1):
                for rest in abs_parts(rem - a * a, a):
                    yield (a,) + rest
        max_single = 0
        max_pair = 0
        max_pair_same = 0
        for part in abs_parts(k, math.isqrt(k)):
            # Check if signs summing to 0 exist
            n = len(part)
            def sign_ok(idx, s, chosen):
                if idx == n:
                    if s == 0:
                        m1 = max(abs(x) for x in chosen)
                        # distinct positions (add 0 if needed)
                        ext = list(chosen) + [0]
                        m2 = max(abs(ext[i] + ext[j]) for i in range(len(ext)) for j in range(i + 1, len(ext)))
                        m3 = max(abs(2 * x) for x in ext)
                        return (m1, m2, m3)
                    return None
                rem_sum = sum(part[idx + 1:])
                best = (0, 0, 0)
                for sgn in (1, -1):
                    ns = s + sgn * part[idx]
                    if abs(ns) <= rem_sum:
                        r = sign_ok(idx + 1, ns, chosen + [sgn * part[idx]])
                        if r is not None:
                            best = (max(best[0], r[0]), max(best[1], r[1]), max(best[2], r[2]))
                return best
            r = sign_ok(0, 0, [])
            if r is not None:
                max_single = max(max_single, r[0])
                max_pair = max(max_pair, r[1])
                max_pair_same = max(max_pair_same, r[2])
        assert max_single <= k // 2
        mp_all = max(max_pair, max_pair_same)
        assert mp_all <= k - 2
        assert mp_all <= k
        if mp_all > k // 2 + 1:
            raise AssertionError(f"k={k}: {mp_all} > {k//2+1}")
        if k == 4 and (k // 2 + 1 > k - 2):
            k4_mid_fail = True
    print(f"kappa=4..{max_k} gerade: |a|<=k/2 OK; |a+b|<=k-2 (X1) und <=k (X0) OK (auch fuer x=x');")
    print(f"  Hinweis zu §2.2: Zwischenterm k/2+1 <= k-2 bei k=4 verletzt (3 > 2): {k4_mid_fail}; Endschranke gilt wegen Eintraegen in {{-1,0,1}}.")

def check_radon_and_phi():
    print("=== 4. Radon-Identitaet (2.1) und Vektor-Summe / Phi (Vorzeichencheck) ===")
    rng = random.Random(20261230)
    for p in (5, 7):
        pts = [(x, y, z) for x in range(p) for y in range(p) for z in range(p)]
        # Build m as signed sum of 1-dimensional lines (each plane mass === 0 mod p) plus constant shifts
        # Simpler: choose p^2 points? Any sum of (c_i * 1_{line_i}) with sum c_i = p has total mass p^2 and every plane mass === 0 mod p!
        # Specifically pick p^2+2 random points with +1 and 2 with -1? Instead pick a random signed sum of lines so T holds exactly:
        # Line L = x0 + F_p * v has mass p, meets any plane in 0, 1, or p points (so mod p is 0 or 1).
        # To get plane mass === 0 mod p, take sum of 0-dim? Even simpler: any affine plane has mass p^2, take m = p * delta? No, want non-trivial m:
        # Take m = 1_S where S = cylinder? Better: random function with p | m(Pi) is generated by sum of signed 4-point parallelograms? No, sum of (p*1_{pt}) or any function supported on a plane with sum 0 mod p...
        # Actually, take 4 parallel-ish cylinders: m = sum_{i=1}^4 s_i * 1_{L_i} where sum s_i = p? No, take m = sum_{i=1}^k s_i * 1_{x_i + F_p*d_i} fails plane mod p.
        # In F_p^3, take ANY sum of 3D indicator functions of the form (1_P - 1_Q) doesn't preserve mod p.
        # Use a sum of indicators of (e_i + v_j) cube corners: f = prod_{j=1}^3 (1_{a_j} - 1_{b_j}) has plane mass 0 for ALL planes? No, only coordinate planes!
        # Best: take m = 1_W - 2*1_0? We can take m = random integer weighting of F_p^3 satisfying sum m = p^2 (Radon identity holds WITHOUT T!).
        m = {pt: rng.randint(-3, 5) for pt in pts}
        # Adjust (0,0,0) so sum m == p^2
        cur = sum(m.values())
        m[(0, 0, 0)] += p * p - cur
        assert sum(m.values()) == p * p
        forms = proj_points(p, 3)
        # Check exact rational Radon identity: sum_{u} (m({u=u(x)})/p - 1) == p*m(x) - 1
        # equivalently sum_u m({u=u(x)}) == p^2 * m(x) + (p+1)*p^2
        for x in pts[:25]:
            lhs = 0
            for u in forms:
                ux = (u[0] * x[0] + u[1] * x[1] + u[2] * x[2]) % p
                lhs += sum(val for pt, val in m.items() if (u[0] * pt[0] + u[1] * pt[1] + u[2] * pt[2]) % p == ux)
            rhs = p * p * m[x] + (p + 1) * p * p
            assert lhs == rhs
        # Also test vector sum = -V(u) on a genuine signed sum of 4 cylinders with sum m = p^2?
        # Wait: 1_cylinder(d_i) has mass p^2, and meets every plane NOT containing d_i in p points (0 mod p) and containing d_i in 0 or p^2 (0 mod p)!
        # So ANY signed sum of cylinders with coefficient sum = 1 has sum m = p^2, ALL plane masses === 0 mod p!
        # Let's check for 4 distinct directions d_1..d_4 = (b, b^2, b^3) for b=1,2,3,4!
        # Pick 4 random lines for a cylinder (Wait: a cylinder is a union of p parallel lines, i.e., pi_b^{-1}(B_b) with |B_b|=p)!
        # Better: pick a single line L_b (mass p) and multiply by p? No, pick a union of p parallel lines: S_b = {pt : pt - pi_b(pt) ...}, i.e., B_b is any p points in F_p^3/<d_b>.
        # Take m = 1_{C_1} + 1_{C_2} - 1_{C_3} (sum = 1, so sum m = p^2, and EVERY plane mass is === 0 mod p!).
        dirs = [(b % p, (b * b) % p, (b * b * b) % p) for b in (1, 2, 3, 4)]
        m_cyl = {pt: 0 for pt in pts}
        for coeff, d in zip((1, 1, -1), dirs[:3]):
            # Pick p distinct cosets of <d>
            cosets = set()
            while len(cosets) < p:
                pt = (rng.randrange(p), rng.randrange(p), rng.randrange(p))
                # canonical rep: subtract t*d to zero out first coord (since d[0]!=0)
                t = (pt[0] * modinv(d[0], p)) % p
                rep = ((pt[0] - t * d[0]) % p, (pt[1] - t * d[1]) % p, (pt[2] - t * d[2]) % p)
                cosets.add(rep)
            for rep in cosets:
                for t in range(p):
                    q = ((rep[0] + t * d[0]) % p, (rep[1] + t * d[1]) % p, (rep[2] + t * d[2]) % p)
                    m_cyl[q] += coeff
        # Shift so M_1 = 0? Not even needed if we use V(u) = sum m(x) x u(x)^{p-1}
        assert sum(m_cyl.values()) == p * p
        M1 = [sum(val * pt[i] for pt, val in m_cyl.items()) % p for i in range(3)]
        for u in forms:
            # Check p | m_cyl(Pi) and Radon identity in F_p
            masses = [0] * p
            vsums = [[0, 0, 0] for _ in range(p)]
            for pt, val in m_cyl.items():
                t = (u[0] * pt[0] + u[1] * pt[1] + u[2] * pt[2]) % p
                masses[t] += val
                for i in range(3):
                    vsums[t][i] = (vsums[t][i] + val * pt[i]) % p
            for t in range(p):
                assert masses[t] % p == 0
            # V(u) = sum m(x) x u(x)^{p-1}
            V = [sum(val * pt[i] * pow((u[0] * pt[0] + u[1] * pt[1] + u[2] * pt[2]) % p, p - 1, p)
                     for pt, val in m_cyl.items()) % p for i in range(3)]
            # Plane vector sum for {u = t} = M1 - V(u) (only if M_2=0..M_{p-1}=0; for cylinders M_2 need not vanish, so just test at t=0!)
            assert vsums[0] == [(M1[i] - V[i]) % p for i in range(3)]
        # Also test Phi = 1/p sum m(x) (u.x)^p mod p vs sum t * nu_t
        for u in forms[:20]:
            nu = [0] * p
            for pt, val in m_cyl.items():
                t = (u[0] * pt[0] + u[1] * pt[1] + u[2] * pt[2]) % p
                nu[t] += val
            nu = [v // p for v in nu]
            phi_from_nu = sum(t * nu[t] for t in range(p)) % p
            phi_from_padic = (sum(val * pow(u[0] * pt[0] + u[1] * pt[1] + u[2] * pt[2], p, p * p)
                                  for pt, val in m_cyl.items()) // p) % p
            assert phi_from_nu == phi_from_padic
        print(f"p={p}: Radon-Identitaet (25 Punkte), t=0-Vektorsumme M1-V(u) und Phi-Kongruenz (alle Zylinder) OK")

def rref_rank_mod(rows, ncols, p):
    rows = [list(r) for r in rows]
    r = 0
    for c in range(ncols):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] % p != 0:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = modinv(rows[r][c], p)
        rows[r] = [(x * inv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] != 0:
                fac = rows[i][c]
                rows[i] = [(rows[i][j] - fac * rows[r][j]) % p for j in range(ncols)]
        r += 1
    return r

def check_section42_helpers():
    print("=== 5. Satz B2 Hilfsaussagen (§4.2) ===")
    for p in (5, 7, 11):
        # (d) Line incidence matrix of AG(2, p): p*(p+1) lines, p^2 points
        pts = [(x, y) for x in range(p) for y in range(p)]
        idx = {pt: i for i, pt in enumerate(pts)}
        rows = []
        # non-vertical: y = a*x + b
        for a in range(p):
            for b in range(p):
                row = [0] * (p * p)
                for x in range(p):
                    row[idx[(x, (a * x + b) % p)]] = 1
                rows.append(row)
        # vertical: x = c
        for c in range(p):
            row = [0] * (p * p)
            for y in range(p):
                row[idx[(c, y)]] = 1
            rows.append(row)
        rk = rref_rank_mod(rows, p * p, p)
        nullity = p * p - rk
        assert rk == p * (p + 1) // 2
        assert nullity == p * (p - 1) // 2
        # Verify every monomial x^i y^j with i+j <= p-2 lies in the kernel
        for i in range(p - 1):
            for j in range(p - 1 - i):
                vec = [pow(x, i, p) * pow(y, j, p) % p for x, y in pts]
                for row in rows:
                    assert sum(row[t] * vec[t] for t in range(p * p)) % p == 0
        # Verify degree-sum vanishing: sum_{x in F_p^2} x^a y^b == 0 for ALL a+b <= 2p-4
        for a in range(2 * p - 3):
            for b in range(2 * p - 3 - a):
                s = sum(pow(x, a, p) * pow(y, b, p) for x, y in pts) % p
                assert s == 0
        # (e) Ordered triples of nonzero vectors in F_p^2 with sum_{i != j} e_i x e_j = 0
        #     (report both all ordered nonzero triples and strictly distinct triples)
        nz = [(x, y) for x in range(p) for y in range(p) if not (x == 0 and y == 0)]
        cnt_all = 0
        cnt_dist = 0
        noncol = 0
        per_line_all = {}
        per_line_dist = {}
        for i in range(len(nz)):
            x1, y1 = nz[i]
            for j in range(len(nz)):
                x2, y2 = nz[j]
                for k in range(len(nz)):
                    x3, y3 = nz[k]
                    c00 = (2 * (x1 * x2 + x1 * x3 + x2 * x3)) % p
                    c11 = (2 * (y1 * y2 + y1 * y3 + y2 * y3)) % p
                    c01 = (x1 * y2 + x2 * y1 + x1 * y3 + x3 * y1 + x2 * y3 + x3 * y2) % p
                    if c00 == 0 and c11 == 0 and c01 == 0:
                        cnt_all += 1
                        det12 = (x1 * y2 - x2 * y1) % p
                        det13 = (x1 * y3 - x3 * y1) % p
                        if det12 != 0 or det13 != 0:
                            noncol += 1
                        lk = (1, (y1 * modinv(x1, p)) % p) if x1 != 0 else (0, 1)
                        per_line_all[lk] = per_line_all.get(lk, 0) + 1
                        if i != j and i != k and j != k:
                            cnt_dist += 1
                            per_line_dist[lk] = per_line_dist.get(lk, 0) + 1
        assert noncol == 0
        assert len(per_line_all) == p + 1 and len(set(per_line_all.values())) == 1
        per_l_all = next(iter(per_line_all.values()))
        per_l_dist = next(iter(per_line_dist.values())) if per_line_dist else 0
        print(f"p={p:2d}: AG(2,p)-Geradencode Rang={rk}, Kern={nullity} (deg<=p-2 OK); "
              f"sum x^a y^b=0 (a+b<=2p-4) OK; sigma_2=0 Tripel={cnt_all} ({per_l_all}/Gerade), "
              f"davon paarw. versch.={cnt_dist} ({per_l_dist}/Gerade), nichtkollinear={noncol}")
    # Check 3*p*(p-1)/2 > p^2 + 2 for p >= 5
    for p in range(3, 50):
        if p >= 5:
            assert 3 * p * (p - 1) // 2 > p * p + 2
        else:
            assert 3 * p * (p - 1) // 2 <= p * p + 2
    print("Zahlung: 3*C(p,2) > p^2 + 2 genau fuer p >= 5 (p=3: 9 <= 11, p=5: 30 > 27).")

def check_hand_bounds():
    print("=== 6. Handschranken-Tabelle (PR #883 vs. verschaerft |Z|<=p, |G'|<=(9p-11)/2) ===")
    print("   p |   f | C/t0(PR) C/t0(sh) | C/t1 | C/t2 | D'/t0 | D'/t1")
    for p in (11, 13, 17, 19, 23, 29, 31):
        f = 3 + p * (p - 1) // 2
        phi = (p + 3) // 2
        Z_pr = p + 2
        Z_sh = p
        G_pr = (9 * p - 7) // 2
        G_sh = (9 * p - 11) // 2
        rs_c0_pr = G_pr + 2 * p + 2 + 2 * Z_pr + min(Z_pr, 4) + 4 * phi - 3
        rs_c0_sh = G_sh + 2 * p + 2 + 2 * Z_sh + min(Z_sh, 3) + 4 * phi - 3
        rs_c1 = p + 1 + 2 * Z_pr + 4 * phi - 6
        rs_c2 = Z_pr + 2 * phi - 3
        rs_d0 = 2 * p + 1 + 2 * Z_pr + 4 * phi
        rs_d1 = rs_c1
        # Verify closed forms from paper
        assert rs_c1 == 5 * p + 5
        assert rs_c2 == 2 * p + 2
        assert rs_d0 == 6 * p + 11
        print(f"  {p:2d} | {f:3d} | {f - rs_c0_pr:8d} {f - rs_c0_sh:8d} | {f - rs_c1:4d} | {f - rs_c2:4d} | {f - rs_d0:5d} | {f - rs_d1:5d}")

def check_nonpure_layers():
    print("=== 7. Gebaute nicht-reine delta=2-Schichten (p=13, 17) ===")
    for p in (13, 17):
        # Find a non-square d for imaginary chord V = <(1,0,d,0), (0,1,0,d)> (checks V cap <k_a, k_b> = 0!)
        d_ns = next(d for d in range(2, p) if not is_qr(d, p))
        # Safe plane 1: T_inf = {(0, 0, x, y)}
        planes = [
            ("T_inf", lambda x, y: (0, 0, x, y)),
            ("imag. Sehne", lambda x, y: (x, y, (d_ns * x) % p, (d_ns * y) % p)),
        ]
        for name, mk in planes:
            V_pts = [mk(x, y) for x in range(p) for y in range(p)]
            V_set = set(V_pts)
            assert len(V_set) == p * p
            # Verify (G) and (B) for V alone (delta=0)
            kvecs = [(1, a, (a * a) % p, (a * a * a) % p) for a in range(p)]
            for i in range(p):
                for j in range(i + 1, p):
                    ka, kb = kvecs[i], kvecs[j]
                    # Check V cap <ka, kb> = {0}
                    for s in range(p):
                        for t in range(p):
                            if s == 0 and t == 0:
                                continue
                            vec = tuple((s * ka[r] + t * kb[r]) % p for r in range(4))
                            assert vec not in V_set
            # Pick two distinct points z1, z2 not in V with (G) preserved
            # Simple choice: z1 = (1, 0, 0, 0) = k_0 (wait: check z1 + <ka> cap V empty), z2 = (1, 1, 1, 1) = k_1
            # Actually k_0 and k_1 are safe to add because V cap <k_a, k_b> = 0 guarantees
            # (k_0 + <k_a>) cap V empty for a != 0, and for a = 0 it contains 0 in V!
            # So pick z1, z2 from V? No, for non-pure z1, z2 in W = V cup {z1, z2}, we need z1, z2 NOT in V
            # and for ALL a, (z_i + <k_a>) cap V empty, AND z2 - z1 not in <k_a>.
            # Wait: since V is a 2-plane with V cap <k_a, k_b> = 0, a point z hits (z + <k_a>) cap V iff z in V + <k_a>!
            # So z_1, z_2 must be outside union_a (V + <k_a>)! Count: p * p^3 - overlaps = p^2 + p*(p^3 - p^2) = p^4 - ...
            # No! In F_p^4, |V + <k_a>| = p^3, pairwise intersections are V (size p^2)!
            # So |union_a (V + <k_a>)| = p^2 + p*(p^3 - p^2) = p^4 - p^3 + p^2, leaving p^3 - p^2 valid points!
            bad = set(V_set)
            for ka in kvecs:
                for v in V_pts:
                    for t in range(1, p):
                        bad.add(tuple((v[r] + t * ka[r]) % p for r in range(4)))
            # Pick z1 outside bad, then z2 outside bad cup (z1 + <ka>)
            z1 = None
            z2 = None
            rng = random.Random(100 * p + len(name))
            while z1 is None:
                cand = (rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p))
                if cand not in bad:
                    z1 = cand
            bad2 = set(bad)
            for ka in kvecs:
                for t in range(p):
                    bad2.add(tuple((z1[r] + t * ka[r]) % p for r in range(4)))
            while z2 is None:
                cand = (rng.randrange(p), rng.randrange(p), rng.randrange(p), rng.randrange(p))
                if cand not in bad2:
                    z2 = cand
            W = V_pts + [z1, z2]
            assert len(set(W)) == p * p + 2
            # Verify mu = 1_W - 1_{z1} - 1_{z2} == 1_V in every column c!
            # And check tau_c = 2, Lemma T, Phi == 0 on H_c, cost distribution, and Radon (2.1)
            all_u_H0 = proj_points(p, 3)
            costs_hist = {}
            defect_cols = 0
            for c in range(p):
                # Dual basis of H_c = k_c^perp: solve u0 + c*u1 + c^2*u2 + c^3*u3 = 0
                c2, c3 = (c * c) % p, (c * c * c) % p
                # Project V (since mu = 1_V) using u = (-(c*a1+c2*a2+c3*a3), a1, a2, a3)
                # Also verify z1, z2 in W give tau_c = 2 directly (trivial since z1, z2 in W).
                col_has_phi = False
                for a1, a2, a3 in all_u_H0:
                    a0 = (-(c * a1 + c2 * a2 + c3 * a3)) % p
                    bins = [0] * p
                    for w0, w1, w2, w3 in V_pts:
                        bins[(a0 * w0 + a1 * w1 + a2 * w2 + a3 * w3) % p] += 1
                    for b in bins:
                        assert b % p == 0
                    nu = [b // p for b in bins]
                    phi = sum(t * nu[t] for t in range(p)) % p
                    if phi != 0:
                        col_has_phi = True
                    cost = sum((v - 1) * (v - 1) for v in nu)
                    costs_hist[cost] = costs_hist.get(cost, 0) + 1
                if col_has_phi:
                    defect_cols += 1
            assert defect_cols == 0
            assert costs_hist == {0: p * (p * p + p), p * (p - 1): p}
            # Check Radon identity (2.1) on column c=0 at 10 points of A = E/<k_0>
            # (using mu = 1_V, which equals m_0 = 1_Y - 1_{y1} - 1_{y2} since z1, z2 in W)
            V_proj_set = {(w1, w2, w3) for _, w1, w2, w3 in V_pts}
            assert len(V_proj_set) == p * p
            for x in [(0, 0, 0), (1, 0, 0), (0, 1, 0), (0, 0, 1), next(iter(V_proj_set))]:
                mx = 1 if x in V_proj_set else 0
                rad = 0
                for a1, a2, a3 in all_u_H0:
                    t0 = (a1 * x[0] + a2 * x[1] + a3 * x[2]) % p
                    cnt = sum(1 for w1, w2, w3 in V_proj_set if (a1 * w1 + a2 * w2 + a3 * w3) % p == t0)
                    assert cnt % p == 0
                    rad += cnt // p - 1
                assert rad == p * mx - 1
            print(f"p={p:2d} {name:11s}: (B),(G), Lemma T OK ({p}/{p} Spalten); Defektspalten=0; tau_c=2; Kosten={dict(sorted(costs_hist.items()))}; Radon OK")

if __name__ == "__main__":
    check_N_and_Psi((7, 11, 13, 17, 19, 23))
    check_Z_structure((7, 11, 13, 17, 19))
    check_kappa_bounds(16)
    check_radon_and_phi()
    check_section42_helpers()
    check_hand_bounds()
    check_nonpure_layers()
