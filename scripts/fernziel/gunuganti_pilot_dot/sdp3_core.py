#!/usr/bin/env python3
"""SDP3: 3-Punkt-SDP (Lasserre-Stufe 2 auf Tripel beschraenkt) fuer die Ueberdeckung
aller kombinatorischen 2-Flaechen in H(n, q). Fuer n = t + 2 ist ein Treffer jeder
2-Flaeche dasselbe wie CA(N; t, n, q) ohne doppelte Zeilen.

Eigene Herleitung (nicht aus tb_sdp uebernommen). Bezeichnungen:

  y(T) = Pr_sigma[T subset sigma(C)],  sigma gleichverteilt in G = S_q wr S_n,
  T Menge von 1..3 Woertern. y haengt nur von der G-Bahn von T ab.

Bahnen (Schluessel):
  ('1',)              ein Wort
  ('2', d)            zwei Woerter im Abstand d
  ('3', (a,b,c), e)   drei Woerter; je Koordinate Muster "alle gleich",
                      "genau ein Paar gleich" (drei Paare -> Anzahlen a<=b<=c sortiert),
                      "alle verschieden" (e).

Geordnete Tripel (p0,p1,p2) haben je Koordinate einen von fuenf Typen
  0: p0=p1=p2   1: p0=p1!=p2   2: p0=p2!=p1   3: p1=p2!=p0   4: alle verschieden.
Die Bahn der Menge {p0,p1,p2} haengt nur von den Typzahlen (c0..c4) ab.

Matrizen (alle Eintraege lineare Formen in y, ganzzahlige Koeffizienten):
  M    (u,v) -> y({u,v}),             Rand y({v}), Ecke 1          [E x x^T, mit 1]
  M1   (u,v) -> y({0,u,v})                                         [E x_0 x x^T]
  M2   (u,v) -> y({u,v}) - y({0,u,v}), Rand y({v}) - y({0,v}), Ecke 1 - y1
                                                                   [E (1-x_0) x x^T]
  MF   (u,v) -> sum_{w in F} y({u,v,w}) - y({u,v}),
             Rand sum_{w in F} y({v,w}) - y({v}),  Ecke q^2 y1 - 1  [E g_F x x^T]
  mit F = {w : w_c = 0 fuer c >= 2} (freie Koordinaten 0,1), g_F = |C cap F| - 1 >= 0.

Blockzerlegung (eigene Herleitung, siehe R3_TQ_SDP3_OPUS.md §2):
  feste Koordinate (Stabilisator S_{q-1} von Symbol 0): C^q = U + W,
      U = <e0, f>, f = sum_{s != 0} e_s,  W = U^perp (Vertreter w0 = e1 - e2);
  freie Koordinate (volle S_q): C^q = <1> + std (Vertreter w1 = e0 - e1).
  Komponente (B, A): W auf den festen Koordinaten in A, std auf den freien in B.
  Multiplizitaetsraum U^{(x) m}, m = #feste Koordinaten ausserhalb A, S_m-invariant.
  Basisvektoren je Isotyp k = 0..m//2:  b_{k,i} = h^{(x)k} (x) s_i,
      h = e0 (x) f - f (x) e0 (Singulett), s_i = sum_{|S|=i} f auf S, e0 sonst.
  Block G_{a,k}[i,j] = b_{k,i}^T X b_{k,j}  (i,j = 0..m-2k), kongruent zum
  Multiplizitaetsblock; X >= 0 <=> alle G >= 0.
"""
import itertools
from fractions import Fraction
from math import comb, factorial

import numpy as np


# ------------------------------------------------------------------ Bahnen
def type_of(a, b, c):
    if a == b == c:
        return 0
    if a == b:
        return 1
    if a == c:
        return 2
    if b == c:
        return 3
    return 4


def key_from_counts(n, cnt):
    c0, c1, c2, c3, c4 = cnt
    eq01 = (c2 + c3 + c4) == 0
    eq02 = (c1 + c3 + c4) == 0
    eq12 = (c1 + c2 + c4) == 0
    if eq01 and eq02:
        return ('1',)
    if eq01 or eq02 or eq12:
        return ('2', n - c0)
    return ('3', tuple(sorted((c1, c2, c3))), c4)


def key_of_words(ws):
    s = sorted(set(map(tuple, ws)))
    if len(s) == 1:
        return ('1',)
    n = len(s[0])
    if len(s) == 2:
        return ('2', sum(x != y for x, y in zip(*s)))
    cnt = [0] * 5
    for c in range(n):
        cnt[type_of(s[0][c], s[1][c], s[2][c])] += 1
    return key_from_counts(n, tuple(cnt))


def all_keys(n, q):
    keys = [('1',)] + [('2', d) for d in range(1, n + 1)]
    for e in range(0, n + 1):
        if q < 3 and e > 0:
            continue
        for a in range(0, n + 1):
            for b in range(a, n + 1):
                for c in range(b, n + 1):
                    if a + b + c + e > n:
                        continue
                    if a + b + e == 0:      # zwei Punkte gleich
                        continue
                    keys.append(('3', (a, b, c), e))
    return keys


def multinom(n, parts):
    r = factorial(n)
    for p in parts:
        r //= factorial(p)
    return r


def ordered_count(n, q, cnt):
    """Anzahl geordneter Tripel (p0,p1,p2) mit Typzahlen cnt (p0 frei)."""
    c0, c1, c2, c3, c4 = cnt
    return q ** n * multinom(n, cnt) * (q - 1) ** (c1 + c2 + c3) * ((q - 1) * (q - 2)) ** c4


def orbit_sizes(n, q):
    """Anzahl Mengen je Bahn."""
    size = {('1',): q ** n}
    for d in range(1, n + 1):
        size[('2', d)] = q ** n * comb(n, d) * (q - 1) ** d // 2
    for cnt in itertools.product(range(n + 1), repeat=5):
        if sum(cnt) != n or (q < 3 and cnt[4]):
            continue
        k = key_from_counts(n, cnt)
        if k[0] == '3':
            size[k] = size.get(k, 0) + ordered_count(n, q, cnt)
    for k in list(size):
        if k[0] == '3':
            assert size[k] % 6 == 0
            size[k] //= 6
    return size


# ------------------------------------------------------------------ Polynome
# Schluessel (c0,c1,c2,c3,c4,i,j): Typzahlen + Marker x^i (links) y^j (rechts)
def pmul(P, Q):
    R = {}
    for k1, v1 in P.items():
        for k2, v2 in Q.items():
            k = tuple(a + b for a, b in zip(k1, k2))
            R[k] = R.get(k, 0) + v1 * v2
    return {k: v for k, v in R.items() if v != 0}


def padd(P, Q, s=1):
    R = dict(P)
    for k, v in Q.items():
        R[k] = R.get(k, 0) + s * v
    return {k: v for k, v in R.items() if v != 0}


def ppow(P, e):
    R = {(0,) * 7: 1}
    for _ in range(e):
        R = pmul(R, P)
    return R


class Coord:
    def __init__(self, q):
        self.q = q
        T = np.zeros((q, q, q), dtype=np.int64)
        for a in range(q):
            for b in range(q):
                for c in range(q):
                    T[a, b, c] = type_of(a, b, c)
        self.types = T
        self.e0 = np.eye(q, dtype=np.int64)[0]
        self.ones = np.ones(q, dtype=np.int64)
        self.f = self.ones - self.e0
        self.I = np.eye(q, dtype=np.int64)
        self.D3 = np.zeros((q, q, q), dtype=np.int64)
        for a in range(q):
            self.D3[a, a, a] = 1
        self.w0 = (np.eye(q, dtype=np.int64)[1] - np.eye(q, dtype=np.int64)[2]) if q >= 3 else None
        self.w1 = self.e0 - np.eye(q, dtype=np.int64)[1]

    def poly(self, T, i=0, j=0):
        """1-Koordinaten-Polynom: sum_p T[p] z_{type(p)} * x^i y^j."""
        P = {}
        for t in range(5):
            v = int(T[self.types == t].sum())
            if v:
                key = [0] * 7
                key[t] = 1
                key[5] = i
                key[6] = j
                P[tuple(key)] = v
        return P


# Schablonen: (C, alpha, beta, gamma) -> Tensor T[p0,p1,p2]; bilinear in (alpha, beta).
# Jede Schablone ist ein reines Produkt ueber Koordinaten; Differenzen werden erst nach
# dem Koordinatenprodukt gebildet (Liste von (Vorzeichen, Schablone)).
def t_pair(C, al, be, ga):       # y({u,v}) als Tripel (u,u,v)
    return np.einsum('ab,b,c->abc', C.I, al, be)


def t_0uv(C, al, be, ga):        # y({0,u,v})
    return np.einsum('a,b,c->abc', C.e0, al, be)


def t_uvw(C, al, be, ga):        # sum_w gamma(w) y({u,v,w})
    return np.einsum('a,b,c->abc', al, be, ga)


def t_uvu(C, al, be, ga):        # y({u,v}) als Tripel (u,v,u)
    return np.einsum('a,b,ac->abc', al, be, C.I)


# Rand (nur beta): Funktional v -> ...
def r_v(C, be, ga):              # y({v})
    return C.D3 * be[:, None, None]


def r_0v(C, be, ga):             # y({0,v})  (Tripel (0,v,v))
    return np.einsum('a,bc,b->abc', C.e0, C.I, be)


def r_vw(C, be, ga):             # sum_w gamma(w) y({v,w})  (Tripel (v,w,w))
    return np.einsum('a,b,bc->abc', be, ga, C.I)


FAMILIES = {
    # name: (Terme, Randterme, Ecke als Linearform, frei?)
    'M':  ([(1, t_pair)], [(1, r_v)], {(): 1}, False),
    'M1': ([(1, t_0uv)], None, None, False),
    'M2': ([(1, t_pair), (-1, t_0uv)], [(1, r_v), (-1, r_0v)], {(): 1, ('1',): -1}, False),
    'MF': ([(1, t_uvw), (-1, t_uvu)], [(1, r_vw), (-1, r_v)], 'face', True),
}


def poly_to_forms(n, P, size_i, size_j):
    """Polynom -> Matrix von Linearformen {Bahn: Koeff}."""
    out = [[{} for _ in range(size_j)] for _ in range(size_i)]
    for k, v in P.items():
        cnt, i, j = k[:5], k[5], k[6]
        if i >= size_i or j >= size_j:
            continue
        key = key_from_counts(n, cnt)
        d = out[i][j]
        d[key] = d.get(key, 0) + v
    for row in out:
        for d in row:
            for kk in [kk for kk, vv in d.items() if vv == 0]:
                del d[kk]
    return out


def term_poly(C, tmpl, fv, a, k, r, ga_fix):
    P = {(0,) * 7: 1}
    for vec in fv:                       # freie Koordinaten
        P = pmul(P, C.poly(tmpl(C, vec, vec, C.ones)))
    if a:                                # W-Koordinaten
        P = pmul(P, ppow(C.poly(tmpl(C, C.w0, C.w0, ga_fix)), a))
    if k:                                # Singuletts
        h = [(1, C.e0, C.f), (-1, C.f, C.e0)]
        S = {}
        for s1, a1, a2 in h:
            for s2, b1, b2 in h:
                S = padd(S, pmul(C.poly(tmpl(C, a1, b1, ga_fix)),
                                 C.poly(tmpl(C, a2, b2, ga_fix))), s1 * s2)
        P = pmul(P, ppow(S, k))
    if r:                                # symmetrische Koordinaten mit Markern
        Y = {}
        for i_, av in ((0, C.e0), (1, C.f)):
            for j_, bv in ((0, C.e0), (1, C.f)):
                Y = padd(Y, C.poly(tmpl(C, av, bv, ga_fix), i_, j_))
        P = pmul(P, ppow(Y, r))
    return P


def border_poly(C, rand, fv, m, ga_fix):
    R = {(0,) * 7: 1}
    for vec in fv:
        R = pmul(R, C.poly(rand(C, vec, C.ones)))
    Y = {}
    for j_, bv in ((0, C.e0), (1, C.f)):
        Y = padd(Y, C.poly(rand(C, bv, ga_fix), 0, j_))
    return pmul(R, ppow(Y, m))


def family_blocks(n, q, fam):
    """Liste der Bloecke einer Familie: (label, Matrix von Linearformen).
    Konstante Terme stehen unter dem Schluessel ()."""
    C = Coord(q)
    terms, rterms, corner, free = FAMILIES[fam]
    nfix = n - 2 if free else n
    blocks = []
    free_opts = [((C.ones, C.ones), 'B0'), ((C.ones, C.w1), 'B1'), ((C.w1, C.w1), 'B2')] if free else [((), '')]
    amax = nfix if q >= 3 else 0
    ga_fix = C.e0
    for fv, blab in free_opts:
        for a in range(0, amax + 1):
            m = nfix - a
            for k in range(0, m // 2 + 1):
                size = m - 2 * k + 1
                P = {}
                for sg, tmpl in terms:
                    P = padd(P, term_poly(C, tmpl, fv, a, k, m - 2 * k, ga_fix), sg)
                forms = poly_to_forms(n, P, size, size)
                has_border = rterms is not None and a == 0 and k == 0 and blab in ('', 'B0')
                if has_border:
                    R = {}
                    for sg, rand in rterms:
                        R = padd(R, border_poly(C, rand, fv, m, ga_fix), sg)
                    rforms = poly_to_forms(n, R, 1, size)[0]
                    cf = {(): -1, ('1',): q * q} if corner == 'face' else dict(corner)
                    forms = [[cf] + rforms] + [[rforms[i]] + forms[i] for i in range(size)]
                    size += 1
                blocks.append(('%s%s a=%d k=%d' % (fam, (' ' + blab) if blab else '', a, k), forms))
    return blocks


# ------------------------------------------------------------------ lineare Bedingungen
def sa_constraints(n, q, keys):
    """Sherali-Adams fuer Paare und Tripel: Liste von Linearformen >= 0."""
    out = []
    one = ('1',)
    for d in range(1, n + 1):
        p = ('2', d)
        out += [({p: 1}, 'SA2 %s' % (p,)), ({one: 1, p: -1}, 'SA2b'), ({(): 1, one: -2, p: 1}, 'SA2c')]
    out += [({one: 1}, 'y1>=0'), ({(): 1, one: -1}, 'y1<=1')]
    for k in keys:
        if k[0] != '3':
            continue
        (a, b, c), e = k[1], k[2]
        s = a + b + c + e
        # Paar-Abstaende: Paar, das in "a" Koordinaten genau gleich ist, hat Abstand s-a
        dists = [s - a, s - b, s - c]
        pk = [('2', d) for d in dists]
        out.append(({k: 1}, 'SA3 T'))
        for p in pk:
            out.append(({p: 1, k: -1}, 'SA3 P-T'))
        # Punkt i liegt in zwei Paaren: Paarindex -> Punkte. Paar "a"= {p_x,p_y} gleich in a Koord.
        # Zu jedem Punkt gehoeren genau zwei der drei Paare.
        for i1, i2 in ((0, 1), (0, 2), (1, 2)):
            f = {one: 1, k: 1}
            f[pk[i1]] = f.get(pk[i1], 0) - 1
            f[pk[i2]] = f.get(pk[i2], 0) - 1
            out.append((f, 'SA3 1-P-P+T'))
        f = {(): 1, one: -3, k: -1}
        for p in pk:
            f[p] = f.get(p, 0) + 1
        out.append((f, 'SA3 all'))
    return out


def face_linear(n, q):
    """E[x_u x_v g], E[x_u (1-x_v) g], E[(1-x_u)(1-x_v) g], E[x_u g], E[(1-x_u) g], E[g] >= 0
    fuer Vertreter (u,v) der Stab(F)-Bahnen. F = {w: w_c = 0, c >= 2}."""
    F = [tuple([a, b] + [0] * (n - 2)) for a in range(q) for b in range(q)]
    fix_pairs = [(0, 0), (0, 1), (1, 0), (1, 1)] + ([(1, 2)] if q >= 3 else [])
    free_pairs = [(0, 0), (0, 1)]
    out = []

    def add(f, k, c):
        f[k] = f.get(k, 0) + c

    def Eg_x(u):                 # E[x_u g] = sum_w y({u,w}) - y({u})
        f = {}
        for w in F:
            add(f, key_of_words([u, w]), 1)
        add(f, ('1',), -1)
        return f

    Eg = {('1',): q * q, (): -1}
    out.append((dict(Eg), 'g'))
    seen1 = set()
    for fp in itertools.product(free_pairs, repeat=2):
        for cnt in itertools.product(range(n - 1), repeat=len(fix_pairs)):
            if sum(cnt) != n - 2:
                continue
            fixl = []
            for pr, c in zip(fix_pairs, cnt):
                fixl += [pr] * c
            u = tuple([fp[0][0], fp[1][0]] + [p[0] for p in fixl])
            v = tuple([fp[0][1], fp[1][1]] + [p[1] for p in fixl])
            if u not in seen1:
                seen1.add(u)
                fu = Eg_x(u)
                out.append((dict(fu), 'x g'))
                f = dict(Eg)
                for kk, vv in fu.items():
                    add(f, kk, -vv)
                out.append((f, '(1-x) g'))
            if u == v:
                continue
            # E[x_u x_v g]
            fuv = {}
            for w in F:
                add(fuv, key_of_words([u, v, w]), 1)
            add(fuv, key_of_words([u, v]), -1)
            out.append((dict(fuv), 'xx g'))
            fu, fv = Eg_x(u), Eg_x(v)
            f = dict(fu)
            for kk, vv in fuv.items():
                add(f, kk, -vv)
            out.append((f, 'x(1-x) g'))
            f = dict(fv)
            for kk, vv in fuv.items():
                add(f, kk, -vv)
            out.append((f, '(1-x)x g'))
            f = dict(Eg)
            for kk, vv in fu.items():
                add(f, kk, -vv)
            for kk, vv in fv.items():
                add(f, kk, -vv)
            for kk, vv in fuv.items():
                add(f, kk, vv)
            out.append((f, '(1-x)(1-x) g'))
    clean = []
    for f, lab in out:
        f = {k: v for k, v in f.items() if v != 0}
        clean.append((f, lab))
    return clean


# ------------------------------------------------------------------ Ziele
def objectives(n, q):
    """|C| = q^n y1, |C|^2 = q^n sum_u y({0,u}), |C|^3 = q^n sum_{u,v} y({0,u,v})."""
    lin = {('1',): q ** n}
    sq = {('1',): q ** n}
    for d in range(1, n + 1):
        sq[('2', d)] = q ** n * comb(n, d) * (q - 1) ** d
    cube = {}
    for cnt in itertools.product(range(n + 1), repeat=5):
        if sum(cnt) != n or (q < 3 and cnt[4]):
            continue
        k = key_from_counts(n, cnt)
        cube[k] = cube.get(k, 0) + q ** n * multinom(n, cnt) * (q - 1) ** (cnt[1] + cnt[2] + cnt[3]) * ((q - 1) * (q - 2)) ** cnt[4]
    return {'lin': lin, 'sq': sq, 'cube': cube}


# ------------------------------------------------------------------ exakte Momente eines Arrays
def moments_of_set(n, q, rows):
    rows = sorted(set(map(tuple, rows)))
    size = orbit_sizes(n, q)
    cnt = {}
    for r in range(1, 4):
        for T in itertools.combinations(rows, r):
            k = key_of_words(T)
            cnt[k] = cnt.get(k, 0) + 1
    return {k: Fraction(cnt.get(k, 0), size[k]) for k in size}


def covers(n, q, rows):
    S = set(map(tuple, rows))
    for i, j in itertools.combinations(range(n), 2):
        rest = [c for c in range(n) if c not in (i, j)]
        seen = set(tuple(r[c] for c in rest) for r in S)
        if len(seen) != q ** (n - 2):
            return False
    return True


def evalform(f, y):
    s = 0
    for k, v in f.items():
        s += v * (1 if k == () else y[k])
    return s

