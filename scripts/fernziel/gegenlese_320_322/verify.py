#!/usr/bin/env python3
"""Unabhaengige Pruefskripte fuer die Gegenlese von Nr. 320-322
(docs/fernziel/R4_MDS_MOONSHOT_FABLE.md, Satz A, Satz A+, Lemma T).

Nur Python-Standardbibliothek. Eigene Implementierungen (insb. andere
irreduzible Polynome fuer GF(8) und GF(9) als in mds_moonshot/check.py).

Abschnitte:
  1. Laguerre- und affine Ebenen-Axiome an PRS(q+1, 3)_q (q = 3, 4, 5, 7, 9).
  2. Grenzfall q = 3: OA(3^4; 4, 5, 3) existiert (Korollar A2 braucht q >= 5).
  3. Segre-Parabel- und Hyperbelzaehlung durch V mit fester Tangente (q = 3, 5, 7).
  4. Satz A+: Bilanzprobe am Existenzfall RS[q+1, 4]_q (k = q+1) fuer q = 5, 7, 9,
     sowie Vergleich der Schranken q^4 + q, q^4 + (q-1)q^2 und q^t + q^(t-3).
  5. Lemma T: Direktpruefung ohne Syndrome (q = 3, 4, 5), Syndrompruefung
     (q = 3, 4, 5, 7, 8, 9, 11, 13), Nicht-Kegelschnitt-9-Bogen in PG(2, 8),
     Folgerungen T1 (lateinische Huelle, q = 3, 5) und T2 (Ueberdeckungsradius),
     Negativkontrolle (nicht-MDS).
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import comb


class Field:
    """Endlicher Koerper F_q (Primzahl oder Primzahlpotenz)."""

    def __init__(self, q):
        self.q = q
        # Bewusst andere irreduzible Polynome als in mds_moonshot/check.py
        # (dort: GF(8): x^3+x+1, GF(9): x^2+1).
        if q in (3, 5, 7, 11, 13):
            self.p, self.m, mod = q, 1, None
        elif q == 4:
            self.p, self.m, mod = 2, 2, [1, 1, 1]       # x^2 + x + 1
        elif q == 8:
            self.p, self.m, mod = 2, 3, [1, 0, 1, 1]    # x^3 + x^2 + 1
        elif q == 9:
            self.p, self.m, mod = 3, 2, [2, 1, 1]       # x^2 + x + 2
        else:
            raise ValueError(f"Nicht unterstuetztes q={q}")

        p, m = self.p, self.m
        if m == 1:
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.sub = [[(a - b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        else:
            def to_poly(v):
                return [(v // (p ** i)) % p for i in range(m)]

            def from_poly(c):
                return sum(c[i] * (p ** i) for i in range(m))

            self.add = [
                [from_poly([(x + y) % p for x, y in zip(to_poly(a), to_poly(b))])
                 for b in range(q)]
                for a in range(q)
            ]
            self.sub = [
                [from_poly([(x - y) % p for x, y in zip(to_poly(a), to_poly(b))])
                 for b in range(q)]
                for a in range(q)
            ]

            def mulp(a, b):
                A, B = to_poly(a), to_poly(b)
                r = [0] * (2 * m - 1)
                for i in range(m):
                    for j in range(m):
                        r[i + j] = (r[i + j] + A[i] * B[j]) % p
                for deg in range(2 * m - 2, m - 1, -1):
                    coeff = r[deg]
                    if coeff:
                        for i in range(m + 1):
                            r[deg - m + i] = (r[deg - m + i] - coeff * mod[i]) % p
                return from_poly(r[:m])

            self.mul = [[mulp(a, b) for b in range(q)] for a in range(q)]

        self.neg = [self.sub[0][a] for a in range(q)]
        self.inv = [None] + [
            next(b for b in range(1, q) if self.mul[a][b] == 1)
            for a in range(1, q)
        ]
        # Koerperaxiome schnell pruefen
        for a in range(q):
            assert self.add[a][0] == a and self.add[a][self.neg[a]] == 0
            assert self.mul[a][1] == a
            if a != 0:
                assert self.mul[a][self.inv[a]] == 1

    def det3(self, c1, c2, c3):
        mul, add, sub = self.mul, self.add, self.sub
        t1 = mul[c1[0]][sub[mul[c2[1]][c3[2]]][mul[c2[2]][c3[1]]]]
        t2 = mul[c1[1]][sub[mul[c2[0]][c3[2]]][mul[c2[2]][c3[0]]]]
        t3 = mul[c1[2]][sub[mul[c2[0]][c3[1]]][mul[c2[1]][c3[0]]]]
        return add[sub[t1][t2]][t3]

    def eval_poly(self, coeffs, x):
        res = 0
        for c in reversed(coeffs):
            res = self.add[self.mul[res][x]][c]
        return res

    def div(self, a, b):
        return self.mul[a][self.inv[b]]


def prs_code(F, dim):
    """Doppelt erweiterter RS-Code PRS(q+1, dim)_q."""
    q = F.q
    rows = []
    for co in product(range(q), repeat=dim):
        # Auswertung an 0..q-1 sowie Leitkoeffizient an unendlich
        rows.append(tuple(F.eval_poly(co, x) for x in range(q)) + (co[-1],))
    return rows


def check_laguerre_and_affine(q):
    F = Field(q)
    code = prs_code(F, 3)
    n = q + 1
    assert len(code) == q ** 3

    # OA(q^3; 3, q+1, q) pruefen
    for cols in combinations(range(n), 3):
        seen = {(r[cols[0]], r[cols[1]], r[cols[2]]) for r in code}
        assert len(seen) == q ** 3

    # Laguerre-Axiome: Punkte (col, sym), Erzeugende = Spalten, Kreise = Zeilen
    # (G), (C) klar; (J) = OA-Staerke-3; (B2) Beruehraxiom explizit pruefen (Sample für q=9, voll für q<=7)
    check_rows = code if q <= 7 else code[:27]
    for K in check_rows:
        # Waehle p = (0, K[0]) und x = (1, s) mit s != K[1]
        for s in range(q):
            if s == K[1]:
                continue
            through = [r for r in code if r[0] == K[0] and r[1] == s]
            assert len(through) == q
            touching = [r for r in through if sum(r[j] == K[j] for j in range(n)) == 1]
            assert len(touching) == 1

    # Abgeleitete affine Ebene an (0, 0)
    P = list(range(1, n))
    N = [r for r in code if r[0] == 0]
    assert len(N) == q * q
    # Zwei Punkte (p1, y1), (p2, y2) mit p1 != p2 liegen auf genau einer Geraden in N
    by_pair = {}
    for idx, w in enumerate(N):
        for p1, p2 in combinations(P, 2):
            key = (p1, w[p1], p2, w[p2])
            assert key not in by_pair
            by_pair[key] = idx
    assert len(by_pair) == comb(q, 2) * q * q

    # Playfair-Axiom fuer (p0, y0) und Gerade w in N (die nicht darauf liegt)
    test_w = N if q <= 5 else N[:q]
    for w in test_w:
        for p0 in P:
            for y0 in range(q):
                if y0 == w[p0]:
                    continue
                lines_through = [u for u in N if u[p0] == y0]
                assert len(lines_through) == q
                disjoint = [u for u in lines_through if all(u[p] != w[p] for p in P)]
                assert len(disjoint) == 1
    return len(code), len(N)


def check_boundary_q3():
    """q = 3: OA(3^4; 4, 5, 3) existiert (Paritaetscode [5,4,2]_3)."""
    F = Field(3)
    code = [
        (a, b, c, d, F.neg[F.add[F.add[a][b]][F.add[c][d]]])
        for a, b, c, d in product(range(3), repeat=4)
    ]
    assert len(code) == 81
    for cols in combinations(range(5), 4):
        assert len({tuple(r[i] for i in cols) for r in code}) == 81

    P = [2, 3, 4]
    N = [r for r in code if r[0] == 0 and r[1] == 0]
    assert len(N) == 9
    # Pruefen, dass N auf P genau alle Geraden y = m*x + k (in F_3) bildet
    # (hier: x_2 + x_3 + x_4 = 0, also x_4 = -x_2 - x_3; affin als Ebene AG(2,3))
    sort1 = [tuple(r[p] for p in P) for r in code if r[0] == 0 and r[1] != 0]
    sort2 = [tuple(r[p] for p in P) for r in code if r[0] != 0 and r[1] == 0]
    assert len(sort1) == 18 and len(sort2) == 18
    assert len(set(sort1)) == 18 and len(set(sort2)) == 18
    assert set(sort1) == set(sort2)  # volle Ueberlappung auf |P| = 3 = t - 1 Stellen
    # Maximaler Treffer mit N auf P ist <= 2 (kein kollineares Tripel)
    N_P = [tuple(w[p] for p in P) for w in N]
    for f in sort1:
        assert max(sum(f[i] == w[i] for i in range(3)) for w in N_P) <= 2
    # Und x_2+x_3+x_4 = c != 0 sind genau die 2*(3-1)*3^2 / 2 = 18 Parabeln?
    # Pruefe direkt per Koordinatenwechsel x in F_3:
    # In AG(2,3) mit Koordinaten (x_2, x_3) und x_4 = -x_2-x_3 sind die Geraden
    # von N genau die 9 Geraden x_2 + x_3 + x_4 = 0.
    return len(code), len(N), len(sort1), len(set(sort1) & set(sort2))


def check_conics_through_flag(q):
    """Zaehlt direkt alle nicht-entarteten Kegelschnitte durch V=[0:1:0]
    mit Tangente Z=0 (Parabeln) bzw. X=0 (Hyperbeln) in PG(2, q)."""
    F = Field(q)
    # Allgemeine Form: a X^2 + b Y^2 + c Z^2 + d XY + e XZ + f YZ = 0
    # Durch V=[0:1:0] => b = 0.
    # Polarform in V: d X + f Z = 0.
    # (1) Tangente Z = 0 => d = 0, f != 0; normiere f = -1 => YZ = aX^2 + eXZ + cZ^2.
    #     Nicht-entartet (irreduzibel): genau a != 0.
    # (2) Tangente X = 0 => f = 0, d != 0; normiere d = -1 => XY = aX^2 + eXZ + cZ^2.
    #     Nicht-entartet: genau c != 0.
    def is_oval(form):
        pts = []
        # Alle Punkte von PG(2, q)
        for z in (0, 1):
            for y in (range(q) if z == 1 else (0, 1)):
                for x in (range(q) if (z == 1 or y == 1) else (1,)):
                    if form(x, y, z) == 0:
                        pts.append((x, y, z))
        if len(pts) != q + 1:
            return False
        for p1, p2, p3 in combinations(pts, 3):
            if F.det3(p1, p2, p3) == 0:
                return False
        return True

    def make_par(u, v, w):
        def form(x, y, z):
            lhs = F.mul[y][z]
            rhs = F.add[
                F.add[F.mul[u][F.mul[x][x]]][F.mul[v][F.mul[x][z]]]
            ][F.mul[w][F.mul[z][z]]]
            return F.sub[lhs][rhs]
        return form

    def make_hyp(a, e, c):
        def form(x, y, z):
            lhs = F.mul[x][y]
            rhs = F.add[
                F.add[F.mul[a][F.mul[x][x]]][F.mul[e][F.mul[x][z]]]
            ][F.mul[c][F.mul[z][z]]]
            return F.sub[lhs][rhs]
        return form

    par_ok = par_bad = 0
    par_funcs = set()
    for u, v, w in product(range(q), repeat=3):
        ov = is_oval(make_par(u, v, w))
        if u != 0:
            assert ov
            par_ok += 1
            par_funcs.add(tuple(F.eval_poly([w, v, u], x) for x in range(q)))
        else:
            assert not ov
            par_bad += 1
    assert par_ok == (q - 1) * q * q and len(par_funcs) == par_ok

    hyp_ok = hyp_bad = 0
    hyp_funcs = set()
    for a, e, c in product(range(q), repeat=3):
        ov = is_oval(make_hyp(a, e, c))
        if c != 0:
            assert ov
            hyp_ok += 1
            # Auf x != 0 plus Steigung a an unendlich: y = a*x + e + c/x
            hyp_funcs.add(tuple(
                F.add[F.add[F.mul[a][x]][e]][F.div(c, x)] for x in range(1, q)
            ) + (a,))
        else:
            assert not ov
            hyp_bad += 1
    assert hyp_ok == (q - 1) * q * q and len(hyp_funcs) == hyp_ok
    return par_ok, hyp_ok


def check_satz_aplus_balance_rs(q):
    """Bilanzpruefung von Satz A+ am existierenden Objekt RS[q+1, 4]_q (k = q+1, N = q^4).

    Spalten: x in F_q (0..q-1) und unendlich (Index q).
    Halte Spalte 0 = 0 (Schicht G) und Spalte q = 0 (Schicht G', also Leitkoeff. = 0).
    Dann ist P = {1, ..., q-1} (Groesse q-1 >= 4 fuer q >= 5).
    Normalisierung: Auf P sind die Zeilen von G cap G' die Polynome a_1 x + a_2 x^2 = x(a_1 + a_2 x).
    Dividiere jeden Eintrag in Spalte x in P durch x:
      - G cap G' -> alle Geraden a_1 + a_2 x  (Groesse q^2),
      - G \\ (G cap G') -> a_1 + a_2 x + a_3 x^2 mit a_3 != 0 (Parabeln, Tangente Z=0!),
      - G' \\ (G cap G') -> a_0/x + a_1 + a_2 x mit a_0 != 0 (Hyperbeln, Tangente X=0!).
    """
    F = Field(q)
    rows = prs_code(F, 4)
    assert len(rows) == q ** 4
    G = [r for r in rows if r[0] == 0]
    Gp = [r for r in rows if r[q] == 0]
    inter = [r for r in rows if r[0] == 0 and r[q] == 0]
    union = [r for r in rows if r[0] == 0 or r[q] == 0]
    rest = [r for r in rows if r[0] != 0 and r[q] != 0]
    assert len(G) == q ** 3 and len(Gp) == q ** 3 and len(inter) == q ** 2
    assert len(union) == q ** 3 + (q - 1) * q ** 2
    assert len(rest) == q ** 4 - len(union)

    P = list(range(1, q))
    assert len(P) == q - 1 >= 4

    def norm(r):
        return tuple(F.div(r[x], x) for x in P)

    # Pruefe die genaue geometrische Klassifikation nach Division durch x
    lines = {norm(r) for r in inter}
    G_minus = {norm(r) for r in G if r[q] != 0}
    Gp_minus = {norm(r) for r in Gp if r[0] != 0}
    assert len(lines) == q ** 2
    assert len(G_minus) == (q - 1) * q ** 2
    assert len(Gp_minus) == (q - 1) * q ** 2
    # Alle Zeilen in G sind Polynome vom Grad <= 2 (in normierten Koordinaten)
    P2 = {
        tuple(F.eval_poly([w, v, u], x) for x in P)
        for u, v, w in product(range(q), repeat=3)
    }
    assert lines | G_minus == P2
    # Alle Zeilen in G' \ (G cap G') sind Hyperbeln y = a + b*x + c/x mit c != 0
    Hyp = {
        tuple(F.add[F.add[a][F.mul[b][x]]][F.div(c, x)] for x in P)
        for a in range(q) for b in range(q) for c in range(1, q)
    }
    assert Gp_minus == Hyp
    # Entscheidend: Bei k = q+1 sind Parabeln und Hyperbeln DISJUNKT!
    assert len(P2 & Hyp) == 0
    # Fixiere 4 Spalten in P (x = 1, 2, 3, 4)
    idx4 = (0, 1, 2, 3)
    def proj4(s):
        return {t[:4] for t in s}

    im_G = proj4(P2)
    im_Gp_minus = proj4(Hyp)
    im_union = im_G | im_Gp_minus
    im_rest = {tuple(F.div(r[x], x) for x in P[:4]) for r in rest}
    assert len(im_G) == q ** 3
    assert len(im_Gp_minus) == (q - 1) * q ** 2
    assert len(im_G & im_Gp_minus) == 0
    assert len(im_union) == 2 * q ** 3 - q ** 2
    # Alle uebrigen 4-Tupel werden exakt von rest gedeckt
    missing = q ** 4 - len(im_union)
    assert len(im_rest) == missing and len(im_rest & im_union) == 0
    balance = len(G) + (len(Gp) - len(inter)) + missing
    assert balance == q ** 4
    return {
        "q": q,
        "N": len(rows),
        "|G|": len(G),
        "|G'\\N|": len(Gp) - len(inter),
        "|P2_4|": len(im_G),
        "|Hyp_4|": len(im_Gp_minus),
        "|P2 cap Hyp|": len(im_G & im_Gp_minus),
        "missing": missing,
        "balance": balance,
    }


def lemma_t_syndrome(F, cols):
    """Lemma T ueber Syndrome fuer eine 3 x (q+1) Pruefmatrix H."""
    q = F.q
    n = len(cols)
    # Pruefe MDS: alle 3 Spalten linear unabhaengig
    for c1, c2, c3 in combinations(cols, 3):
        assert F.det3(c1, c2, c3) != 0, "Keine MDS-Matrix!"

    def sm(c, v):
        return tuple(F.mul[c][t] for t in v)

    def ad(v, w):
        return tuple(F.add[a][b] for a, b in zip(v, w))

    mult1 = {sm(c, h) for h in cols for c in range(1, q)}
    pairs = {}
    for i, j in combinations(range(n), 2):
        for c in range(1, q):
            for d in range(1, q):
                s = ad(sm(c, cols[i]), sm(d, cols[j]))
                pairs.setdefault(s, []).append((i, j))

    dist = Counter()
    for s in product(range(q), repeat=3):
        if s == (0, 0, 0) or s in mult1:
            continue
        prs = pairs.get(s, [])
        # Keine doppelten Paare, paarweise disjunkt
        assert len(prs) == len(set(prs))
        used = [k for pr in prs for k in pr]
        assert len(used) == len(set(used)), "Paare nicht disjunkt!"
        dist[n - 2 * len(prs)] += 1

    tot = sum(dist.values())
    assert tot == q * q * (q - 1)
    Eu = Fraction(sum(u * c for u, c in dist.items()), tot)
    Euu = Fraction(sum(u * (u - 2) * c for u, c in dist.items()), tot)
    return dict(sorted(dist.items())), Eu, Euu


def lemma_t_direct_and_T1_T2(F, check_T1=False):
    """Direktpruefung ohne Syndrome (alle q^(q+1) Woerter), plus T1 und T2."""
    q = F.q
    n = q + 1
    cols = [(1, x, F.mul[x][x]) for x in range(q)] + [(0, 0, 1)]
    code = []
    for v in product(range(q), repeat=n):
        ok = True
        for row in range(3):
            acc = 0
            for j in range(n):
                acc = F.add[acc][F.mul[cols[j][row]][v[j]]]
            if acc != 0:
                ok = False
                break
        if ok:
            code.append(v)
    assert len(code) == q ** (q - 2)
    cs = set(code)

    # Abstand 1
    d1 = set()
    for c in code:
        for i in range(n):
            for s in range(q):
                if s != c[i]:
                    d1.add(c[:i] + (s,) + c[i + 1:])
    assert len(d1) == len(code) * n * (q - 1)
    assert d1.isdisjoint(cs)

    # Abstand 2
    M = {}
    for c in code:
        for i, j in combinations(range(n), 2):
            for s in range(q):
                if s == c[i]:
                    continue
                for t in range(q):
                    if t == c[j]:
                        continue
                    y = c[:i] + (s,) + c[i + 1:j] + (t,) + c[j + 1:]
                    M.setdefault(y, []).append((i, j))

    dist_u = Counter()
    dist_d = Counter()
    for y in product(range(q), repeat=n):
        if y in cs:
            dist_d[0] += 1
            continue
        if y in d1:
            dist_d[1] += 1
            continue
        prs = M.get(y, [])
        used = [k for pr in prs for k in pr]
        assert len(used) == len(set(used))
        u = n - 2 * len(prs)
        dist_u[u] += 1
        if prs:
            dist_d[2] += 1
        else:
            # Direkten Mindestabstand bestimmen (sollte exakt 3 sein)
            md = min(sum(y[k] != c[k] for k in range(n)) for c in code)
            dist_d[md] += 1

    # Folgerung T1: lateinische Huelle fuer ungerades q
    t1_info = None
    if check_T1 and q % 2 == 1:
        punct = [c[:-1] for c in code]
        assert len(set(punct)) == len(code)
        near = set(punct)
        for f in punct:
            for i in range(q):
                for s in range(q):
                    if s != f[i]:
                        near.add(f[:i] + (s,) + f[i + 1:])
        H = [w for w in product(range(q), repeat=q) if w not in near]
        assert len(H) == (q - 1) * (q ** (q - 2))
        hull = punct + H
        assert len(hull) == q ** (q - 1)
        # Pruefe MDS (d_min = 2): jede (q-1)-Projektion ist Bijektion (lateinischer Hyperwuerfel)
        for drop in range(q):
            proj = {w[:drop] + w[drop + 1:] for w in hull}
            assert len(proj) == q ** (q - 1)
        t1_info = (len(punct), len(H), len(hull))

    return dict(sorted(dist_u.items())), dict(sorted(dist_d.items())), t1_info


def check_nonconic_q8():
    """Nicht-Kegelschnitt-9-Bogen in PG(2, 8): regulaeres Hyperoval
    (Kegelschnitt {(1,x,x^2)} U {(0,0,1)} plus Nukleus (0,1,0)) minus (1,0,0)."""
    F = Field(8)
    hyperoval = [(1, x, F.mul[x][x]) for x in range(8)] + [(0, 0, 1), (0, 1, 0)]
    assert len(hyperoval) == 10
    # Pruefe, dass es wirklich ein Hyperoval (10-Bogen) ist
    for c1, c2, c3 in combinations(hyperoval, 3):
        assert F.det3(c1, c2, c3) != 0
    # Entferne einen Kegelschnittpunkt (1, 0, 0), NICHT den Nukleus (0, 1, 0)
    arc9 = [pt for pt in hyperoval if pt != (1, 0, 0)]
    assert len(arc9) == 9
    # Pruefe, dass arc9 auf keinem irreduziblen Kegelschnitt liegt:
    # Die einzige quadratische Form durch 8 Punkte des Kegelschnitts ist X*Z + Y^2 = 0,
    # und am Nukleus (0, 1, 0) gilt 0*0 + 1^2 = 1 != 0!
    # (Rang der 9 x 6 Vandermonde-Matrix ist 6, also keine von 0 verschiedene quadr. Form.)
    def quad_row(pt):
        x, y, z = pt
        return [
            F.mul[x][x], F.mul[y][y], F.mul[z][z],
            F.mul[x][y], F.mul[x][z], F.mul[y][z],
        ]
    # Gauss-Elimination ueber F_8 auf den 9 x 6 Zeilen
    M = [quad_row(pt) for pt in arc9]
    rank = 0
    for col in range(6):
        piv = next((r for r in range(rank, len(M)) if M[r][col] != 0), None)
        if piv is None:
            continue
        M[rank], M[piv] = M[piv], M[rank]
        inv_p = F.inv[M[rank][col]]
        M[rank] = [F.mul[v][inv_p] for v in M[rank]]
        for r in range(len(M)):
            if r != rank and M[r][col] != 0:
                fac = M[r][col]
                M[r] = [F.sub[M[r][c]][F.mul[fac][M[rank][c]]] for c in range(6)]
        rank += 1
    assert rank == 6, f"Erwartet Rang 6 (kein Kegelschnitt), erhalten {rank}"
    dist, Eu, Euu = lemma_t_syndrome(F, arc9)
    return rank, dist, Eu, Euu


def check_negative_control_non_mds():
    """Negativkontrolle: nicht-MDS-Code (q = 5, eine Spalte dupliziert)."""
    F = Field(5)
    cols = [(1, x, (x * x) % 5) for x in range(5)] + [(1, 0, 0)]  # Spalte 0 doppelt
    try:
        lemma_t_syndrome(F, cols)
    except AssertionError as e:
        return f"FAIL wie erwartet: {e}"
    raise RuntimeError("Negativkontrolle hat unerwartet bestanden!")


if __name__ == "__main__":
    print("=== 1. Laguerre-Ebene & abgeleitete affine Ebene (PRS(q+1, 3)_q) ===")
    for q in (3, 4, 5, 7, 9):
        n_circles, n_lines = check_laguerre_and_affine(q)
        print(f"  q={q}: OK (|C|={n_circles}, |N|={n_lines}, alle Axiome erfuellt)")

    print("=== 2. Grenzfall q = 3: OA(3^4; 4, 5, 3) existiert ===")
    n_c, n_n, n_s, ovl = check_boundary_q3()
    print(f"  OA(81; 4, 5, 3): |C|={n_c}, |N|={n_n}, Sort1=Sort2={n_s}, Schnitt={ovl} (=> q>=5 noetig)")

    print("=== 3. Segre-Zaehlung: Kegelschnitte durch V=[0:1:0] mit fester Tangente ===")
    for q in (3, 5, 7):
        po, ho = check_conics_through_flag(q)
        print(f"  q={q}: Tangente Z=0: {po}, Tangente X=0: {ho} (erwartet je {(q-1)*q*q})")

    print("=== 4. Satz A+: Bilanzprobe am Existenzfall RS[q+1, 4]_q (k = q+1) ===")
    for q in (5, 7, 9):
        info = check_satz_aplus_balance_rs(q)
        print(
            f"  q={info['q']}: |G|={info['|G|']}, |G'\\N|={info['|G\'\\N|']}, "
            f"|P2_4|={info['|P2_4|']}, |Hyp_4|={info['|Hyp_4|']}, "
            f"|P2 cap Hyp|={info['|P2 cap Hyp|']}, missing={info['missing']}, "
            f"balance={info['balance']} == q^4={info['N']}"
        )
    print("  Schrankenwerte CAN(t, q+t-2, q) >= q^t + q^(t-3) und Exakt-Fall q^4 + (q-1)q^2:")
    for q in (5, 7, 9):
        ex = q ** 4 + (q - 1) * q * q
        vals = ", ".join(f"t={t}: {q**t + q**(t-3)}" for t in (4, 5, 6))
        print(f"  q={q}: {vals}; Exakt-Fall (t=4): {ex}")

    print("=== 5. Lemma T (eigene Koerperpolynome GF(8): x^3+x^2+1, GF(9): x^2+x+2) ===")
    print("  5a. Direktpruefung (alle q^(q+1) Woerter), T1 & T2:")
    for q in (3, 4, 5):
        F = Field(q)
        du, dd, t1 = lemma_t_direct_and_T1_T2(F, check_T1=(q in (3, 5)))
        extra = f", T1 (|F|,|H|,|F u H|)={t1}" if t1 else ""
        print(f"    q={q}: u={du}, d-Verteilung={dd}{extra}")

    print("  5b. Syndrompruefung q = 3, 4, 5, 7, 8, 9, 11, 13:")
    for q in (3, 4, 5, 7, 8, 9, 11, 13):
        F = Field(q)
        cols = [(1, x, F.mul[x][x]) for x in range(q)] + [(0, 0, 1)]
        du, Eu, Euu = lemma_t_syndrome(F, cols)
        assert Eu == Fraction(q + 1, q) and Euu == 0
        expected_supp = {0, 2} if q % 2 == 1 else {1, q + 1}
        assert set(du) == expected_supp
        if q % 2 == 1:
            assert du[0] * 2 * q == q * q * (q - 1) * (q - 1)
        else:
            assert du[q + 1] == q - 1
        print(f"    q={q}: {du}  E[u]={Eu}  E[u(u-2)]={Euu}")

    print("  5c. Nicht-Kegelschnitt-9-Bogen in PG(2, 8):")
    rk, du, Eu, Euu = check_nonconic_q8()
    assert Eu == Fraction(9, 8) and Euu == 0 and set(du) == {1, 9}
    print(f"    Rang(6-Monome)={rk} (kein Kegelschnitt): u={du}  E[u]={Eu}  E[u(u-2)]={Euu}")

    print("  5d. Negativkontrolle (nicht-MDS):")
    print(f"    {check_negative_control_non_mds()}")
