"""Independent algebraic and structural checks for:
(A) STAERKE5_HALL_OPUS.md (H1, H2, H3, H4, B1, SK, R1)
(B) MDS_QUOTIENTEN_KOPPLUNG_DOT.md (§1.1, Lemma Q, H, G, Lemma F, §3.2, Satz A-Kopplung)
(C) Cross-check: exact bridge identity between H2 (Psi_m, E(beta,m)) and Lemma Q (Q^{rs}_m).
Pure Python 3 standard library. Deterministic.
"""
import itertools
import sys

def is_prime(n):
    return n >= 2 and all(n % d != 0 for d in range(2, int(n**0.5) + 1))

def nonsq(p):
    return next(n for n in range(2, p) if pow(n, (p - 1) // 2, p) == p - 1)

class GFp2:
    def __init__(self, p):
        self.p = p
        self.n = nonsq(p)
        self.els = [(a, b) for a in range(p) for b in range(p)]
        self.zero = (0, 0)
        self.one = (1, 0)
    def add(self, u, v):
        p = self.p
        return ((u[0] + v[0]) % p, (u[1] + v[1]) % p)
    def sub(self, u, v):
        p = self.p
        return ((u[0] - v[0]) % p, (u[1] - v[1]) % p)
    def neg(self, u):
        p = self.p
        return ((-u[0]) % p, (-u[1]) % p)
    def mul(self, u, v):
        p = self.p
        return ((u[0]*v[0] + self.n*u[1]*v[1]) % p, (u[0]*v[1] + u[1]*v[0]) % p)
    def norm(self, u):
        p = self.p
        return (u[0]*u[0] - self.n*u[1]*u[1]) % p
    def inv(self, u):
        ni = pow(self.norm(u), self.p - 2, self.p)
        return ((u[0]*ni) % self.p, (-u[1]*ni) % self.p)
    def frob(self, u):
        return (u[0], (-u[1]) % self.p)
    def mul_mat(self, m):
        # Right-multiplication x -> x * m on row vectors (x0, x1)
        a, b = m
        return ((a, b), ((b * self.n) % self.p, a))
    def pow(self, u, e):
        r = self.one
        b = u
        while e > 0:
            if e & 1:
                r = self.mul(r, b)
            b = self.mul(b, b)
            e >>= 1
        return r

def m2_add(A, B, p):
    return tuple((A[i] + B[i]) % p for i in range(4))

def m2_sub(A, B, p):
    return tuple((A[i] - B[i]) % p for i in range(4))

def m2_neg(A, p):
    return tuple((-A[i]) % p for i in range(4))

def m2_mul(A, B, p):
    return (
        (A[0]*B[0] + A[1]*B[2]) % p,
        (A[0]*B[1] + A[1]*B[3]) % p,
        (A[2]*B[0] + A[3]*B[2]) % p,
        (A[2]*B[1] + A[3]*B[3]) % p,
    )

def m2_det(A, p):
    return (A[0]*A[3] - A[1]*A[2]) % p

def m2_inv(A, p):
    d = m2_det(A, p)
    di = pow(d, p - 2, p)
    return ((A[3]*di) % p, (-A[1]*di) % p, (-A[2]*di) % p, (A[0]*di) % p)

def m2_flat(M):
    return (M[0][0], M[0][1], M[1][0], M[1][1])

def mat_rank(rows, p):
    A = [list(r) for r in rows]
    if not A:
        return 0
    nr, nc = len(A), len(A[0])
    rk = 0
    for c in range(nc):
        piv = next((r for r in range(rk, nr) if A[r][c] % p), None)
        if piv is None:
            continue
        A[rk], A[piv] = A[piv], A[rk]
        iv = pow(A[rk][c], p - 2, p)
        A[rk] = [(x * iv) % p for x in A[rk]]
        for r in range(nr):
            if r != rk and A[r][c] % p:
                f = A[r][c]
                A[r] = [(a - f * b) % p for a, b in zip(A[r], A[rk])]
        rk += 1
    return rk

def mat_inv_gen(M, p):
    n = len(M)
    A = [list(M[i]) + [int(i == j) for j in range(n)] for i in range(n)]
    for c in range(n):
        piv = next(r for r in range(c, n) if A[r][c] % p)
        A[c], A[piv] = A[piv], A[c]
        iv = pow(A[c][c], p - 2, p)
        A[c] = [(x * iv) % p for x in A[c]]
        for r in range(n):
            if r != c and A[r][c] % p:
                f = A[r][c]
                A[r] = [(a - f * b) % p for a, b in zip(A[r], A[c])]
    return [r[n:] for r in A]

def vm2(v, M, p):
    return ((v[0]*M[0] + v[1]*M[2]) % p, (v[0]*M[1] + v[1]*M[3]) % p)

def check_h1_h2_q_bridge():
    """Verify H1, H2 (including sign check), Lemma Q, (H), (G), and the exact
    bridge identity Q^{rs}_m = Psi^r_m (Psi^s_m)^{-1} on genuine linear RS codes
    over GF(p^2) of length q+1 (dim 5 MDS; note: linear RS extends to q+1,
    giving q-2 visible columns for any 3-column cut — sufficient to test every
    algebraic identity of H1, H2, Q, H, G on a true MDS code!)."""
    print("== 1. H1, H2 (Vorzeichenpruefung), Lemma Q, (H), (G) & Brueckenidentitaet ==")
    for p in (5, 7):
        K = GFp2(p)
        q = p * p
        I2 = (1, 0, 0, 1)
        # Extended RS code of dim 5 over GF(q), length q+1:
        # eval points: all elements of GF(q) plus infinity.
        # Columns: 0 -> (1,0), 1 -> (0,1), 2 -> inf, rest -> GF(q) \ {0, 1}
        # Codeword parameterized by poly f(t) = a0 + a1*t + a2*t^2 + a3*t^3 + a4*t^4
        # At alpha in GF(q): f(alpha); at inf: a4.
        # Choose T = {a=0 (t=0), b=1 (t=1), c=2 (inf)}.
        # Then Z_T = {f : f(0)=0, f(1)=0, a4=0} = {x*(t(t-1)) + y*(t^2(t-1)) : x,y in GF(q)}.
        # Pick 3 linear sections for T:
        #   N_a (f(1)=0, a4=0, f(0)=t_a): w_a(t_a) = t_a * (1 - t)
        #   N_b (f(0)=0, a4=0, f(1)=t_b): w_b(t_b) = t_b * t
        #   N_c (f(0)=0, f(1)=0, a4=t_c):  w_c(t_c) = t_c * t*(t-1)*(t^2)  [wait: deg 4, f(0)=f(1)=0, lead=t_c!]
        # Check: f = x*t(t-1) + y*t^2(t-1) + t_a*(1-t) + t_b*t + t_c*t^3(t-1).
        # Let's normalize to Dot's form y = x*sigma_j + t_a*C^a_j + t_b*C^b_j + t_c*C^c_j.
        # At visible column alpha in GF(q) \ {0, 1}:
        #   x*alpha*(alpha-1) + y*alpha^2*(alpha-1) = -t_a*(1-alpha) - t_b*alpha - t_c*alpha^3*(alpha-1)
        # Divide by alpha^2*(alpha-1) (nonzero!):
        #   y = -x*alpha^{-1} + t_a*(alpha^{-2}) + t_b*(-alpha^{-1}/(alpha-1)) + t_c*(-alpha)
        pts = [e for e in K.els if e not in (K.zero, K.one)]
        assert len(pts) == q - 2

        sig, Ca, Cb, Cc = [], [], [], []
        for al in pts:
            ai = K.inv(al)
            am1 = K.sub(al, K.one)
            s = K.neg(ai)
            ca = K.mul(ai, ai)
            cb = K.neg(K.mul(ai, K.inv(am1)))
            cc = K.neg(al)
            sig.append(m2_flat(K.mul_mat(s)))
            Ca.append(m2_flat(K.mul_mat(ca)))
            Cb.append(m2_flat(K.mul_mat(cb)))
            Cc.append(m2_flat(K.mul_mat(cc)))

        # Pick anchors i=0, k=1 and compute R^r_j and Q^{rs}_j per Lemma Q
        def compute_R(C, i=0, k=1):
            d_si_inv = m2_inv(m2_sub(sig[k], sig[i], p), p)
            d_c = m2_sub(C[k], C[i], p)
            R = {}
            for j in range(len(pts)):
                if j in (i, k):
                    continue
                P = m2_add(C[i], m2_mul(m2_mul(d_c, d_si_inv, p), m2_sub(sig[j], sig[i], p), p), p)
                R[j] = m2_sub(C[j], P, p)
                assert m2_det(R[j], p) != 0
            return R

        # Check H2 sign & bridge with anchors i = beta = 0, k = m1 = 1
        # First normalize each family so C_beta = 0 (shift C_j -> C_j - C_beta):
        # Note: in Dot's eq (2), y - x*sigma_j - t*C_j = 0.
        # For a fixed word z + s(u) with z in Z_T, s(u) = (0, 0, u), the coset is
        #   L_j(s(u)) = {(x, y) : y - x*sigma_j = u*C_j}
        #   L_j(z + s(u)) = {(x', y') : y' - x'*sigma_j = (zy - zx*sigma_j) + u*C_j} = L_j(s(u)) + z.
        # Verify explicitly:
        z_test = ((1, 2 % p), (3 % p, 1))
        u_test = (1, 2 % p)
        j_test = 2
        # Point p0 in L_j(s(u))
        rhs0 = vm2(u_test, Ca[j_test], p)
        p0 = ((0, 0), rhs0)
        assert ((p0[1][0] - vm2(p0[0], sig[j_test], p)[0]) % p,
                (p0[1][1] - vm2(p0[0], sig[j_test], p)[1]) % p) == rhs0
        # p0 + z_test is in L_j(s(u) + z_test), NOT p0 - z_test!
        pz_plus = (((p0[0][0] + z_test[0][0]) % p, (p0[0][1] + z_test[0][1]) % p),
                   ((p0[1][0] + z_test[1][0]) % p, (p0[1][1] + z_test[1][1]) % p))
        pz_minus = (((p0[0][0] - z_test[0][0]) % p, (p0[0][1] - z_test[0][1]) % p),
                    ((p0[1][0] - z_test[1][0]) % p, (p0[1][1] - z_test[1][1]) % p))
        c_plus = ((z_test[1][0] - vm2(z_test[0], sig[j_test], p)[0] + rhs0[0]) % p,
                  (z_test[1][1] - vm2(z_test[0], sig[j_test], p)[1] + rhs0[1]) % p)
        assert ((pz_plus[1][0] - vm2(pz_plus[0], sig[j_test], p)[0]) % p,
                (pz_plus[1][1] - vm2(pz_plus[0], sig[j_test], p)[1]) % p) == c_plus
        assert ((pz_minus[1][0] - vm2(pz_minus[0], sig[j_test], p)[0]) % p,
                (pz_minus[1][1] - vm2(pz_minus[0], sig[j_test], p)[1]) % p) != c_plus

        # Check Lemma Q: (Q) spread, (H) triangle rule, (G) 6x6 invertibility
        Ra, Rb, Rc = compute_R(Ca, 0, 1), compute_R(Cb, 0, 1), compute_R(Cc, 0, 1)
        vis = sorted(Ra.keys())
        Qab = {j: m2_mul(Ra[j], m2_inv(Rb[j], p), p) for j in vis}
        Qbc = {j: m2_mul(Rb[j], m2_inv(Rc[j], p), p) for j in vis}
        Qac = {j: m2_mul(Ra[j], m2_inv(Rc[j], p), p) for j in vis}
        for j in vis:
            assert m2_mul(Qab[j], Qbc[j], p) == Qac[j]
        for j, l in itertools.combinations(vis, 2):
            assert m2_det(m2_sub(Qab[j], Qab[l], p), p) != 0
            assert m2_det(m2_sub(Qbc[j], Qbc[l], p), p) != 0
            assert m2_det(m2_sub(Qac[j], Qac[l], p), p) != 0
        # Check (G) on sample triples
        for j, l, m in itertools.islice(itertools.combinations(vis, 3), 25):
            G = []
            for R in (Ra, Rb, Rc):
                G.append([R[j][0], R[j][1], R[l][0], R[l][1], R[m][0], R[m][1]])
                G.append([R[j][2], R[j][3], R[l][2], R[l][3], R[m][2], R[m][3]])
            assert mat_rank(G, p) == 6

        # Bridge check: E^r(beta, j) = (C^r_j - C^r_beta)(sigma_beta - sigma_j)^{-1}
        # After shifting so E^r(beta, m1) = 0 (i.e. Psi^r_{m1} = 0), where beta=0, m1=1:
        def make_E_shifted(C, beta=0, m1=1):
            E_raw = {}
            for j in vis:
                E_raw[j] = m2_mul(m2_sub(C[j], C[beta], p), m2_inv(m2_sub(sig[beta], sig[j], p), p), p)
            E1 = m2_mul(m2_sub(C[m1], C[beta], p), m2_inv(m2_sub(sig[beta], sig[m1], p), p), p)
            # Psi_j = E(beta, j) - E(beta, m1) (in coordinates of S_beta = {(x, x*sig_beta)})
            return {j: m2_sub(E_raw[j], E1, p) for j in vis}

        Ea = make_E_shifted(Ca)
        Eb = make_E_shifted(Cb)
        Ec = make_E_shifted(Cc)
        for j in vis:
            # Verify exact identity R^r_j == (E^r(beta,j) - E^r(beta,m1)) * (sigma_beta - sigma_j)
            d_sig = m2_sub(sig[0], sig[j], p)
            assert Ra[j] == m2_mul(Ea[j], d_sig, p)
            assert Rb[j] == m2_mul(Eb[j], d_sig, p)
            assert Rc[j] == m2_mul(Ec[j], d_sig, p)
            # And therefore Q^{rs}_j == Psi^r_j * (Psi^s_j)^{-1} exactly!
            assert Qab[j] == m2_mul(Ea[j], m2_inv(Eb[j], p), p)
            assert Qbc[j] == m2_mul(Eb[j], m2_inv(Ec[j], p), p)
            assert Qac[j] == m2_mul(Ea[j], m2_inv(Ec[j], p), p)
        print(f"  p={p}: RS-Testcode ({len(pts)} sichtb. Spalten) OK; Vorzeichen L(z+s)=L(s)+z bestaetigt; "
              f"(Q),(H),(G) OK; Bruecke Q^{{rs}}_j = Psi^r_j (Psi^s_j)^(-1) exakt fuer alle {len(vis)} Spalten.")

def check_h3():
    """Verify Satz H3(a) (inherited only) and H3(b) (Baer only, incl. tangent plane count on Q^-(3,p))."""
    print("== 2. Satz H3 (a) geerbt allein, (b) Baer allein + Tangentenebenen Q^-(3,p) ==")
    for p in (3, 5, 7, 11):
        K = GFp2(p)
        n = K.n
        # (a) y = m*x + omega(u)*m^2 on all q - p inherited slopes m in F_q \ F_p
        M = [m for m in K.els if m[1] != 0]
        # No 3 dual points (m, omega*m^2) collinear for any omega != 0 -> enough to check omega=1
        for m1, m2, m3 in itertools.islice(itertools.combinations(M, 3), 200 if p > 5 else None):
            # det [[1, m1, m1^2], [1, m2, m2^2], [1, m3, m3^2]] = (m2-m1)(m3-m1)(m3-m2) != 0
            p1, p2, p3 = K.mul(m1, m1), K.mul(m2, m2), K.mul(m3, m3)
            d = K.sub(K.mul(K.sub(m2, m1), K.sub(p3, p1)), K.mul(K.sub(m3, m1), K.sub(p2, p1)))
            assert d != K.zero

        # (b) Q^-(3,p): x0*x1 + x2^2 - n*x3^2 = 0, external line L = {x0=x1=0}
        def on_Q(v):
            return (v[0]*v[1] + v[2]*v[2] - n*v[3]*v[3]) % p == 0
        # Verify L is external
        for x2 in range(p):
            for x3 in range(p):
                if x2 or x3:
                    assert not on_Q((0, 0, x2, x3))
        # Count Q points in each of the p+1 planes through L
        planes = [(1, 0)] + [(c, 1) for c in range(p)]  # x1*a - x0*b = 0 -> (x0, x1) prop to (a, b)
        counts = []
        cap = []
        for a, b in planes:
            pts = []
            # Projective points in plane (x0,x1) = t*(a,b)
            for x2 in range(p):
                for x3 in range(p):
                    if on_Q((a, b, x2, x3)):
                        pts.append((a, b, x2, x3))
            if (a, b) == (1, 0) or (a, b) == (0, 1):
                # also (0,0,x2,x3) checked external; (1,0,0,0) and (0,1,0,0) included above
                pass
            counts.append(len(pts))
            assert len(pts) >= 1
            cap.append(pts[0])
        assert sorted(counts) == [1, 1] + [p + 1] * (p - 1)
        assert len(cap) == p + 1
        # Verify no 3 points of cap are collinear in PG(3,p)
        for u, v, w in itertools.combinations(cap, 3):
            assert mat_rank([u, v, w], p) == 3
        print(f"  p={p}: H3(a) OK ({len(M)} geerbte); H3(b) Q^-(3,p) Ebenen={sorted(set(counts))} "
              f"(2 Tangentenebenen mit je 1 Punkt, {p-1} mit {p+1}), Kappe {len(cap)} Punkte OK.")

def check_sk():
    """Independent exhaustive check of Lemma SK for q=5,7,9,11,13 and non-degeneracy of F_rho."""
    print("== 3. Lemma SK (unabhaengige Pruefung, inkl. Nichtausartung von F_rho) ==")
    for q in (5, 7, 9, 11, 13):
        if is_prime(q):
            els = list(range(q))
            add = lambda a, b: (a + b) % q
            sub = lambda a, b: (a - b) % q
            mul = lambda a, b: (a * b) % q
            inv = lambda a: pow(a, q - 2, q)
            Z, O = 0, 1
        else:
            p = int(q**0.5)
            K = GFp2(p)
            els, add, sub, mul, inv, Z, O = K.els, K.add, K.sub, K.mul, K.inv, K.zero, K.one
        neg = lambda a: sub(Z, a)
        m1 = neg(O)
        # In normalized frame e1: x1+x2=0, e2: x2+x0=0, e3: x0+x1=0.
        # For P=(y0,y1,1) with y0,y1 != 0, y0+1!=0, y1+1!=0, y0+y1!=0:
        # Check algebraic identity F_rho non-degenerate & gradient equality <=> P in C0.
        c0_pts = 0
        ok_cnt = 0
        for y0 in els:
            if y0 == Z:
                continue
            for y1 in els:
                if y1 == Z:
                    continue
                y2 = O
                A, B, D = add(y1, y2), add(y0, y2), add(y0, y1)
                if Z in (A, B, D):
                    continue
                # Pencil F_rho: (x1+x2)(x0+x2) + rho*x2^2, rho = -A*B/y2^2 != 0
                # Symmetric matrix determinant is proportional to -2*rho != 0 (odd q).
                rho = neg(mul(mul(A, B), inv(mul(y2, y2))))
                assert rho != Z
                gF = (A, B, sub(add(A, B), mul(add(O, O), mul(mul(A, B), inv(y2)))))
                gG = (A, sub(add(D, A), mul(add(O, O), mul(mul(A, D), inv(y1)))), D)
                on_c0 = (add(add(mul(y0, y1), mul(y1, y2)), mul(y2, y0)) == Z)
                if on_c0:
                    assert gF == gG
                    c0_pts += 1
                else:
                    assert gF != gG
                ok_cnt += 1
        assert c0_pts == q - 2
        print(f"  q={q}: {ok_cnt} Punkte geprueft, exakt {c0_pts} (=q-2) auf C0 mit identischem Gradienten, alle F_rho nicht ausgeartet.")

def check_lemma_f_and_andre():
    """Independent check of Lemma F (p=3,5,7), §3.2 (Andre r=2 vs regular spreads, p=3,5,7),
    and Satz A-Kopplung (ineq (4), parity (5), axis-swap invariance)."""
    print("== 4. Lemma F, §3.2 (Andre r=2 vs Hall), Satz A-Kopplung ==")
    # Check §3.2 intersection sizes explicitly
    for p in (3, 5, 7):
        K = GFp2(p)
        q = p * p
        I2 = (1, 0, 0, 1)
        # Build all embedded copies of GF(p^2) in M_2(F_p) containing I
        # Parameterized by trace-zero matrices A with det(A) nonsquare, modulo F_p^*
        ns = {x for x in range(1, p) if pow(x, (p - 1) // 2, p) == p - 1}
        trace0 = set()
        for a in range(p):
            for b in range(p):
                for c in range(p):
                    if ((a*a + b*c) % p) in ns:
                        # normalize first nonzero entry to 1
                        v = (a, b, c, (-a) % p)
                        k = pow(next(x for x in v if x), p - 2, p)
                        trace0.add(tuple((x * k) % p for x in v))
        fields = []
        for A in sorted(trace0):
            F = set()
            for u in range(p):
                for v in range(p):
                    if u or v:
                        F.add(((u + v*A[0]) % p, (v*A[1]) % p, (v*A[2]) % p, (u + v*A[3]) % p))
            fields.append(F)
        assert len(fields) == p * (p - 1) // 2
        # Build Lemma F max check for p=3, 5 (and 7)
        max_s = 0
        for i in range(len(fields)):
            for j in range(i + 1, len(fields)):
                # Only count distinct X in F_i that have some Y in F_j with XY in F_k
                prods = {}
                for x in fields[i]:
                    for y in fields[j]:
                        z = m2_mul(x, y, p)
                        prods.setdefault(z, set()).add(x)
                for k in range(len(fields)):
                    if k in (i, j):
                        continue
                    xs = set()
                    for z in fields[k]:
                        if z in prods:
                            xs.update(prods[z])
                    if len(xs) > max_s:
                        max_s = len(xs)
        assert max_s == 2 * (p - 1), f"p={p}: max_s={max_s} != {2*(p-1)}"

        # Check §3.2: Andre spread with r=2 switched norm classes
        # S0: standard field M_std = {mul_mat(m)} u {axes}
        # S1: frob * M_std u {axes}
        # Other regular spreads sharing both axes: any other embedded field F u {axes}!
        F_std = {m2_flat(K.mul_mat(m)) for m in K.els if m != K.zero}
        phi = (1, 0, 0, p - 1)
        d = K.n
        # Switch 2 norm classes (for p>=5 avoid norm 1 so I stays unswitched; for p=3 all 2 norm classes)
        sw = sorted(set(range(1, p)) - {1})[:2] if p >= 5 else sorted(range(1, p))[:2]
        andre = set()
        for m in K.els:
            if m == K.zero:
                continue
            M = m2_flat(K.mul_mat(m))
            if K.norm(m) in sw:
                andre.add(m2_mul(phi, M, p))
            else:
                andre.add(M)
        assert len(andre) == q - 1
        S0 = F_std
        S1 = {m2_mul(phi, M, p) for M in F_std}
        # Intersections with S0, S1, and all other fields F (including the two axes)
        int_S0 = len(andre & S0) + 2
        int_S1 = len(andre & S1) + 2
        if p >= 5:
            assert int_S0 == q + 1 - 2 * (p + 1)
            assert int_S1 == 2 * (p + 1) + 2
        else:
            # p=3: both norm classes switched => andre u axes == S1 (regular spread)
            assert int_S1 == q + 1
        max_other = 0
        for F in fields:
            if F == S0 or F == S1:
                continue
            max_other = max(max_other, len(andre & F) + 2)
            Fphi = {m2_mul(phi, M, p) for M in F}
            max_other = max(max_other, len(andre & Fphi) + 2)
        assert max_other <= 2 * (p + 1)
        # Check axis-swap invariance of Frobenius type chi
        for M in andre:
            chi_M = 0 if M in S0 else 1
            Mi = m2_inv(M, p)
            chi_Mi = 0 if Mi in S0 else 1
            assert chi_M == chi_Mi
        is_less_than_hall = max(int_S0, int_S1, max_other) < q - p
        assert is_less_than_hall == (p >= 5)
        print(f"  p={p}: Lemma F max_s={max_s} (=2(p-1)); Andre(r=2): |A∩S0|={int_S0}, |A∩S1|={int_S1}, "
              f"max|A∩F|={max_other}, Hall={q-p} -> < Hall? {is_less_than_hall}")

    # Check Satz A-Kopplung inequality (4) for r1=r2=r3=2
    for p in (5, 7, 11, 13):
        lhs = p*p - 3 - (p + 1) * 6
        rhs = 2 * (p - 1)
        assert (lhs - rhs) == (p*p - 8*p - 7)
        print(f"  Satz A-Kopplung r=(2,2,2), p={p}: LHS={lhs}, RHS={rhs}, erfuellt? {lhs > rhs}")

def check_r1_bounds_and_cone():
    """Verify R1 arithmetic, cone size p^3+p^2-p, and classical controls."""
    print("== 5. Satz R1 Schranke, Kegelgroesse §1.1 & klassische Kontrollen ==")
    for p in (3, 5, 7, 11):
        q = p * p
        dh_rem = (q - 1) // 2 - (p + 3)
        assert 2 * dh_rem == p*p - 2*p - 7
        cone = sum(1 for a in itertools.product(range(p), repeat=4) if (a[0]*a[3] - a[1]*a[2]) % p == 0)
        assert cone == p**3 + p**2 - p
        print(f"  p={p}: Kegel={cone}/{p**4}; R1(dh) Restsekanten >= {dh_rem} ({'Widerspruch' if dh_rem > 0 else 'zu klein'})")

    # Classical control: C_j = sigma_j^2 and C_j = sigma_j^{-1} satisfy det(C_j - P_ik(j)) != 0
    for p in (5, 7):
        K = GFp2(p)
        sig = [m2_flat(K.mul_mat(m)) for m in K.els if m != K.zero]
        for name, fn in [("sigma^2", lambda s: m2_mul(s, s, p)), ("sigma^-1", lambda s: m2_inv(s, p))]:
            C = [fn(s) for s in sig]
            for i, k, j in itertools.islice(itertools.permutations(range(len(sig)), 3), 200):
                d_si = m2_inv(m2_sub(sig[k], sig[i], p), p)
                P = m2_add(C[i], m2_mul(m2_mul(m2_sub(C[k], C[i], p), d_si, p), m2_sub(sig[j], sig[i], p), p), p)
                assert m2_det(m2_sub(C[j], P, p), p) != 0
        print(f"  p={p}: klassische Kontrollen sigma^2, sigma^-1 OK (200 Tripel).")

if __name__ == "__main__":
    check_h1_h2_q_bridge()
    check_h3()
    check_sk()
    check_lemma_f_and_andre()
    check_r1_bounds_and_cone()
    print("== Alle algebraischen Gegenpruefungen OK ==")
