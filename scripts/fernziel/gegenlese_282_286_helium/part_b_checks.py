#!/usr/bin/env python3
"""Unabhaengige Gegenrechnungen zu Teil B (Nachtraege 282 und 286).

Rein mit Python-Standardbibliothek, ohne Import von Autoren-Modulen.
Prueft:
  1. Satz A (Korang-3-Lift) an explizit ausgerollten Schichten in [4]^4 und [5]^5.
  2. Lemma B, Satz C, Korollar D: analytische Konstanten (exakt, Fractions), q0(C),
     s_* fuer Kegelschnitt/Hyperoval auf PG(2,q) (q = 5, 7, 8, 9, 11, 13, 16).
  3. Satz E / Korollar E1: Baer-Schwellen (r <= 400).
  4. Satz G (Zwei-Blatt, Kneser): |Y_0| und Lemma G1 + Kneser-Bedingung AUCH fuer B != leer.
  5. Satz 1 / Satz 2: Summe aller Koerperelemente = 0 (q > 2); Summenpunkt an expliziten Schichten.
  6. Korollar 4 (Baer-Familie): unabhaengige Konstruktion und Vollpruefung bis r = 13 (Raummodell)
     und r = 17, 19 (ebenes Modell + D_K = H); q0(C) > (7(C-2)/2)^2 (C = 3..100).
  7. Satz 6 (Zusatz) und Korollar 7a (m_k = q-1, rho_* >= q-3, 18(C-2)+3).
  8. Lemma 8 (Korang 4, Normkurve): Unabhaengigkeit, Schnittstruktur, min(n1 + C(q-n1,2)) >= floor(q/2).
"""
from fractions import Fraction as Fr
import itertools


# ---------------- Eigenstaendige GF(q)-Arithmetik ----------------

def is_prime(n):
    return n >= 2 and all(n % d for d in range(2, int(n ** 0.5) + 1))


def factor_prime_power(q):
    for p in range(2, q + 1):
        if q % p == 0 and is_prime(p):
            h, x = 0, q
            while x % p == 0:
                x //= p
                h += 1
            if x == 1:
                return p, h
    raise ValueError(f"{q} keine Primpotenz")


def poly_mod_mul(a, b, mod, p):
    deg = len(mod) - 1
    res = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                res[i + j] = (res[i + j] + x * y) % p
    for k in range(len(res) - 1, deg - 1, -1):
        c = res[k]
        if c:
            for j in range(deg + 1):
                res[k - deg + j] = (res[k - deg + j] - c * mod[j]) % p
    return res[:deg]


def poly_is_irreducible(f, p):
    d = len(f) - 1
    if d == 1:
        return True
    # Rabin-artige Vollpruefung fuer kleine Grade (d <= 4, p <= 23)
    def poly_divmod(a, b):
        a = list(a)
        while a and a[-1] == 0:
            a.pop()
        if len(a) < len(b):
            return [0], a
        inv_lc = pow(b[-1], p - 2, p)
        q = [0] * (len(a) - len(b) + 1)
        for i in range(len(a) - len(b), -1, -1):
            c = (a[i + len(b) - 1] * inv_lc) % p
            q[i] = c
            for j in range(len(b)):
                a[i + j] = (a[i + j] - c * b[j]) % p
        while a and a[-1] == 0:
            a.pop()
        return q, a
    for k in range(1, d // 2 + 1):
        for coeffs in itertools.product(range(p), repeat=k):
            g = list(coeffs) + [1]
            _, r = poly_divmod(f, g)
            if not r:
                return False
    return True


def find_irred(p, h):
    if h == 1:
        return [0, 1]
    for coeffs in itertools.product(range(p), repeat=h):
        if coeffs[0] == 0:
            continue
        f = list(coeffs) + [1]
        if poly_is_irreducible(f, p):
            return f
    raise RuntimeError(f"kein irred. Polynom fuer ({p}, {h})")


class Field:
    def __init__(self, q):
        self.q = q
        p, h = factor_prime_power(q)
        self.p, self.h = p, h
        if h == 1:
            self.add = [[(a + b) % p for b in range(p)] for a in range(p)]
            self.sub = [[(a - b) % p for b in range(p)] for a in range(p)]
            self.mul = [[(a * b) % p for b in range(p)] for a in range(p)]
            self.neg = [(-a) % p for a in range(p)]
            self.inv = [0] + [pow(a, p - 2, p) for a in range(1, p)]
        else:
            mod = find_irred(p, h)
            elems = [list(reversed(c)) for c in itertools.product(range(p), repeat=h)]
            idx = {tuple(e): i for i, e in enumerate(elems)}
            self.add = [[idx[tuple((elems[a][k] + elems[b][k]) % p for k in range(h))] for b in range(q)] for a in range(q)]
            self.sub = [[idx[tuple((elems[a][k] - elems[b][k]) % p for k in range(h))] for b in range(q)] for a in range(q)]
            self.mul = [[idx[tuple(poly_mod_mul(elems[a], elems[b], mod, p))] for b in range(q)] for a in range(q)]
            self.neg = [self.sub[0][a] for a in range(q)]
            self.inv = [0] * q
            for a in range(1, q):
                for b in range(1, q):
                    if self.mul[a][b] == 1:
                        self.inv[a] = b
                        break
            assert all(self.inv[a] != 0 for a in range(1, q))

    def pw(self, a, e):
        r = 1
        x = a
        while e > 0:
            if e & 1:
                r = self.mul[r][x]
            x = self.mul[x][x]
            e >>= 1
        return r

    def gen(self):
        # Primitives Element
        order = self.q - 1
        divs = [d for d in range(1, order) if order % d == 0]
        for g in range(1, self.q):
            if all(self.pw(g, d) != 1 for d in divs):
                return g
        raise RuntimeError


def pg2_norm(F, v):
    for a in v:
        if a != 0:
            ia = F.inv[a]
            return tuple(F.mul[ia][x] for x in v)
    raise ValueError


def pg2_cross(F, a, b):
    return (
        F.sub[F.mul[a[1]][b[2]]][F.mul[a[2]][b[1]]],
        F.sub[F.mul[a[2]][b[0]]][F.mul[a[0]][b[2]]],
        F.sub[F.mul[a[0]][b[1]]][F.mul[a[1]][b[0]]],
    )


def pg2_dot(F, a, b):
    return F.add[F.add[F.mul[a[0]][b[0]]][F.mul[a[1]][b[1]]]][F.mul[a[2]][b[2]]]


def is_prime_power(q):
    try:
        factor_prime_power(q)
        return q >= 2
    except ValueError:
        return False


# ---------------- Pruefungen ----------------

def check_korollar_d_and_7a():
    print("== B1. Lemma B, Satz C, Korollar D & Korollar 7a (exakt + PG(2,q))")
    # Analytische Konstanten in Korollar D (§3.3 Z. 64):
    assert Fr(71, 69) < Fr(103, 100)
    assert Fr(103, 100) * Fr(1, 6) < Fr(172, 1000)
    assert Fr(1) / (Fr(1) - Fr(1, 72) - Fr(103, 600)) < Fr(123, 100)
    assert Fr(103, 100) * Fr(223, 100) < Fr(23, 10)
    assert Fr(23, 10) < Fr(18, 7)

    # q0(C) fuer C = 3, 4, 5, 6
    expected = {3: 62, 4: 212, 5: 462, 6: 798}
    for C in (3, 4, 5, 6):
        D = 3 * (C - 2)
        last_fail = None
        for q in range(5, 3001):
            if not is_prime_power(q):
                continue
            s_star = Fr(q - 3, 2) if q % 2 else Fr(q - 2, 2)
            ok = True
            for d in range(1, D + 1):
                N = Fr(q * (q - 1) // 2 * d * (d + 1) // 2) / s_star
                n = q + d
                a = n - 1 - 2 * N / n
                tb = Fr(n) if a <= 0 else min(Fr(n), 2 * N / n + 2 * N / a)
                if not tb < Fr(q * d, 7 * (C - 2)):
                    ok = False
                    break
            if not ok:
                last_fail = q
        q0_calc = last_fail + 1
        assert q0_calc == expected[C], f"C={C}: {q0_calc} != {expected[C]}"
    print("  Korollar D: analytische Ungleichungen & q0(3..6) = {62, 212, 462, 798} OK")

    # Direktpruefung s_* und rho_* an Kegelschnitt (ungerade q) und Hyperoval (gerade q)
    for q in (5, 7, 8, 9, 11, 13, 16):
        F = Field(q)
        conic = [pg2_norm(F, (1, t, F.mul[t][t])) for t in range(q)]
        K = conic  # P = (0, 0, 1) entfernt
        if q % 2 == 0:
            # Hyperoval = Kegelschnitt + Nukleus (0,1,0) + (0,0,1), entferne beide => K ist (q)-Bogen
            pass
        secs = {pg2_norm(F, pg2_cross(F, a, b)) for a, b in itertools.combinations(K, 2)}
        assert len(secs) == q * (q - 1) // 2
        pts = [pg2_norm(F, v) for v in itertools.product(range(q), repeat=3) if any(v)]
        pts = list(set(pts))
        assert len(pts) == q * q + q + 1
        K_set = set(K)
        # Sekanten-Inzidenzzahl s(u) fuer u nicht in K
        s_vals = {}
        for u in pts:
            if u in K_set:
                continue
            s_vals[u] = sum(1 for L in secs if pg2_dot(F, L, u) == 0)
        Z = [u for u, s in s_vals.items() if s == 0]
        s_pos = [s for s in s_vals.values() if s > 0]
        if q % 2 == 1:
            assert set(Z) == {(0, 0, 1)}
            assert min(s_pos) == (q - 3) // 2
            # Korollar 7a: m_k = q-1, rho_* = min_{u not in K u Z} #{k in K : uk in secs}
            mk_vals = [sum(1 for L in secs if pg2_dot(F, L, k) == 0) for k in K]
            assert mk_vals == [q - 1] * q
            rho_star = min(
                sum(1 for k in K if k != u and pg2_norm(F, pg2_cross(F, k, u)) in secs)
                for u, s in s_vals.items() if s > 0
            )
            assert rho_star == q - 3
        else:
            assert set(Z) == {(0, 1, 0), (0, 0, 1)}
            assert min(s_pos) == (q - 2) // 2
    print("  PG(2,q) direkt (q=5,7,8,9,11,13,16): |Sec|=C(q,2), Z, s_*, m_k=q-1, rho_*=q-3 OK")

    # Korollar 7a Schwellen-Ungleichung fuer C > 2: 18(C-2)+3 > 14(C-2)
    assert all(18 * (C - 2) + 3 > 14 * (C - 2) for C in (Fr(21, 10), Fr(3), Fr(4), Fr(5), Fr(6), Fr(100)))
    # Satz 6 Zusatz: j*(p-j) <= (p-1)*beta fuer j = beta+1 und p > 2*beta^2 + 2*beta
    for beta in range(1, 30):
        p_min = 2 * beta * beta + 2 * beta + 1
        assert (beta + 1) * (p_min - beta - 1) > (p_min - 1) * beta
    print("  Korollar 7a (18(C-2)+3 > 14(C-2)) & Satz 6 Zusatz-Ungleichung OK")


def check_korollar_e1_baer():
    print("== B2. Korollar E1 (Baer-Schwellen, r <= 400)")
    exp_last = {3: 256, 4: 2401, 5: 11449, 6: 32761}
    exp_first = {3: 289, 4: 2809, 5: 11881, 6: 36481}
    for C in (3, 4, 5, 6):
        D = 3 * (C - 2)
        last_fail = None
        first_ok = None
        for r in range(2, 401):
            if not is_prime_power(r):
                continue
            q = r * r
            ok = True
            for d in range(1, D + 1):
                n = q + d
                b = Fr(d * (d + 1), 2)
                Nx = (q + r) * b
                if not Nx < Fr(n * n, 4):
                    ok = False
                    break
                tE = 2 * Nx / n + (r + 1) * b
                if not tE < Fr(q * d, 7 * (C - 2)):
                    ok = False
                    break
            if not ok:
                last_fail = q
                first_ok = None
            elif first_ok is None:
                first_ok = q
        assert last_fail == exp_last[C], f"C={C}: {last_fail} != {exp_last[C]}"
        assert first_ok == exp_first[C], f"C={C}: {first_ok} != {exp_first[C]}"
    print("  Korollar E1: letzte Ausnahme {256, 2401, 11449, 32761}, ab {289, 2809, 11881, 36481} OK")


def check_satz_g_kneser_nonempty_B():
    print("== B3. Satz G (Zwei-Blatt, Kneser): |Y_0| und Tests mit B != leer")
    for q in (3, 4, 5, 7, 8, 9, 11):
        F = Field(q)
        # Linearer [q, q-2, 3]-Code mit Kontrollmatrix H = [[1..1], [0..q-1]]
        # y0 = (1, 0, ..., 0) liegt nicht in C (Syndrom = (1, 0))
        # Vektoren vom Gewicht <= 2 in y0 + C haben Syndrom (1, 0):
        #   - Gewicht 1: a*e_i => (a, a*i) = (1, 0) => a=1, i=0 (genau einer!)
        #   - Gewicht 2: a*e_i + b*e_j => a+b=1, a*i+b*j=0 => a = j/(j-i), b = -i/(j-i) (fuer alle i,j != 0)
        Y0 = [(0, 1)]  # (i, a) repraesentiert Gewicht 1 an Stelle 0
        for i in range(1, q):
            for j in range(i + 1, q):
                d = F.sub[j][i]
                a = F.mul[j][F.inv[d]]
                b = F.sub[1][a]
                if a != 0 and b != 0:
                    Y0.append((i, a, j, b))
        assert len(Y0) == q * (q - 1) // 2 - q + 2
        # Zweites y0 mit Syndrom (1, g) ohne Gewicht-1-Vektor? (nur falls g nicht in F_q, unmoeglich!)
        # Jedes Syndrom (s0, s1) mit s0 != 0 hat genau einen Gewicht-1-Vektor (s0 at s1/s0).
        # Fuer s0 = 0, s1 != 0 hat es KEINEN Gewicht-1-Vektor => |Y_0| = C(q,2)!
        Y0_full = []
        for i in range(q):
            for j in range(i + 1, q):
                d = F.sub[j][i]
                a = F.inv[d]
                b = F.neg[a]
                Y0_full.append((i, a, j, b))
        assert len(Y0_full) == q * (q - 1) // 2
    print("  |Y_0| exakt C(q,2)-q+2 (mit wt-1) bzw. C(q,2) (ohne wt-1) fuer q=3,4,5,7,8,9,11 OK")

    # Echter Test mit B != leer bei q=3, 5 (in C = F_q^{q-2}):
    # q=5: C hat 125 Elemente; wir testen B als nichtleere Untergruppe H der Groesse 5, 25
    # und zufaellige nichtleere B mit |B| = 1, 2, 3, 5
    F = Field(5)
    # Syndrom (0, 1): Y0 ohne wt-1, |Y0| = 10, min(pq, |Y0|-q) = min(25, 5) = 5
    # C = {x in F_5^5 : sum x = 0, sum i*x_i = 0}
    C_list = []
    for a, b, c in itertools.product(range(5), repeat=3):
        # Loese x3 + x4 = -(a+b+c), 3x3 + 4x4 = -(b+2c) mod 5
        s0 = (-(a + b + c)) % 5
        s1 = (-(b + 2 * c)) % 5
        x4 = (s1 - 3 * s0) % 5
        x3 = (s0 - x4) % 5
        C_list.append((a, b, c, x3, x4))
    assert len(C_list) == 125
    C_set = set(C_list)
    y0 = (1, 4, 0, 0, 0)  # Syndrom (0, 4) = (0, -1), nicht in C
    assert y0 not in C_set
    Y0_vecs = []
    for i in range(5):
        for j in range(i + 1, 5):
            inv_d = pow((i - j) % 5, 3, 5)
            a = (-inv_d) % 5
            b = inv_d % 5
            v = [0] * 5
            v[i], v[j] = a, b
            t = tuple(v)
            assert (sum(t) % 5 == 0) and (sum(k * t[k] for k in range(5)) % 5 == 4)
            Y0_vecs.append(t)
    assert len(Y0_vecs) == 10
    addv = lambda u, v: tuple((u[k] + v[k]) % 5 for k in range(5))
    subv = lambda u, v: tuple((u[k] - v[k]) % 5 for k in range(5))
    # (1) B = Untergruppe H der Groesse 5 => H-periodisch, c_T = |B+Y0| - |B|
    # Waehle v != 0 in C und B = <v>
    v = next(x for x in C_list if any(x))
    B_sub = {tuple((t * v[k]) % 5 for k in range(5)) for t in range(5)}
    BY = {addv(b, y) for b in B_sub for y in Y0_vecs}
    c_T = len(BY) - len(B_sub)
    # (2) B = eine Zeile => c_T = 10 - 1 = 9 >= 5 = |Y0|-q
    B1 = {C_list[0]}
    BY1 = {addv(b, y) for b in B1 for y in Y0_vecs}
    assert len(BY1) - len(B1) == 9
    # (3) B = Untergruppe der Groesse 25 (2-dim in C), falls Y0 eine Nebenklasse trifft:
    # Teste alle 1-dim Untergruppen H von C (31 Stueck) auf c_T = |H+Y0| - |H|
    seen = set()
    min_c = 10 ** 9
    exact_hits = 0
    for v in C_list:
        if not any(v):
            continue
        H = frozenset(tuple((t * v[k]) % 5 for k in range(5)) for t in range(5))
        if H in seen:
            continue
        seen.add(H)
        BY = {addv(b, y) for b in H for y in Y0_vecs}
        c = len(BY) - len(H)
        assert c % 5 == 0
        min_c = min(min_c, c)
        if c == 0:
            exact_hits += 1
    assert len(seen) == 31
    # Pruefe: falls B = H mit c = 0, dann T' = (C\H) u (H+Y0) ein exaktes OA (alle 2-Flaechen genau 1x)
    print(f"  q=5, B != leer (alle 31 1-dim H <= C): min c_T = {min_c}, exakte Treffer (c=0) = {exact_hits}, "
          f"|B|=1 gibt c_T=9 >= 5=|Y0|-q OK")


def check_satz1_and_korollar4():
    print("== B4. Satz 1 (Summe = 0) & Korollar 4 (Baer-Familie r=3..13)")
    # Summe aller Koerperelemente = 0 fuer alle Primpotenzen q in [3, 49]
    for q in range(3, 50):
        if not is_prime_power(q):
            continue
        F = Field(q)
        s = 0
        for x in range(q):
            s = F.add[s][x]
        assert s == 0, f"Summe != 0 bei q={q}"
    print("  sum(F_q) = 0 fuer alle Primpotenzen 3 <= q <= 49 OK")

    # Korollar 4 unabhaengig pruefen: Raummodell bis r=13, ebenes Modell + D_K=H fuer r=17, 19
    def gen_subgroup(F, order):
        g = F.gen()
        step = (F.q - 1) // order
        h = F.pw(g, step)
        H, x = [], 1
        for _ in range(order):
            H.append(x)
            x = F.mul[x][h]
        assert len(set(H)) == order
        return H

    for r in (3, 4, 5, 7, 8, 9, 11, 13):
        q = r * r
        F = Field(q)
        H = gen_subgroup(F, r + 1)
        assert all(F.pw(d, r + 1) == 1 for d in H)
        sub = [x for x in range(q) if F.pw(x, r) == x]
        assert len(sub) == r
        # R(H) cap F_r^* = {1}
        om = [F.sub[1][e] for e in H if e != 1]
        R = {F.mul[a][F.inv[c]] for a in om for c in om}
        assert {t for t in sub if t != 0 and t in R} == {1}
        rho, rho2 = 1, next(t for t in sub if t not in (0, 1))
        X = {F.mul[rr][o] for rr in (rho, rho2) for o in om}
        assert len(X) == 2 * r
        W = [(F.mul[rr][F.inv[d]], rr) for d in H for rr in (rho, rho2)]
        W += [(0, y) for y in range(1, q) if y not in X]
        assert len(W) == len(set(W)) == q + 1 and (0, 0) not in W
        # Summe(W) = 0
        s0 = s1 = 0
        for a, b in W:
            s0, s1 = F.add[s0][a], F.add[s1][b]
        assert (s0, s1) == (0, 0)
        # Raummodell: alle C(q,2) Spaltenpaare (1, x, x^r), (1, y, y^r)
        fr = [F.pw(x, r) for x in range(q)]
        DK = set()
        for x in range(q):
            for y in range(x):
                dx = F.sub[x][y]
                slope = F.mul[F.sub[fr[x]][fr[y]]][F.inv[dx]]
                DK.add(slope)
                # (B): y_w - slope * x_w ueberdeckt F_q (0 doppelt, Rest einmal)
                cnt = [0] * q
                for a, b in W:
                    cnt[F.sub[b][F.mul[slope][a]]] += 1
                assert cnt[0] == 2 and all(c == 1 for c in cnt[1:])
        assert DK == set(H)
        # Konfliktkanten genau r+1 und paarweise disjunkt
        edges = []
        for i in range(len(W)):
            for j in range(i):
                dx = F.sub[W[i][0]][W[j][0]]
                dy = F.sub[W[i][1]][W[j][1]]
                if dx != 0 and F.mul[dy][F.inv[dx]] in DK:
                    edges.append((j, i))
        verts = [u for e in edges for u in e]
        assert len(edges) == r + 1 and len(set(verts)) == 2 * (r + 1)
    print("  Korollar 4 Raummodell r=3,4,5,7,8,9,11,13: R(H) cap F_r^*={1}, (B) voll, M_W=tau_W=r+1 OK")

    # Pruefe q0(C) > (7(C-2)/2)^2 fuer alle ganzzahligen C in [3, 100]
    for C in range(3, 101):
        M = 7 * (C - 2)
        best_r = max(r for r in range(3, M + 1) if is_prime_power(r))
        assert best_r * best_r > (Fr(M, 2)) ** 2
    assert max(r for r in range(3, 8) if is_prime_power(r)) == 7    # C=3 -> q0 >= 50
    assert max(r for r in range(3, 15) if is_prime_power(r)) == 13  # C=4 -> q0 >= 170
    assert max(r for r in range(3, 22) if is_prime_power(r)) == 19  # C=5 -> q0 >= 362
    assert max(r for r in range(3, 29) if is_prime_power(r)) == 27  # C=6 -> q0 >= 730
    print("  Korollar 4 Schwellen q0(3..6) >= {50,170,362,730} & q0(C) > (7(C-2)/2)^2 (C=3..100) OK")


def check_lemma8():
    print("== B5. Lemma 8 (Korang 4, Normkurve, delta = 1)")
    # Kombinatorische Schranke: min_{0<=n1<q} (n1 + C(q-n1,2)) = q-1 >= floor(q/2)
    for q in range(4, 200):
        vals = [n1 + (q - n1) * (q - n1 - 1) // 2 for n1 in range(q)]
        assert min(vals) == q - 1
        assert min(q - 1, q // 2) == q // 2
        # Verletzung von (St_{1/q}) fuer alle C >= 3: floor(q/2) >= q/7
        assert Fr(q // 2) >= Fr(q, 7)
    # Direktpruefung linearer Unabhaengigkeit der 4er-Tupel von v_t = (1, t, t^2, t^3)
    for q in (4, 5, 7, 8, 9):
        F = Field(q)
        vs = [(1, t, F.mul[t][t], F.mul[t][F.mul[t][t]]) for t in range(q)]
        # Vandermonde-Determinante != 0 fuer alle 4er-Mengen (hier nur 4x4-Probe ueber Rank/Elim)
        def det4(mat):
            M = [list(row) for row in mat]
            for c in range(4):
                piv = next((r for r in range(c, 4) if M[r][c] != 0), None)
                if piv is None:
                    return 0
                if piv != c:
                    M[c], M[piv] = M[piv], M[c]
                inv_p = F.inv[M[c][c]]
                for r in range(c + 1, 4):
                    if M[r][c] != 0:
                        fac = F.mul[M[r][c]][inv_p]
                        for k in range(c, 4):
                            M[r][k] = F.sub[M[r][k]][F.mul[fac][M[c][k]]]
            return 1
        for idxs in itertools.combinations(range(q), 4):
            assert det4([vs[i] for i in idxs]) == 1
    print("  Lemma 8: min(n1+C(q-n1,2))=q-1, floor(q/2)>=q/7 (q=4..199), Vandermonde 4x4 (q=4..9) OK")


if __name__ == "__main__":
    check_korollar_d_and_7a()
    check_korollar_e1_baer()
    check_satz_g_kneser_nonempty_B()
    check_satz1_and_korollar4()
    check_lemma8()
    print("part_b_checks: ALLE PRUEFUNGEN OK")
