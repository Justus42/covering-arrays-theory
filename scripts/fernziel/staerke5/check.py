#!/usr/bin/env python3
"""STAERKE5: Pruefer zu Satz K', Lemma NC und dem Schubfachschluss.

Nur Standardbibliothek. Deterministisch, kein Seed.

Teil A  Arithmetik: Zertifikat (t-k)^2 <= a(k) + b(t), Momente mit x
        Vierpunktkreisen, untere Schranke x >= q(q-1)(q-5)/72 gegen die
        obere Schranke x <= (q-1)(q-3)/6, Schwelle in q.
Teil B  miquelsche Laguerre-Ebenen, q prim: die Identitaeten hinter Satz K'
        fuer eine Transversale K, die im Punkt P ein Oval ist, aber kein
        Bogen (K_O = affiner Teil eines Kreises). Dort ist k nicht <= 4;
        geprueft werden die von k <= 4 unabhaengigen Gleichungen.
Teil C  RS-Modell D = kubische Polynome auf PG(1,q), ein OA(q^4;4,q+1,q):
        Fastebenen N_P, ihre Ergaenzung durch die Jet-Spalte, die beiden
        Zusatzklassen auf Z(P,P'), Nicht-Koinzidenz (Lemma NC im Modell),
        Tangentenverteilung der q-Boegen, Test der Eigenschaft (i), die Zahl
        theta gemeinsamer Einfachtreffer zweier unverbundener Kreise.
Teil D  q = 3: C = [3]^5 ist ein OA(3^5;5,5,3). Alle Ergaenzungen der
        Fastebenen, Schubfach, Koinzidenz, und die daraus gebaute
        Transversale ist dort ein echter 4-Bogen (Satz K laesst q = 3 zu).
Teil E  Kugelpackung fuer t = q (insbesondere q = 5, t = 5).
"""
import sys
from itertools import combinations, product
from collections import Counter
from math import comb


def g(t):
    return t - 2 * comb(t, 2) + 4 * comb(t, 3) - (t & 1)


def h(t):
    return comb(t, 2) - 2 * comb(t, 3)


def a_of(k):
    return (0, 0, 4, 4, 16)[k]


def b_of(t):
    return 4 * h(t) + 3 * g(t)


# ---------------------------------------------------------------- Teil A
def part_a():
    # g >= 0, g = 0 genau fuer t <= 3
    assert all(g(t) == 0 for t in range(4)) and all(g(t) > 0 for t in range(4, 3001))
    assert [g(t) for t in (4, 5, 6, 7)] == [8, 24, 56, 104]
    # geschlossene Form von b
    for t in range(0, 3001):
        assert 3 * (b_of(t) + 3 * (t & 1)) == t * (2 * t * t - 9 * t + 16)
    # Zertifikat
    tight = []
    for k in range(5):
        for t in range(k & 1, 3001, 2):
            d = a_of(k) + b_of(t) - (t - k) ** 2
            assert d >= 0, (k, t)
            if d == 0:
                tight.append((k, t))
    print('A Zertifikat (t-k)^2 <= a(k)+b(t) fuer k<=4, t<=3000, gleiche Paritaet: ok')
    print('A   scharf in (k,t) =', tight)
    first = None
    rows = []
    for q in range(3, 1000, 2):
        tot = q ** 3 - q ** 2
        S1, S2, S3 = q * q * (q - 1), comb(q, 2) * (q - 1), comb(q, 3)
        for x in (0, 1, 7, (q - 1) * (q - 3) // 6):
            n4, n3, n2 = x, comb(q, 3) - 4 * x, comb(q, 2) + 6 * x
            n1 = q * q * (q - 1) // 2 - 4 * x
            n0 = tot - n1 - n2 - n3 - n4
            n = (n0, n1, n2, n3, n4)
            assert sum(k * n[k] for k in range(5)) == S1
            assert sum(comb(k, 2) * n[k] for k in range(5)) == S2
            assert sum(comb(k, 3) * n[k] for k in range(5)) == S3
            assert sum(g(k) * n[k] for k in range(5)) == 8 * x
            odd = n1 + n3
            # Summe g(t) = S1 - 2 S2 + 4 S3 - (#t ungerade), #t ungerade = #k ungerade
            assert S1 - 2 * S2 + 4 * S3 - odd == 8 * x
            Sa = sum(a_of(k) * n[k] for k in range(5))
            Sb = 4 * (S2 - 2 * S3) + 3 * 8 * x
            assert S2 - 2 * S3 == comb(q + 1, 3)
            assert Sa == 4 * comb(q + 1, 3) + 24 * x == Sb
        lhs = 2 * q * (q - 1) ** 2                 # Summe (t-k)^2
        assert 2 * S1 + 4 * S2 - 2 * S1 == lhs     # = 2(S1+2S2) - 2 S1
        assert 3 * (lhs - 8 * comb(q + 1, 3)) == 2 * q * (q - 1) * (q - 5)
        num = q * (q - 1) * (q - 5)                # x >= num/72
        xmin = max(0, -(-num // 72))
        xmax = (q - 1) * (q - 3) // 6
        if q <= 31:
            rows.append((q, xmin, xmax))
        if xmin > xmax and first is None:
            first = q
        if first is not None:
            assert xmin > xmax, q
    for q, xmin, xmax in rows:
        print('A   q=%2d  x >= %4d (Zaehlung)   x <= %4d (Tripelpackung)   %s'
              % (q, xmin, xmax, 'Widerspruch' if xmin > xmax else 'kein Widerspruch'))
    print('A Widerspruch fuer alle ungeraden q mit', first, '<= q < 1000')
    assert first == 15


# ------------------------------------------------- Laguerre-Werkzeug
def kreuz(q, circles, K, g0):
    """Laguerre-Ebene `circles` (Tupel der Laenge q+1), Transversale K,
    Fixpunkt P = (g0, K[g0]). Verlangt Eigenschaft (i). Gibt die
    gemeinsame Verteilung von (k, t) ueber die Kreise ausserhalb P."""
    n = q + 1
    O = [c for c in range(n) if c != g0]
    Zc = [w for w in circles if w[g0] == K[g0]]
    Ec = [w for w in circles if w[g0] != K[g0]]
    assert len(Zc) == q * q
    agrO = lambda u, v: sum(u[c] == v[c] for c in O)
    assert all(agrO(C, K) <= 2 for C in Zc), 'Eigenschaft (i) verletzt'
    T = [C for C in Zc if agrO(C, K) == 1]
    assert len(T) == q
    for C, D in combinations(T, 2):          # Lemma T(b)
        assert agrO(C, D) == 1
    joint = Counter()
    for E in Ec:
        k = agrO(E, K)
        t = sum(1 for C in T if sum(C[c] == E[c] for c in range(n)) == 1)
        assert (k - t) % 2 == 0               # Lemma P
        joint[(k, t)] += 1
    return joint


def identities(q, joint):
    S = lambda f: sum(f(k, t) * m for (k, t), m in joint.items())
    assert S(lambda k, t: 1) == q ** 3 - q ** 2
    assert S(lambda k, t: t) == q * q * (q - 1) == S(lambda k, t: k)
    assert S(lambda k, t: comb(t, 2)) == comb(q, 2) * (q - 1) == S(lambda k, t: comb(k, 2))
    assert S(lambda k, t: comb(t, 3)) == comb(q, 3) == S(lambda k, t: comb(k, 3))
    assert S(lambda k, t: t * k) == q * q * (q - 1)
    assert S(lambda k, t: (t - k) ** 2) == 2 * q * (q - 1) ** 2
    assert S(lambda k, t: g(t)) == S(lambda k, t: g(k))


def miquel(q):
    """Kreise (f(0..q-1), Leitkoeffizient) fuer f vom Grad <= 2, q prim."""
    return [tuple((a * t * t + b * t + c) % q for t in range(q)) + (a,)
            for a in range(q) for b in range(q) for c in range(q)]


# ---------------------------------------------------------------- Teil B
def part_b():
    for q in (5, 7, 11, 13):
        L = miquel(q)
        cases = 0
        for g0 in (q, 0):                      # Fixpunkt auf Erzeuger oo bzw. 0
            for E0 in (L[q * q + 1], L[2 * q * q + 3 * q + 4], L[-1]):
                for val in range(q):
                    if val == E0[g0]:
                        continue
                    K = list(E0)
                    K[g0] = val                # P = (g0, val), nicht auf E0
                    joint = kreuz(q, L, tuple(K), g0)
                    identities(q, joint)
                    assert joint[(q, q)] == 1  # der Kreis E0 selbst
                    assert all(k <= 2 and t <= 2 for (k, t) in joint if (k, t) != (q, q))
                    cases += 1
        print('B q=%2d miquelsch: %d Faelle (P, E0), K_O Oval ohne Bogen: T, Paritaet, '
              'alle Momente, Sum tk, Sum (t-k)^2, Sum g(t) = Sum g(k): ok' % (q, cases))


# ---------------------------------------------------------------- Teil C
def rs_code(q):
    """Kubische Polynome, Spalten 0..q-1 (Werte) und q (Koeffizient a3)."""
    D = []
    for a3 in range(q):
        for a2 in range(q):
            for a1 in range(q):
                for a0 in range(q):
                    D.append(tuple((((a3 * t + a2) * t + a1) * t + a0) % q
                                   for t in range(q)) + (a3,))
    return D


def jet(q, w, P):
    """Zweite Jet-Koordinate im Punkt P: f'(c) bzw. a2 fuer c = oo."""
    c = P[0]
    f = w[:q]
    # Koeffizienten aus Werten: Lagrange ueber Differenzen (q prim, q >= 5)
    a3 = w[q]
    # f(t) - a3 t^3 ist quadratisch: aus drei Werten
    r = [(f[t] - a3 * t * t * t) % q for t in range(3)]
    a0 = r[0]
    inv2 = pow(2, q - 2, q)
    a2 = ((r[2] - 2 * r[1] + r[0]) * inv2) % q
    a1 = (r[1] - r[0] - a2) % q
    if c == q:
        return a2
    return (3 * a3 * c * c + 2 * a2 * c + a1) % q


def part_c(q, pairs, sample_E=None):
    D = rs_code(q)
    assert len(D) == q ** 4
    for (P, Pp) in pairs:
        NP = [w for w in D if w[P[0]] == P[1]]
        NQ = [w for w in D if w[Pp[0]] == Pp[1]]
        assert len(NP) == q ** 3 == len(NQ)
        colsP = [c for c in range(q + 1) if c != P[0]]
        colsQ = [c for c in range(q + 1) if c != Pp[0]]
        J = [c for c in range(q + 1) if c not in (P[0], Pp[0])]
        # C1: Ergaenzung zur Laguerre-Ebene
        for N, cols, pt in ((NP, colsP, P), (NQ, colsQ, Pp)):
            ext = [tuple(w[c] for c in cols) + (jet(q, w, pt),) for w in N]
            for tri in combinations(range(q + 1), 3):
                assert len({(e[tri[0]], e[tri[1]], e[tri[2]]) for e in ext}) == q ** 3
        LP = {w: tuple(w[c] for c in colsP) + (jet(q, w, P),) for w in NP}
        Z = [w for w in NP if w[Pp[0]] == Pp[1]]
        assert len(Z) == q * q
        # C2: Netz, Nichtverbindungsgraph, genau zwei Zusatzklassen
        wP = {z: jet(q, z, P) for z in Z}
        wQ = {z: jet(q, z, Pp) for z in Z}
        idx = {z: i for i, z in enumerate(Z)}
        nonj = [[] for _ in Z]
        for z1, z2 in combinations(Z, 2):
            m = sum(z1[c] == z2[c] for c in J)
            assert m <= 1
            if m == 0:
                nonj[idx[z1]].append(z2)
                nonj[idx[z2]].append(z1)
                assert (wP[z1] == wP[z2]) != (wQ[z1] == wQ[z2])
            else:
                assert wP[z1] != wP[z2] and wQ[z1] != wQ[z2]
        assert all(len(v) == 2 * (q - 1) for v in nonj)
        assert Counter(Counter(wP.values()).values()) == {q: q}
        assert Counter(Counter(wQ.values()).values()) == {q: q}
        assert any(wP[z1] == wP[z2] and wQ[z1] != wQ[z2] for z1, z2 in combinations(Z, 2))
        # Bueschelklasse von L_P in P' = omega_{P'}-Klasse
        for z1, z2 in combinations(Z, 2):
            touch = sum(x == y for x, y in zip(LP[z1], LP[z2])) == 1
            assert touch == (wQ[z1] == wQ[z2])
        # C3: Tangenten der q-Boegen c_J + V, c in N_P ohne Z
        lam = Counter()
        arcs = [w for w in NP if w[Pp[0]] != Pp[1]]
        for cidx, c in enumerate(arcs):
            if sample_E and cidx % sample_E:
                continue
            tang = []
            for z in Z:
                m = sum(z[x] == c[x] for x in J)
                assert m <= 2
                if m == 1:
                    tang.append(z)
            assert len(tang) == 2 * (q - 1)
            mP = Counter(wP[z] for z in tang)
            mQ = Counter(wQ[z] for z in tang)
            assert all(v % 2 == 0 for v in mP.values()) and all(v % 2 == 0 for v in mQ.values())
            assert sorted(mP.values()) == [2] * ((q - 1) // 2) + [q - 1]
            assert mP[jet(q, c, P)] == q - 1          # Vervollstaendigungspunkt = omega_P(c)
            assert sorted(mQ.values()) == [2] * (q - 1)
            lam[sum(comb(v, 2) for v in mP.values()) + sum(comb(v, 2) for v in mQ.values())] += 1
        assert list(lam) == [(q * q - 1) // 2]
        # C4: Eigenschaft (i) fuer K = E_J + P' + A, E in N_{P'} ohne Z, A auf omega_P
        Es = [w for w in NQ if w[P[0]] != P[1]]
        tested = good = 0
        zl = [(tuple(z[c] for c in J), wP[z]) for z in Z]
        for eidx, E in enumerate(Es):
            if sample_E and eidx % sample_E:
                continue
            EJ = tuple(E[c] for c in J)
            best = [0] * q                      # max. Treffer je A
            for zJ, om in zl:
                m = sum(x == y for x, y in zip(zJ, EJ))
                assert m <= 2
                for A in range(q):
                    mm = m + (om == A)
                    if mm > best[A]:
                        best[A] = mm
            tested += q
            good += sum(1 for A in range(q) if best[A] <= 2)
        print('C q=%2d P=%s P\'=%s: Ergaenzungen TD(3,q+1,q) ok; Z hat genau zwei Zusatzklassen '
              '(Jet in P, Jet in P\'), verschieden; Bueschelklasse von L_P in P\' = Jetklasse von P\'; '
              'Tangenten: Lambda = (q^2-1)/2, Punkt mit q-1 Tangenten auf der omega_P-Geraden; '
              '(i) erfuellt in %d von %d Faellen (E, A)' % (q, P, Pp, good, tested))
        assert good == 0
        # C5: theta und N_4 fuer unverbundene Paare d, d' durch P' (Kreise c ausserhalb P')
        if q <= 11:
            step = 1 if q <= 7 else 29
            arcsJ = [tuple(c[x] for x in J) for c in arcs]
            seen = Counter()
            pi = 0
            for z1, z2 in combinations(Z, 2):
                if sum(z1[c] == z2[c] for c in J):
                    continue
                pi += 1
                if pi % step:
                    continue
                d1 = tuple(z1[x] for x in J)
                d2 = tuple(z2[x] for x in J)
                theta = n4 = 0
                for cJ in arcsJ:
                    i1 = sum(x == y for x, y in zip(cJ, d1))
                    i2 = sum(x == y for x, y in zip(cJ, d2))
                    theta += (i1 == 1 and i2 == 1)
                    n4 += (i1 == 2 and i2 == 2)
                assert theta == 4 * n4 - (q - 1) * (q - 2) * (q - 5)
                kind = 'omega' if wP[z1] == wP[z2] else 'Bueschel'
                assert theta == ((q - 1) ** 2 if kind == 'omega' else 2 * (q - 1))
                seen[kind] += 1
            print('C   theta = 4 N_4 - (q-1)(q-2)(q-5); theta = (q-1)^2 auf der omega-Klasse, '
                  '2(q-1) auf der Bueschelklasse: geprueft an', dict(sorted(seen.items())), 'Paaren')


# ---------------------------------------------------------------- Teil D
def latin_cubes3():
    """Alle phi: [3]^3 -> [3], lateinisch in jeder Koordinate."""
    cells = list(product(range(3), repeat=3))
    sol = []
    val = {}

    def ok(cell, v):
        for i in range(3):
            for s in range(3):
                if s != cell[i]:
                    o = cell[:i] + (s,) + cell[i + 1:]
                    if val.get(o) == v:
                        return False
        return True

    def rec(i):
        if i == len(cells):
            sol.append(dict(val))
            return
        for v in range(3):
            if ok(cells[i], v):
                val[cells[i]] = v
                rec(i + 1)
                del val[cells[i]]
    rec(0)
    return sol


def part_d():
    q = 3
    cubes = latin_cubes3()
    parts = {}
    for phi in cubes:
        key = frozenset(frozenset(c for c in phi if phi[c] == v) for v in range(3))
        parts.setdefault(key, phi)
    print('D q=3: lateinische Wuerfel:', len(cubes), ' verschiedene Zerlegungen (Ergaenzungen von [3]^3):', len(parts))
    assert len(cubes) == 24 and len(parts) == 4
    ext = list(parts.values())
    # Code C = [3]^5, Spalten 0..4. tau = X,Y,W = (0,0),(1,0),(2,0); Z(tau) = Woerter (0,0,0,u,v).
    # Fastebene N(X,Y): Spalten 2,3,4;  N(X,W): Spalten 1,3,4;  N(Y,W): Spalten 0,3,4.
    def cls(phi):                       # Einschraenkung auf Z(tau): Klasse der Paare (u,v)
        return frozenset(frozenset((u, v) for u in range(3) for v in range(3) if phi[(0, u, v)] == s)
                         for s in range(3))
    classes = {cls(phi) for phi in ext}
    assert len(classes) == 2            # die beiden Diagonalklassen des 3x3-Gitters
    pat = Counter()
    arcs = 0
    for pXY, pXW, pYW in product(ext, repeat=3):
        cXY, cXW, cYW = cls(pXY), cls(pXW), cls(pYW)
        coin = (cXY == cYW) + (cXY == cXW) + (cXW == cYW)   # Ecken Y, X, W
        assert coin in (1, 3)           # Schubfach: zwei Klassen, drei Fastebenen
        pat[coin] += 1
        if cXY == cYW:
            # Ecke Y: D = D_Y auf Spalten (0,2,3,4); P = X, P' = W.
            # L_P: Erzeuger (2,3,4,omega), Kreise (x2,x3,x4,pXY).  L_P': (x0,x3,x4,pYW).
            L = [(x2, x3, x4, pXY[(x2, x3, x4)]) for x2, x3, x4 in product(range(3), repeat=3)]
            beta = {pYW[(0, u, v)]: pXY[(0, u, v)] for u in range(3) for v in range(3)}
            for e in (1, 2):
                for u, v in product(range(3), repeat=2):
                    K = (0, u, v, beta[pYW[(e, u, v)]])
                    # (i) im Punkt P' = (Erzeuger 0 von L, Symbol 0) und Bogen
                    assert max(sum(a == b for a, b in zip(K, c)) for c in L) <= 3
                    joint = kreuz(q, L, K, 0)
                    identities(q, joint)
                    assert all(k <= 3 and t <= 3 for (k, t) in joint)
                    arcs += 1
    print('D   Schubfach: Zahl der Koinzidenz-Ecken je Wahl der drei Ergaenzungen:', dict(sorted(pat.items())))
    print('D   Koinzidenz an der Ecke Y: K = E_J + P\' + A ist in allen', arcs,
          'Faellen ein 4-Bogen von L_P mit (i); Identitaeten von Satz K\' mit x = 0: ok')


# ---------------------------------------------------------------- Teil E
def part_e():
    for q in (5, 7, 9, 11):
        n = q + 2
        ball = 1 + n * (q - 1)
        print('E q=%2d: (q+2, q^q, 3): q^q * (1 + (q+2)(q-1)) = q^q * %d > q^(q+2) = q^q * %d: %s'
              % (q, ball, q * q, ball > q * q))
        assert ball > q * q


if __name__ == '__main__':
    part_a()
    part_b()
    part_c(5, [((5, 0), (0, 0)), ((0, 0), (1, 0)), ((0, 0), (1, 2))])
    part_c(7, [((7, 0), (0, 0)), ((0, 0), (1, 0))])
    part_c(11, [((11, 0), (0, 0)), ((0, 0), (1, 0))])
    part_c(13, [((13, 0), (0, 0))], sample_E=7)
    part_c(17, [((17, 0), (0, 0))], sample_E=41)
    part_d()
    part_e()
    print('FERTIG')
