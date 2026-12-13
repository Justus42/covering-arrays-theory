"""Exakte Kontrollen zu R3_TQ_ZT_ROBUST_CLAUDECODE.md (Z-T robust, periodisch, lineare Huelle).

Aufruf:  python3 -I zt_robust.py > zt_robust_out.txt
Nur Standardbibliothek. Alle Pruefungen sind ganzzahlig/rational exakt; Wurzelvergleiche
werden durch exakte Quadrierung entschieden (keine Gleitkomma-Toleranz). Gleitkommazahlen
erscheinen nur in der Ausgabe als Anzeige.

Koordinaten: V = F_q^(d+1), w = (z, x_1..x_d), H = {z = 0}, v = e_0, alpha(w) = z.
Spalten lambda_i = (1, c_i), i = 0..q, c_i in H paarweise verschieden, affin aufspannend.
W ist zulaessig, wenn W jede Nebenklasse jeder Paarebene P_ij = <lambda_i, lambda_j> trifft.
A = q^(d-1), delta = |W| - A, U0 = W cap H, O = W minus H, u = |O|.
"""
import itertools
import math
import random
from collections import Counter
from fractions import Fraction as Fr

# ---------------------------------------------------------------- Koerper


class GF:
    def __init__(self, q):
        self.q = q
        if q in (2, 3, 5, 7, 11, 13):
            self.add_t = [[(a + b) % q for b in range(q)] for a in range(q)]
            self.mul_t = [[(a * b) % q for b in range(q)] for a in range(q)]
            self.prime = True
        elif q == 4:  # F4 = F2[a]/(a^2+a+1), 2 = a, 3 = a+1
            self.add_t = [[a ^ b for b in range(4)] for a in range(4)]
            mt = [[0] * 4 for _ in range(4)]
            for a in range(4):
                for b in range(4):
                    x, y, c = a, b, 0
                    while y:
                        if y & 1:
                            c ^= x
                        y >>= 1
                        x <<= 1
                        if x & 4:
                            x ^= 7
                    mt[a][b] = c
            self.mul_t = mt
            self.prime = False
        else:
            raise ValueError(q)
        self.neg_t = [next(b for b in range(q) if self.add_t[a][b] == 0) for a in range(q)]
        self.inv_t = [None] + [next(b for b in range(q) if self.mul_t[a][b] == 1) for a in range(1, q)]

    def add(self, a, b):
        return self.add_t[a][b]

    def sub(self, a, b):
        return self.add_t[a][self.neg_t[b]]

    def mul(self, a, b):
        return self.mul_t[a][b]

    def dot(self, x, y):
        s = 0
        for a, b in zip(x, y):
            s = self.add_t[s][self.mul_t[a][b]]
        return s

    def vadd(self, x, y):
        return tuple(self.add_t[a][b] for a, b in zip(x, y))

    def vsub(self, x, y):
        return tuple(self.add_t[a][self.neg_t[b]] for a, b in zip(x, y))

    def vscale(self, t, x):
        return tuple(self.mul_t[t][a] for a in x)

    def normalize(self, x):
        a = next(t for t in x if t)
        return self.vscale(self.inv_t[a], x)

    def rank(self, rows):
        rows = [list(r) for r in rows]
        r = 0
        n = len(rows[0]) if rows else 0
        for col in range(n):
            piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            iv = self.inv_t[rows[r][col]]
            rows[r] = [self.mul_t[iv][a] for a in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col]:
                    f = rows[i][col]
                    rows[i] = [self.sub(a, self.mul_t[f][b]) for a, b in zip(rows[i], rows[r])]
            r += 1
        return r

    def nullspace(self, rows, n):
        """Basis von {g in F_q^n : <g, row> = 0 fuer alle rows}."""
        rows = [list(r) for r in rows]
        piv_cols = []
        r = 0
        for col in range(n):
            piv = next((i for i in range(r, len(rows)) if rows[i][col]), None)
            if piv is None:
                continue
            rows[r], rows[piv] = rows[piv], rows[r]
            iv = self.inv_t[rows[r][col]]
            rows[r] = [self.mul_t[iv][a] for a in rows[r]]
            for i in range(len(rows)):
                if i != r and rows[i][col]:
                    f = rows[i][col]
                    rows[i] = [self.sub(a, self.mul_t[f][b]) for a, b in zip(rows[i], rows[r])]
            piv_cols.append(col)
            r += 1
        free = [c for c in range(n) if c not in piv_cols]
        basis = []
        for fc in free:
            g = [0] * n
            g[fc] = 1
            for i, pc in enumerate(piv_cols):
                g[pc] = self.neg_t[rows[i][fc]]
            basis.append(tuple(g))
        return basis

    def span(self, basis, n):
        out = set()
        for coeffs in itertools.product(range(self.q), repeat=len(basis)):
            v = (0,) * n
            for c, b in zip(coeffs, basis):
                if c:
                    v = self.vadd(v, self.vscale(c, b))
            out.add(v)
        return out

# ---------------------------------------------------------------- exakte Charaktersummen (q = 3, 4)


def char_val(K, a):
    """Exakter Wert von chi(a): q=3 als (x, y) = x + y*omega; q=4 reell (+-1, 0)."""
    if K.q == 3:
        return ((1, 0), (0, 1), (-1, -1))[a]
    if K.q == 4:
        tr = K.add(a, K.mul(a, a))  # Spur F4 -> F2: a + a^2
        return (1 if tr == 0 else -1, 0)
    raise ValueError


def abs2_sum(K, values_with_weights):
    x = y = 0
    for a, w in values_with_weights:
        cx, cy = char_val(K, a)
        x += w * cx
        y += w * cy
    return x * x - x * y + y * y if K.q == 3 else x * x


def sqrt_le_sum(a, b, c):
    """Exakt: sqrt(a) <= sqrt(b) + sqrt(c) fuer ganze a, b, c >= 0."""
    t = a - b - c
    return t <= 0 or t * t <= 4 * b * c

# ---------------------------------------------------------------- Aufbau


class Setup:
    def __init__(self, q, d, C_pts):
        K = self.K = GF(q)
        self.q, self.d = q, d
        self.n = d + 1
        self.A = q ** (d - 1)
        self.C = [tuple(c) for c in C_pts]
        assert len(self.C) == q + 1 and len(set(self.C)) == q + 1
        self.lam = [(1,) + c for c in self.C]
        assert K.rank(self.lam) == self.n, "Spalten spannen V nicht auf"
        self.V = list(itertools.product(range(q), repeat=self.n))
        self.H = [w for w in self.V if w[0] == 0]
        self.Hs = list(itertools.product(range(q), repeat=d))
        self.pairs = list(itertools.combinations(range(q + 1), 2))
        # Paarebenen: Basis von P_ij^perp (d-1 Formen), Nebenklassenschluessel
        self.perp = {}
        for (i, j) in self.pairs:
            B = K.nullspace([self.lam[i], self.lam[j]], self.n)
            assert len(B) == d - 1
            self.perp[(i, j)] = B
        # Richtungen in H
        self.dir_of = {}
        for (i, j) in self.pairs:
            self.dir_of[(i, j)] = K.normalize(K.vsub(self.C[i], self.C[j]))
        self.D = sorted(set(self.dir_of.values()))
        self.k = len(self.D)
        self.dir_perp = {nu: K.nullspace([nu], d) for nu in self.D}
        # Formen f in H* (alle), Klassenvertreter (normiert), Kollisionsdaten
        self.forms = self.Hs
        self.reps = [f for f in self.forms if any(f) and K.normalize(f) == f]
        self.fc = {}  # f -> Werte f(c_i)
        for f in self.forms:
            self.fc[f] = [K.dot(f, c) for c in self.C]

    def coset_key(self, ij, w):
        return tuple(self.K.dot(g, w) for g in self.perp[ij])

    def line_key(self, nu, x):
        return tuple(self.K.dot(g, x) for g in self.dir_perp[nu])

    def m_of(self, f):
        return sum(1 for nu in self.D if self.K.dot(f, nu) == 0)

    def N_of(self, f):
        vals = self.fc[f]
        return sum(1 for (i, j) in self.pairs if vals[i] == vals[j])

    def coll_pairs(self, f):
        vals = self.fc[f]
        return [(i, j) for (i, j) in self.pairs if vals[i] == vals[j]]

    def B_of(self, f):
        cnt = Counter(self.fc[f])
        return sorted(b for b, c in cnt.items() if c >= 2)

    def g_ext(self, f, beta):
        return (self.K.neg_t[beta],) + tuple(f)

    def admissible(self, W):
        for ij in self.pairs:
            if len({self.coset_key(ij, w) for w in W}) != self.A:
                return False
        return True


def greedy_complete(S, start, candidates, rng):
    """Greedy: ergaenze start durch Punkte aus candidates, bis alle Paar-Nebenklassen getroffen sind."""
    req = {}
    for ij in S.pairs:
        for w in S.V:
            req.setdefault((ij, S.coset_key(ij, w)), None)
    req_ids = {r: t for t, r in enumerate(req)}
    covered = [False] * len(req_ids)
    W = list(start)
    for w in W:
        for ij in S.pairs:
            covered[req_ids[(ij, S.coset_key(ij, w))]] = True
    cand = [w for w in candidates if w not in set(W)]
    cov_lists = {w: [req_ids[(ij, S.coset_key(ij, w))] for ij in S.pairs] for w in cand}
    gain = {w: sum(1 for t in cov_lists[w] if not covered[t]) for w in cand}
    while not all(covered):
        best = max(gain.values())
        assert best > 0, "Kandidaten reichen nicht"
        tops = [w for w in cand if gain[w] == best]
        w = rng.choice(tops)
        W.append(w)
        newly = [t for t in cov_lists[w] if not covered[t]]
        for t in newly:
            covered[t] = True
        newly = set(newly)
        cand.remove(w)
        del gain[w]
        for x in cand:
            gain[x] -= sum(1 for t in cov_lists[x] if t in newly)
    return W


def random_flat(S, dim, rng, need_transversal=True, tries=20000):
    """Affiner Flat Z = x0 + Pi, dim Pi = dim, Pi nicht in H, Pi cap P_ij = 0 fuer alle Paare."""
    K = S.K
    for _ in range(tries):
        basis = [tuple(rng.randrange(S.q) for _ in range(S.n)) for _ in range(dim)]
        if K.rank(basis) < dim:
            continue
        if need_transversal and all(b[0] == 0 for b in basis):
            continue
        ok = all(K.rank(basis + [S.lam[i], S.lam[j]]) == dim + 2 for (i, j) in S.pairs)
        if not ok:
            continue
        x0 = tuple(rng.randrange(S.q) for _ in range(S.n))
        Pi = S.K.span(basis, S.n)
        Z = sorted({K.vadd(x0, p) for p in Pi})
        return basis, x0, Z
    return None

# ---------------------------------------------------------------- Pruefungen


def analyse(S, W, label, flats=()):
    K, q, d, A = S.K, S.q, S.d, S.A
    W = sorted(set(W))
    assert S.admissible(W), label
    Wset = set(W)
    U0 = [w[1:] for w in W if w[0] == 0]
    O = [w for w in W if w[0] != 0]
    N0, u = len(U0), len(O)
    delta = len(W) - A
    tau = (q - 1) * delta + u
    out = []
    out.append(f"== {label}: q={q} r={d+1} A={A} |W|={len(W)} delta={delta} N0={N0} u={u} k={S.k} tau={tau}")
    nlayers = len({w[0] for w in O})
    out.append(f"   Schichten mit Ausreissern ell={nlayers}")

    # --- Lemma 1 / Lemma B / iota, zeta je Paar
    R = {}
    for ij in S.pairs:
        cnt = Counter(S.coset_key(ij, w) for w in O)
        R[ij] = cnt
        allc = Counter(S.coset_key(ij, w) for w in W)
        E = {c: allc[c] - 1 for c in allc}
        assert len(allc) == A and min(E.values()) >= 0 and sum(E.values()) == delta
        # Lemma B
        zeta = sum(max(0, r - 1) for r in cnt.values())
        assert zeta <= delta
        # U0-Punkte in Nebenklassen mit Ausreisser
        nu = S.dir_of[ij]
        Ulines = Counter(S.line_key(nu, x) for x in U0)
        # Nebenklassenschluessel eines H-Punktes x = (0,x)
        uin = sum(1 for x in U0 if cnt.get(S.coset_key(ij, (0,) + x), 0) >= 1)
        assert uin + zeta <= delta
    out.append("   Lemma 1 (E>=0, Summe delta) und Lemma B (Summe (R-1)_+ + U0 in Ausreisser-Nebenklassen <= delta): PASS")

    # --- Lemma A und Identitaet Sum_f m X0 = A Sum_nu Sum_l G^2 (Klassenebene, exakt)
    sumG2 = {}
    for nu in S.D:
        lines = Counter(S.line_key(nu, x) for x in U0)
        nlines = A
        G2 = sum((c - 1) ** 2 for c in lines.values()) + (nlines - len(lines))
        mu = nlines - len(lines)
        assert u - delta <= mu <= u
        assert G2 <= (q - 1) * (delta - u + mu) + mu <= tau
        sumG2[nu] = G2
    # Klassenenergie Y0(f) = q * Sum_c U_f(c)^2 - N0^2
    Y0 = {}
    prof_U = {}
    for f in S.reps:
        pr = Counter(K.dot(f, x) for x in U0)
        prof_U[f] = pr
        Y0[f] = q * sum(v * v for v in pr.values()) - N0 * N0
    lhs = sum(S.m_of(f) * Y0[f] for f in S.reps) + S.k * (delta - u) ** 2
    rhs = A * sum(sumG2.values())
    assert lhs == rhs, (lhs, rhs)
    assert lhs <= A * S.k * tau
    out.append(f"   Lemma A (Sum G_nu^2 <= tau) und Sum_f m(f) X0(f) = A Sum_nu Sum G^2 = {rhs} <= A k tau = {A*S.k*tau}: PASS")

    # --- Tschebyschow fuer |J_h| = #{f != 0 : m(f) < h} (Satz R, Schritt 2), exakt
    mvals = [S.m_of(f) for f in S.forms if any(f)]
    hs = [h for h in range(1, S.k + 1) if S.k > q * h]
    for h in hs:
        J = sum(1 for m in mvals if m < h)
        assert Fr(J) <= Fr(q * A * S.k * (q - 1), (S.k - q * h) ** 2)
    assert min(mvals) >= 1
    out.append(f"   m(f) >= 1 fuer alle f != 0; Tschebyschow |J_h| <= qA k(q-1)/(k-qh)^2 fuer h in {hs}: PASS")

    # --- Satz-H-Identitaet fuer U0
    Mproj = len(S.reps)
    lhsH = sum(sum((Fr(pr[c]) - Fr(N0, q)) ** 2 for c in range(q)) for pr in prof_U.values())
    assert lhsH == A * N0 - Fr(N0 * N0, q)
    out.append("   Hyperebenen-Identitaet Sum_[f],a (U_f(a)-N0/q)^2 = A N0 - N0^2/q: PASS")

    # --- Lemma T (Starrheit) und Klassen-Ungleichung (*)
    nT = 0
    maxT = 0
    star_terms = 0
    iota_total = 0
    for ij in S.pairs:
        n_ij = len(R[ij])
        iota_total += A * n_ij - n_ij * n_ij
    sum_Yiota = 0
    for f in S.reps:
        Bf = S.B_of(f)
        profW = {}
        profO = {}
        for beta in Bf:
            g = S.g_ext(f, beta)
            pw = Counter(K.dot(g, w) for w in W)
            po = Counter(K.dot(g, w) for w in O)
            e = {c: pw[c] - A // q for c in range(q)}
            assert min(e.values()) >= 0 and sum(e.values()) == delta
            profW[beta] = e
            profO[beta] = po
        for b1, b2 in itertools.combinations(Bf, 2):
            diffO = [profO[b1][c] - profO[b2][c] for c in range(q)]
            diffE = [profW[b1][c] - profW[b2][c] for c in range(q)]
            assert diffO == diffE
            l1 = sum(abs(t) for t in diffO)
            assert l1 <= 2 * delta
            nT += 1
            maxT = max(maxT, l1)
        # (*) auf Klassenebene je kollidierendem Paar
        for ij in S.coll_pairs(f):
            beta = S.fc[f][ij[0]]
            g = S.g_ext(f, beta)
            prof_i = Counter()
            for key in R[ij]:
                # Wert von g auf der Nebenklasse: ueber einen Ausreisser dieser Klasse
                pass
            # direkt: Ausreisser nach Nebenklasse gruppieren
            seen = {}
            for w in O:
                key = S.coset_key(ij, w)
                if key not in seen:
                    seen[key] = K.dot(g, w)
            prof_i = Counter(seen.values())
            n_ij = len(seen)
            Yi = q * sum(v * v for v in prof_i.values()) - n_ij * n_ij
            sum_Yiota += Yi
            assert sqrt_le_sum(Y0[f], 4 * (q - 1) * delta * delta, Yi)
            star_terms += 1
    # jede Form f != 0 ist Vielfaches genau eines Vertreters; Klassensumme der iota-Energie
    assert sum_Yiota == iota_total, (sum_Yiota, iota_total)
    out.append(f"   Lemma T (Schichtprofile gleich bis auf e-Differenz, l1 <= 2 delta): {nT} Paare (f; beta, beta'), max l1 = {maxT} <= {2*delta}: PASS")
    out.append(f"   (*) Klassenebene sqrt(Y0) <= 2 sqrt(q-1) delta + sqrt(Y_iota): {star_terms} Terme PASS; "
               f"Sum Y_iota = Sum_ij (A n_ij - n_ij^2) = {iota_total} <= C(q+1,2) A u = {len(S.pairs)*A*u}")
    assert iota_total <= len(S.pairs) * A * u

    # --- (*) je Form, exakt fuer q = 3, 4
    if q in (3, 4):
        cnt_pf = 0
        lhs_sum = 0.0
        for f in S.forms:
            if not any(f):
                continue
            X0 = abs2_sum(K, [(K.dot(f, x), 1) for x in U0])
            for ij in S.coll_pairs(f):
                beta = S.fc[f][ij[0]]
                g = S.g_ext(f, beta)
                seen = {}
                for w in O:
                    key = S.coset_key(ij, w)
                    if key not in seen:
                        seen[key] = K.dot(g, w)
                I = abs2_sum(K, [(val, 1) for val in seen.values()])
                Wh = abs2_sum(K, [(K.dot(g, w), 1) for w in W])
                assert Wh <= delta * delta
                assert sqrt_le_sum(X0, 4 * delta * delta, I)
                cnt_pf += 1
            # Summe N(f) (sqrt X0 - 2 delta)_+^2 zur Anzeige
            t = max(0.0, X0 ** 0.5 - 2 * delta)
            lhs_sum += S.N_of(f) * t * t
        out.append(f"   (*) je Form exakt (q in {{3,4}}): {cnt_pf} Terme PASS; Anzeige Sum N(f)(sqrt X0 - 2delta)_+^2 = {lhs_sum:.1f} <= {iota_total}")

    # --- Bedingung 4: Scherpunkte
    shear = set()
    for w in O:
        z, x = w[0], w[1:]
        for c in S.C:
            shear.add(K.vsub(x, K.vscale(z, c)))
    U0set = set(U0)
    hit = len(U0set & shear)
    assert len(shear) <= (q + 1) * u and hit <= (q + 1) * delta
    out.append(f"   Bedingung 4: |Sigma(O)| = {len(shear)} <= (q+1)u = {(q+1)*u}, |U0 cap Sigma(O)| = {hit} <= (q+1) delta = {(q+1)*delta}: PASS")

    # --- flache Ausreisser
    for (basis, x0, Z) in flats:
        ZH = [z for z in Z if z[0] == 0]
        eps1 = len(ZH) + delta
        Ks = {}
        for (i, j) in S.pairs:
            psi = K.nullspace(list(basis) + [S.lam[i], S.lam[j]], S.n)
            assert len(psi) == 1
            psi = psi[0]
            phi = tuple(psi[1:])
            assert any(phi)
            lev = K.dot(psi, x0)
            # K_ij = {x in H : phi(x) = lev}
            c = sum(1 for x in U0 if K.dot(phi, x) == lev)
            assert c <= eps1, (c, eps1)
            # phi annulliert nu_ij
            assert K.dot(phi, S.dir_of[(i, j)]) == 0
            nphi = K.normalize(phi)
            levn = K.mul(K.inv_t[next(t for t in phi if t)], lev)
            Ks[(nphi, levn)] = Ks.get((nphi, levn), 0) + 1
        # Klassen mit Loechern
        per_class = Counter(nphi for (nphi, lev) in Ks)
        Ymin_ok = True
        lhs_fl = 0
        for nphi, e in per_class.items():
            # Y0 >= e (N0 - q eps1)^2 / (q - e)
            if N0 - q * eps1 > 0:
                bound = Fr(e * (N0 - q * eps1) ** 2, q - e)
                Ymin_ok &= Y0[nphi] >= bound
            lhs_fl += S.m_of(nphi) * Y0[nphi]
        assert Ymin_ok
        assert lhs_fl <= A * S.k * tau
        # Arc-Test fuer M = Bilder der Spalten in V/Pi
        Q = K.nullspace(basis, S.n)  # Formen auf V, die Pi annullieren -> Koordinaten von V/Pi
        mu = [tuple(K.dot(g, lam) for g in Q) for lam in S.lam]
        arc = all(K.rank([mu[a], mu[b], mu[c]]) == 3 for a, b, c in itertools.combinations(range(q + 1), 3))
        sum_m = sum(S.m_of(nphi) * cnt for nphi, cnt in per_class.items())
        # Sekanten von M in PG(2,q), s(nu) und Identitaet Sum_K m(phi_K) = Sum_nu s(nu)
        normals = set()
        for a, b in itertools.combinations(range(q + 1), 2):
            nb = K.nullspace([mu[a], mu[b]], 3)
            assert len(nb) == 1
            normals.add(K.normalize(nb[0]))
        assert len(normals) == len(Ks)
        s_tot = 0
        s_min = None
        for nu in S.D:
            pnu = tuple(K.dot(g, (0,) + nu) for g in Q)
            assert any(pnu)
            snu = sum(1 for nrm in normals if K.dot(nrm, pnu) == 0)
            s_tot += snu
            s_min = snu if s_min is None else min(s_min, snu)
        assert s_tot == sum_m, (s_tot, sum_m)
        if arc:
            assert 2 * s_min >= q - 1
        out.append(f"   Flach dim {len(basis)}: |Z|={len(Z)} |Z cap H|={len(ZH)}; |U0 cap K_ij| <= |Z cap H|+delta={eps1} fuer alle Paare: PASS; "
                   f"verschiedene Loch-Hyperebenen {len(Ks)}, Klassen {len(per_class)}, Sum_K m(phi_K) = {sum_m}, "
                   f"Sum_[phi] m Y0 = {lhs_fl} <= A k tau = {A*S.k*tau}; Sum_nu s(nu) = Sum_K m(phi_K): PASS, min s = {s_min}; M Bogen (arc): {arc}"
                   + (f", min s >= (q-1)/2: PASS" if arc else ""))
    return out, dict(delta=delta, u=u, N0=N0, A=A, ell=nlayers)


def floor_str(x, n):
    """Abgerundete Dezimalanzeige (Untergrenzen nie aufrunden)."""
    if isinstance(x, Fr):
        v = math.floor(x * 10 ** n)
    else:
        v = math.floor(x * 10 ** n)
    return f"{v / 10 ** n:.{n}f}"


def satz_R_bound(q, d, C0, C, h):
    """Explizite Schranke aus Satz R: u >= 2A/(q+1) * (lam - 4 C0 theta sqrt(gam lam))."""
    A = q ** (d - 1)
    D0 = C0 + C
    sig = 1 - (1 + C) / q
    lam = sig - (q + 1) * D0 / (2 * q * h)
    if h * D0 >= q * sig:
        return None
    gam = D0 / (sig * (1 - h * D0 / (q * sig)) ** 2)
    theta = (A / q ** 5) ** 0.5
    if lam <= 0:
        return 0.0
    val = lam - 4 * C0 * theta * (gam * lam) ** 0.5
    return max(0.0, val) * 2 * A / (q + 1)


def main():
    rng = random.Random(20261213)
    print("zt_robust.py, Seed 20261213")
    cases = [(3, 3), (4, 3), (5, 3), (4, 4), (5, 4), (7, 3)]
    for (q, d) in cases:
        K = GF(q)
        # Lage: zufaellige q+1 verschiedene Punkte, affin aufspannend
        while True:
            pts = set()
            while len(pts) < q + 1:
                pts.add(tuple(rng.randrange(q) for _ in range(d)))
            pts = sorted(pts)
            lam = [(1,) + p for p in pts]
            if K.rank(lam) == d + 1:
                break
        S = Setup(q, d, pts)
        print(f"\n######## q={q}, Rang r={d+1} (d={d}), A={S.A}, k={S.k} Richtungen, Lage C={pts}")
        runs = []
        # E: exakte Huelle (nur H)
        WE = greedy_complete(S, [], S.H, rng)
        runs.append(("E exakt (greedy in H)", WE, ()))
        # Z1: ein transversaler (d-2)-Flat, Rest in H
        fl = random_flat(S, d - 2, rng) if d - 2 >= 1 else None
        if fl:
            basis, x0, Z = fl
            WZ = greedy_complete(S, Z, S.H, rng)
            runs.append((f"Z1 ein Flat (Fable-Familie), dim {d-2}", WZ, (fl,)))
            fl2 = random_flat(S, d - 2, rng)
            if fl2:
                Z2 = sorted(set(Z) | set(fl2[2]))
                WZ2 = greedy_complete(S, Z2, S.H, rng)
                runs.append((f"Z2 zwei Flats, dim {d-2}", WZ2, (fl, fl2)))
        # R: zufaellige Ausreisser, Rest in H
        nout = max(1, S.A // q)
        Rset = set()
        while len(Rset) < nout:
            w = tuple(rng.randrange(q) for _ in range(d + 1))
            if w[0] != 0:
                Rset.add(w)
        WR = greedy_complete(S, sorted(Rset), S.H, rng)
        runs.append((f"R {nout} zufaellige Ausreisser", WR, ()))
        # G: greedy frei in V
        WG = greedy_complete(S, [], S.V, rng)
        runs.append(("G greedy frei in V", WG, ()))
        for lab, W, fls in runs:
            lines, info = analyse(S, W, lab, fls)
            print("\n".join(lines))
    # Bekannte Zeugen aus H-R (q = 3, q = 4), Lambda = id: z = Summe, x = erste d Eintraege
    print("\n######## bekannte Zeugen (H-R §4), Spalten c_i = e_i, c_d = 0")
    W3 = '0000 0012 0102 0201 0222 1002 1110 1221 2001 2022 2121 2211 2220'
    W4 = ('00033 00123 00231 00303 00312 00330 01001 01100 01111 01122 01133 01203 01313 02002 02013 02020 '
          '02121 02233 02323 03003 03113 03210 03223 03232 03311 10001 10023 10032 10111 10133 10221 10320 '
          '11011 11110 11202 11213 11231 11303 11321 12030 12113 12131 12201 12311 12322 12333 13031 13103 '
          '13112 13121 13200 13301 20013 20130 20200 20211 20222 20310 21012 21021 21030 21120 21223 21300 '
          '22000 22101 22110 22132 22220 22303 23010 23133 23230 23302 23320 23331 30030 30102 30223 30311 '
          '31013 31121 31200 31310 31332 32001 32133 32212 32313 32320 33022 33110 33213 33231 33303')
    for q, words, extra in ((3, W3, []), (3, W3, [(0, 0, t, (1 - t) % 3) for t in range(3)]), (4, W4, []),
                            (4, W4, [(0, 0, 0, t, t ^ 1) for t in range(4)])):
        K = GF(q)
        d = q
        C_pts = [tuple(int(i == j) for j in range(d)) for i in range(d)] + [(0,) * d]
        S = Setup(q, d, C_pts)
        T = [tuple(map(int, w)) for w in words.split()] + extra
        W = []
        for t in T:
            z = 0
            for a in t:
                z = K.add(z, a)
            W.append((z,) + t[:-1])
        lines, info = analyse(S, W, f"Zeuge q={q}, {len(extra)} Zusatzpunkte")
        print("\n".join(lines))
    # Satz R: explizite Schranke, nur Anzeige
    print("\n######## Satz R, explizite Schranke u >= (2A/(q+1))(lam_h - 4 C0 theta sqrt(gam_h lam_h)), Anzeige")
    for (q, d, C0, C, h) in [(10**4, 5, 1, 1, 20), (10**6, 5, 1, 1, 60), (10**8, 5, 2, 1.9, 300),
                             (10**8, 6, 0.05, 1, 300), (10**12, 6, 0.05, 1.9, 3000)]:
        b = satz_R_bound(q, d, C0, C, h)
        A = q ** (d - 1)
        print(f"   q={q:.0e} r={d+1} C0={C0} C={C} h={h}: u/(A/q) >= {floor_str(b/(A/q), 4)} (abgerundet)" if b is not None else "   -")
    # Rang 7, Grenzwert q -> unendlich (lam -> 1, gam -> C0 + C): Ausschluss genau wenn 2(1 - 4 C0 sqrt(C0 + C)) > C
    print("\n######## Rang 7, Grenzbereich q -> oo: Ausschluss falls 2(1 - 4 C0 sqrt(C0+C)) > C (exakte Bisektion in Fraction)")
    def ok7(C0, C):  # 2(1 - 4 C0 sqrt(D0)) > C  <=>  (2 - C) > 8 C0 sqrt(D0), quadriert bei 2 - C > 0
        return (2 - C) > 0 and (2 - C) ** 2 > 64 * C0 * C0 * (C0 + C)
    lo, hi = Fr(0), Fr(1)
    for _ in range(60):
        mid = (lo + hi) / 2
        if ok7(mid, 7 * mid):
            lo = mid
        else:
            hi = mid
    print(f"   KV-L periodisch-linear mit C = 7 C0: Ausschluss fuer C0 <= {floor_str(lo, 6)} (abgerundet; Rang 7, q >= q0)")
    for C in (Fr(0), Fr(1, 2), Fr(1), Fr(3, 2), Fr(19, 10)):
        lo, hi = Fr(0), Fr(1)
        for _ in range(60):
            mid = (lo + hi) / 2
            if ok7(mid, C):
                lo = mid
            else:
                hi = mid
        print(f"   C = {float(C):.2f}: Ausschluss fuer C0 <= {floor_str(lo, 6)} (abgerundet)")
    print("\nENDE: alle Pruefungen bestanden")


if __name__ == "__main__":
    main()
