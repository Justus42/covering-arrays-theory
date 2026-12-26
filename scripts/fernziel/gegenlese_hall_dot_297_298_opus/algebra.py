#!/usr/bin/env python3
"""Gegenlese Hall/Dot 297-298 (Opus): algebraische Proben, unabhaengig geschrieben.

A-1.2  Segres Tangentenlemma in homogener Produktform an Zufallsboegen (q=25,49),
       Kongruenz (S) an linearen Bogenfamilien (Kegelschnitt, h=0,1,2), Gegenbeispiel P-Q.
A-2.1  Matrix (D) aus dem Schnitt der geerbten Geraden mit beta0, beta1 (Brute Force).
A-2.3  Tabellenrechnung C-Hall; B-2.1 Budget (3) und Tabelle.
A-3.3  Produktparitaet: H, G, fehlende Werte, beide Paarungen.
B-1.2  Normalformen G0, G1, G2 an der echten Hall-Spreizung, Normformel (N).
B-1.4  Determinantenstufen (C2).
B-1.5  Gegenbeispiele G2/G2 und G1/G1 einschliesslich Regulus-/Gegenregulusprobe.
Nur Standardbibliothek.  Deterministisch (feste Seeds).
"""
import itertools
import random
import sys

# ---------------------------------------------------------------- F_p, F_q
def nonsq(p):
    sq = {x * x % p for x in range(1, p)}
    return min(x for x in range(2, p) if x not in sq)

def issq(x, p):
    return x % p != 0 and pow(x, (p - 1) // 2, p) == 1

class Fq:
    """F_q = F_p(th), th^2 = n; Elemente (a, b) = a + b th."""
    def __init__(self, p):
        self.p, self.n = p, nonsq(p)
        self.els = [(a, b) for a in range(p) for b in range(p)]
    def add(self, x, y): return ((x[0] + y[0]) % self.p, (x[1] + y[1]) % self.p)
    def sub(self, x, y): return ((x[0] - y[0]) % self.p, (x[1] - y[1]) % self.p)
    def neg(self, x): return ((-x[0]) % self.p, (-x[1]) % self.p)
    def mul(self, x, y):
        p, n = self.p, self.n
        return ((x[0] * y[0] + n * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)
    def norm(self, x): return (x[0] * x[0] - self.n * x[1] * x[1]) % self.p
    def inv(self, x):
        N = pow(self.norm(x), self.p - 2, self.p)
        return ((x[0] * N) % self.p, (-x[1] * N) % self.p)
    def conj(self, x): return (x[0], (-x[1]) % self.p)
    def sc(self, s, x): return ((s * x[0]) % self.p, (s * x[1]) % self.p)
    def pw(self, x, e):
        r = (1, 0)
        while e:
            if e & 1: r = self.mul(r, x)
            x = self.mul(x, x); e >>= 1
        return r
    def inFp(self, x): return x[1] == 0

# ---------------------------------------------------------------- 2x2 ueber F_p
def mm(A, B, p):
    a, b, c, d = A; e, f, g, h = B
    return ((a*e + b*g) % p, (a*f + b*h) % p, (c*e + d*g) % p, (c*f + d*h) % p)
def madd(A, B, p): return tuple((x + y) % p for x, y in zip(A, B))
def msub(A, B, p): return tuple((x - y) % p for x, y in zip(A, B))
def msc(s, A, p): return tuple((s * x) % p for x in A)
def mdet(A, p): return (A[0]*A[3] - A[1]*A[2]) % p
def mtr(A, p): return (A[0] + A[3]) % p
def minv(A, p):
    d = pow(mdet(A, p), p - 2, p); a, b, c, e = A
    return ((e*d) % p, (-b*d) % p, (-c*d) % p, (a*d) % p)
def vm(v, A, p): return ((v[0]*A[0] + v[1]*A[2]) % p, (v[0]*A[1] + v[1]*A[3]) % p)
I2 = (1, 0, 0, 1)
def allmats(p): return list(itertools.product(range(p), repeat=4))

def rank_mod(rows, p):
    m = [list(r) for r in rows]; rk = 0; ncol = len(m[0]) if m else 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(m)) if m[r][c] % p), None)
        if piv is None: continue
        m[rk], m[piv] = m[piv], m[rk]
        iv = pow(m[rk][c], p - 2, p)
        m[rk] = [(x * iv) % p for x in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][c] % p:
                f = m[r][c]; m[r] = [(x - f * y) % p for x, y in zip(m[r], m[rk])]
        rk += 1
    return rk

def dd_ok(Bi, Di, Bj, Dj, Bk, Dk, p):
    """6x6-Blockrang: Unbekannte Zeilen x,y,u; Gleichungen x D + y - u B = 0."""
    rows = []
    blocks = [(Di, Bi), (Dj, Bj), (Dk, Bk)]
    for r in range(2):  # Zeile x_r
        rows.append([D[2*r + s] for D, _ in blocks for s in range(2)])
    for r in range(2):  # Zeile y_r
        rows.append([1 if r == s else 0 for _ in blocks for s in range(2)])
    for r in range(2):  # Zeile u_r
        rows.append([(-B[2*r + s]) % p for _, B in blocks for s in range(2)])
    return rank_mod(rows, p) == 6

out = []
def say(*a):
    s = " ".join(str(x) for x in a); out.append(s); print(s)

# ================================================================ A-1.2 Segre
def proj_norm(F, v):
    """normiert projektive Koordinaten (Tripel ueber F_q)."""
    for x in v:
        if x != (0, 0):
            iv = F.inv(x); return tuple(F.mul(iv, y) for y in v)
    raise ValueError
def cross(F, u, v):
    return (F.sub(F.mul(u[1], v[2]), F.mul(u[2], v[1])),
            F.sub(F.mul(u[2], v[0]), F.mul(u[0], v[2])),
            F.sub(F.mul(u[0], v[1]), F.mul(u[1], v[0])))
def dot(F, l, x):
    s = (0, 0)
    for a, b in zip(l, x): s = F.add(s, F.mul(a, b))
    return s

def segre_random(p, trials, rng):
    F = Fq(p); q = p * p
    pts = list({proj_norm(F, v) for v in itertools.product(F.els, repeat=3) if v != ((0, 0),) * 3})
    good = bad = negdetect = 0
    for _ in range(trials):
        k = rng.randint(4, q - p)
        rng.shuffle(pts); K = []
        lines_used = set()
        for P in pts:
            if len(K) >= k: break
            ok = True
            for Q in K:
                l = proj_norm(F, cross(F, P, Q))
                if l in lines_used: ok = False; break
            if ok:
                for Q in K: lines_used.add(proj_norm(F, cross(F, P, Q)))
                K.append(P)
        t = q + 2 - len(K)
        Pa, Qa, Ra = K[0], K[1], K[2]
        def tangents(X):
            res = set()
            for Y in pts:
                if Y == X: continue
                l = proj_norm(F, cross(F, X, Y))
                if l in res: continue
                if all(dot(F, l, Z) != (0, 0) for Z in K if Z != X): res.add(l)
            # zufaellige Vertreter
            return [tuple(F.mul(c, x) for x in l) for l, c in ((l, rng.choice(F.els[1:])) for l in res)]
        TP, TQ, TR = tangents(Pa), tangents(Qa), tangents(Ra)
        assert len(TP) == len(TQ) == len(TR) == t
        def prod(T, X):
            r = (1, 0)
            for l in T: r = F.mul(r, dot(F, l, X))
            return r
        # zufaellige Vertreter der Punkte
        def rescale(X):
            c = rng.choice(F.els[1:])          # ein Skalar je Punkt
            return tuple(F.mul(c, x) for x in X)
        sP, sQ, sR = rescale(Pa), rescale(Qa), rescale(Ra)
        lhs = F.mul(F.mul(prod(TP, sQ), prod(TQ, sR)), prod(TR, sP))
        rhs = F.mul(F.mul(prod(TP, sR), prod(TQ, sP)), prod(TR, sQ))
        sign = (1, 0) if (t + 1) % 2 == 0 else ((p - 1) % p, 0)
        if lhs == F.mul(sign, rhs): good += 1
        else: bad += 1
        # Negativkontrolle: eine Tangente in P durch die Sekante P K[3] ersetzen
        sec = proj_norm(F, cross(F, Pa, K[3]))
        TPn = TP[1:] + [sec]
        lhn = F.mul(F.mul(prod(TPn, sQ), prod(TQ, sR)), prod(TR, sP))
        rhn = F.mul(F.mul(prod(TPn, sR), prod(TQ, sP)), prod(TR, sQ))
        if lhn != F.mul(sign, rhn): negdetect += 1
    return good, bad, negdetect

# Polynome homogen in U,V: Liste c[i] = Koeffizient von U^i V^(deg-i)
def pmul(F, a, b):
    r = [(0, 0)] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x == (0, 0): continue
        for j, y in enumerate(b):
            r[i + j] = F.add(r[i + j], F.mul(x, y))
    return r
def divide_by_UpV(F, f, p):
    """f homogen vom Grad t; teilt durch U^p V - U V^p. Rueckgabe Quotient oder None."""
    t = len(f) - 1
    if f[t] != (0, 0): return None  # Faktor V
    g = f[:]; quo = [(0, 0)] * (t - p)  # Quotient Grad t-p-1 -> Laenge t-p
    # U^pV - UV^p = U V (U^{p-1} - V^{p-1}); Division von oben (hoechste U-Potenz)
    for i in range(t - 1, p - 1 + 0, -1):
        c = g[i]
        if c == (0, 0): continue
        # Monom U^i V^(t-i) = U^{i-p} V^{t-i-1} * U^p V
        j = i - p
        if j < 0: return None
        quo[j] = c
        g[i] = F.sub(g[i], c)          # U^{j+p} V^{...}
        g[j + 1] = F.add(g[j + 1], c)  # - (-U^{j+1} V^{...+p})
    if any(x != (0, 0) for x in g): return None
    return quo

def segre_congruence(p, h, rng):
    """Lineare Familie K(u)={(m, w(u) m^2)} u {V_inf}, M = sichtbare geerbte Steigungen.
    Tangenten an P_m: Punkte x=-w(m+n), n in (F_q \\ M) u {m}. Pruefe (S)."""
    F = Fq(p)
    allm = [x for x in F.els if x[1] != 0]
    hidden = rng.sample(allm, h)
    M = [m for m in allm if m not in hidden]
    t = p + 1 + h
    alpha, beta = (1, 0), (rng.randrange(p), 1)  # w(U,V) = alpha U + beta V, F_p-Isomorphismus
    notM = [z for z in F.els if z not in M]
    def dinf(m):
        r = (1, 0)
        for z in notM: r = F.mul(r, F.sub(m, z))
        return r
    def tanprod(m, k):  # Produkt der t Linearformen l_{m,n;k}(U,V) = (k-m)(k-n) w(U,V)
        poly = [(1, 0)]
        for n in notM + [m]:
            c = F.mul(F.sub(k, m), F.sub(k, n))
            poly = pmul(F, poly, [F.mul(c, beta), F.mul(c, alpha)])  # [V-Koeff, U-Koeff]
        return poly
    sign = (1, 0) if (t + 1) % 2 == 0 else (p - 1, 0)
    ok = zero = 0
    for _ in range(20):
        m, k = rng.sample(M, 2)
        L = [F.mul(dinf(m), c) for c in tanprod(m, k)]
        R = [F.mul(F.mul(sign, dinf(k)), c) for c in tanprod(k, m)]
        diff = [F.sub(a, b) for a, b in zip(L, R)]
        quo = divide_by_UpV(F, diff, p)
        if quo is not None and len(quo) == h + 1: ok += 1
        if all(x == (0, 0) for x in diff): zero += 1
    return ok, zero, len(M), t

def counterexample_PQ(p):
    F = Fq(p); bad = 0; cnt = 0
    for al in F.els:
        if al[1] == 0: continue
        alp = F.pw(al, p)
        lin1 = [F.neg(al), (1, 0)]       # U - al V  -> [V-Koeff, U-Koeff]
        lin2 = [F.neg(alp), (1, 0)]
        P = [(1, 0)]; Q = [(1, 0)]
        for _ in range(p + 1): P = pmul(F, P, lin1); Q = pmul(F, Q, lin2)
        d = [F.sub(a, b) for a, b in zip(P, Q)]
        c = F.sub(alp, al)
        want = [(0, 0)] * (p + 2); want[p] = c; want[1] = F.neg(c)
        cnt += 1
        # gleiche Werte auf F_p^2
        same = all(sum_eval(F, P, U, V) == sum_eval(F, Q, U, V) for U in range(p) for V in range(p))
        if d != want or not same or c == (0, 0): bad += 1
    return cnt, bad
def sum_eval(F, poly, U, V):
    r = (0, 0); t = len(poly) - 1
    for i, c in enumerate(poly):
        r = F.add(r, F.sc(pow(U, i, F.p) * pow(V, t - i, F.p) % F.p, c))
    return r

# ================================================================ A-2.1 Matrix (D)
def hall_D_bruteforce(p):
    F = Fq(p); n = F.n; res = {}
    for m in F.els:
        if m[1] == 0: continue
        rows = []
        for X, Y in ((1, 0), (0, 1)):
            # Gerade der Steigung m durch (X,Y) in F_p^2; Punkt th*(X',Y') auf ihr
            sol = [(Xp, Yp) for Xp in range(p) for Yp in range(p)
                   if F.sub((0, Yp), F.mul(m, (0, Xp))) == F.sub((Y, 0), F.mul(m, (X, 0)))]
            assert len(sol) == 1
            rows.append(sol[0])
        res[m] = (rows[0][0], rows[0][1], rows[1][0], rows[1][1])
    return res

def check_D(p):
    F = Fq(p); n = F.n; ninv = pow(n, p - 2, p)
    D = hall_D_bruteforce(p)
    okf = 0
    for (a, b), Dm in D.items():
        bn = b * n % p; ib = pow(bn, p - 2, p)
        formula = (a * ib % p, (a * a * ib - b) % p, (-ib) % p, (-a * ib) % p)
        okf += formula == Dm
    tr0 = all(mtr(x, p) == 0 for x in D.values())
    det = all(mdet(x, p) == (-ninv) % p for x in D.values())
    sq = all(mm(x, x, p) == msc(ninv, I2, p) for x in D.values())
    distinct = len(set(D.values())) == len(D)
    cls = {A for A in allmats(p) if mtr(A, p) == 0 and mdet(A, p) == (-ninv) % p}
    same = cls == set(D.values())
    diffs = all(mdet(msub(x, y, p), p) for x, y in itertools.combinations(D.values(), 2))
    # Richtung y = -x D_m ist S_m:  v = x + th y, v2 = m v1
    dirok = True
    for m, Dm in D.items():
        for x in ((1, 0), (0, 1)):
            y = vm(x, msc(p - 1, Dm, p), p)
            v1, v2 = (x[0], y[0]), (x[1], y[1])
            if v2 != F.mul(m, v1): dirok = False
    # spurfreie Baer-Paare: Multiplikation mit th auf F^*/F_p^*
    classes = {}
    for a in F.els:
        if a == (0, 0): continue
        key = min(F.sc(s, a) for s in range(1, p))
        classes[key] = 1
    pairs = set(); fix = 0
    for c in classes:
        d = min(F.sc(s, F.mul((0, 1), c)) for s in range(1, p))
        if d == c: fix += 1
        pairs.add(frozenset((c, d)))
    return dict(n=len(D), formula=okf, tr0=tr0, det=det, sq=sq, distinct=distinct, klasse=same,
                diffs=diffs, richtung=dirok, baer=len(classes), paare=len(pairs), fix=fix)

# ================================================================ A-3.3 Paritaet
def parity(p):
    F = Fq(p); q = p * p
    two = (2, 0); one = (1, 0)
    Z = [z for z in F.els if z not in ((0, 0), (1, 0), (2, 0))]
    A = {z: F.inv(F.mul(two, z)) for z in Z}
    B = {z: F.neg(F.inv(F.sub(z, one))) for z in Z}
    C = {z: F.inv(F.mul(two, F.sub(z, two))) for z in Z}
    inj = all(len(set(S.values())) == len(Z) and (0, 0) not in S.values() for S in (A, B, C))
    QAB = {z: F.mul(A[z], F.inv(B[z])) for z in Z}
    QBC = {z: F.mul(B[z], F.inv(C[z])) for z in Z}
    QAC = {z: F.mul(A[z], F.inv(C[z])) for z in Z}
    qinj = all(len(set(S.values())) == len(Z) and (0, 0) not in S.values() for S in (QAB, QBC, QAC))
    H = all(F.mul(QAB[z], QBC[z]) == QAC[z] for z in Z)
    # G: 3x3-Determinante ueber F_q fuer alle Dreier
    def det3(m):
        a, b, c = m
        t1 = F.mul(a[0], F.sub(F.mul(b[1], c[2]), F.mul(b[2], c[1])))
        t2 = F.mul(a[1], F.sub(F.mul(b[0], c[2]), F.mul(b[2], c[0])))
        t3 = F.mul(a[2], F.sub(F.mul(b[0], c[1]), F.mul(b[1], c[0])))
        return F.add(F.sub(t1, t2), t3)
    G = all(det3(((A[x], A[y], A[w]), (B[x], B[y], B[w]), (C[x], C[y], C[w]))) != (0, 0)
            for x, y, w in itertools.combinations(Z, 3))
    units = [x for x in F.els if x != (0, 0)]
    missA = [x for x in units if x not in set(A.values())]
    missB = [x for x in units if x not in set(B.values())]
    missQ = [x for x in units if x not in set(QAB.values())]
    pair_ok = 0
    for perm in itertools.permutations(missB):
        got = sorted(F.mul(a, F.inv(b)) for a, b in zip(missA, perm))
        if got == sorted(missQ): pair_ok += 1
    prod = (1, 0)
    for x in units: prod = F.mul(prod, x)
    return dict(q=q, idx=len(Z), inj=inj, qinj=qinj, H=H, G=G, fehlend=(len(missA), len(missB), len(missQ)),
                paarungen_ok=pair_ok, prod_alle=prod)

# ================================================================ B-1.2 Normalformen
def subspace_vectors(basis, p):
    return {tuple(sum(c * b[i] for c, b in zip(cs, basis)) % p for i in range(4))
            for cs in itertools.product(range(p), repeat=len(basis))}

def hall_components(p):
    """Hall-Spreizung in F_q^2 = F_p^4 (Koord. Re v1, Im v1, Re v2, Im v2).
    Rueckgabe: geerbte {m: basis}, abgeleitete {alpha: basis}, regulaere R-Komponenten."""
    F = Fq(p)
    def vec(v1, v2): return (v1[0], v1[1], v2[0], v2[1])
    inh = {}
    for m in F.els:
        if m[1] == 0: continue
        inh[m] = [vec(x, F.mul(m, x)) for x in ((1, 0), (0, 1))]
    der = {}
    for a in F.els:
        if a == (0, 0): continue
        key = min(F.sc(s, a) for s in range(1, p))
        der[key] = [vec(F.mul(a, (1, 0)), (0, 0)), vec((0, 0), F.mul(a, (1, 0)))]
    return F, inh, der

def graph_matrix(E0, Einf, S, p):
    """S = {x E0 + (x G) Einf}; E0,Einf,S je 2 Basisvektoren in F_p^4."""
    # loese s_i = x_i E0 + y_i Einf
    basis = E0 + Einf
    def coords(v):
        for c in itertools.product(range(p), repeat=4):
            if tuple(sum(cc * b[i] for cc, b in zip(c, basis)) % p for i in range(4)) == tuple(v):
                return c
        raise ValueError
    X = []; Y = []
    for s in S:
        c = coords(s); X.append(c[:2]); Y.append(c[2:])
    Xm = (X[0][0], X[0][1], X[1][0], X[1][1]); Ym = (Y[0][0], Y[0][1], Y[1][0], Y[1][1])
    if mdet(Xm, p) == 0: return None
    return mm(minv(Xm, p), Ym, p)

def rand_basis(B, p, rng):
    while True:
        a, b, c, d = (rng.randrange(p) for _ in range(4))
        if (a * d - b * c) % p:
            return [tuple((a * B[0][i] + b * B[1][i]) % p for i in range(4)),
                    tuple((c * B[0][i] + d * B[1][i]) % p for i in range(4))]

def affine_dim(mats, p):
    base = mats[0]
    return rank_mod([msub(m, base, p) for m in mats[1:]], p)

def normal_forms(p, rng, trials=3):
    F, inh, der = hall_components(p)
    res = []
    keys_i = list(inh); keys_d = list(der)
    for _ in range(trials):
        # d=0: beide Achsen geerbt
        m1, m2 = rng.sample(keys_i, 2)
        E0, Ei = rand_basis(inh[m1], p, rng), rand_basis(inh[m2], p, rng)
        G = [graph_matrix(E0, Ei, inh[m], p) for m in keys_i if m not in (m1, m2)]
        assert all(g is not None for g in G)
        span = rank_mod(G, p)
        lin = subspace_vectors_m(G, p)
        r0 = (len(G) == p * p - p - 2 and span == 2 and all(mdet(x, p) for x in lin if x != (0, 0, 0, 0)))
        # d=1: Null-Achse abgeleitet, Fern-Achse geerbt
        a1 = rng.choice(keys_d); m1 = rng.choice(keys_i)
        E0, Ei = rand_basis(der[a1], p, rng), rand_basis(inh[m1], p, rng)
        G = [graph_matrix(E0, Ei, inh[m], p) for m in keys_i if m != m1]
        assert all(g is not None for g in G)
        adim = affine_dim(G, p)
        # affine Ebene erzeugen und nichtsingulaere Punkte vergleichen
        base = G[0]; dirs = [msub(g, base, p) for g in G[1:]]
        dbasis = []
        for d in dirs:
            if rank_mod(dbasis + [d], p) > len(dbasis): dbasis.append(d)
            if len(dbasis) == 2: break
        plane = {madd(base, madd(msc(s, dbasis[0], p), msc(t, dbasis[1], p), p), p) for s in range(p) for t in range(p)}
        nonsing = {x for x in plane if mdet(x, p)}
        dirfield = all(mdet(madd(msc(s, dbasis[0], p), msc(t, dbasis[1], p), p), p) for s in range(p) for t in range(p) if (s, t) != (0, 0))
        r1 = (adim == 2 and nonsing == set(G) and len(plane) - len(nonsing) == p + 1 and dirfield)
        # reziprok: Achsen vertauscht -> inverse Graphmatrizen
        Gr = [graph_matrix(Ei, E0, inh[m], p) for m in keys_i if m != m1]
        r1r = set(Gr) == {minv(g, p) for g in G}
        # d=2: beide abgeleitet
        a1, a2 = rng.sample(keys_d, 2)
        E0, Ei = rand_basis(der[a1], p, rng), rand_basis(der[a2], p, rng)
        G = [graph_matrix(E0, Ei, inh[m], p) for m in keys_i]
        assert all(g is not None for g in G)
        dets = {mdet(g, p) for g in G}
        # angepasste Basis: z = x + lam y, lam = a2/a1, Basis e1=a1*(1,0)?  Hier: E0 = a1*F_p^2, Einf = a2*F_p^2
        lam = F.mul(a2, F.inv(a1))
        E0s = [(a1[0], a1[1], 0, 0), (0, 0, a1[0], a1[1])]
        Eis = [(a2[0], a2[1], 0, 0), (0, 0, a2[0], a2[1])]
        Gs = [graph_matrix(E0s, Eis, inh[m], p) for m in keys_i]
        t_ = (lam[0] + F.conj(lam)[0]) % p  # Spur von lam
        d0 = F.norm(lam)
        id0 = pow(d0, p - 2, p)
        want_tr = (-t_ * id0) % p; want_det = id0
        chars = {(mtr(g, p), mdet(g, p)) for g in Gs}
        cls = {A for A in allmats(p) if mtr(A, p) == want_tr and mdet(A, p) == want_det}
        r2 = (len(dets) == 1 and 0 not in dets and len(set(G)) == p * p - p and chars == {(want_tr, want_det)}
              and set(Gs) == cls and not issq((want_tr * want_tr - 4 * want_det) % p, p) and (want_tr * want_tr - 4 * want_det) % p != 0)
        res.append((r0, r1, r1r, r2))
    return res

def subspace_vectors_m(G, p):
    basis = []
    for g in G:
        if rank_mod(basis + [g], p) > len(basis): basis.append(g)
    return {tuple(sum(c * b[i] for c, b in zip(cs, basis)) % p for i in range(4)) for cs in itertools.product(range(p), repeat=len(basis))}

# ================================================================ B-1.4 Determinantenstufen
def det_levels(p):
    Ms = allmats(p)
    traceless_irr = [T for T in Ms if mtr(T, p) == 0 and mdet(T, p) and not issq((-mdet(T, p)) % p, p)]
    fields = {}
    for T in traceless_irr:
        key = min(msc(s, T, p) for s in range(1, p))
        fields[key] = [madd(msc(a, I2, p), msc(b, T, p), p) for a in range(p) for b in range(p)]
    mx_aff = mx_hom = 0
    for T, K in fields.items():
        anti = [C for C in Ms if C != (0, 0, 0, 0) and madd(mm(T, C, p), mm(C, T, p), p) == (0, 0, 0, 0)]
        for C in anti:
            lv = {}
            for a in K:
                d = mdet(madd(a, C, p), p)
                if d: lv[d] = lv.get(d, 0) + 1
            mx_aff = max(mx_aff, max(lv.values()))
        lv = {}
        for a in K:
            d = mdet(a, p)
            if d: lv[d] = lv.get(d, 0) + 1
        mx_hom = max(mx_hom, max(lv.values()))
    return len(fields), mx_aff, mx_hom

# ================================================================ B-1.5 Gegenbeispiele
def counter_G2(p):
    n = nonsq(p); mu = pow(n, p - 2, p)
    Ds = [A for A in allmats(p) if mtr(A, p) == 0 and mm(A, A, p) == msc(mu, I2, p)]
    out_ = []
    for lam in range(1, p):
        As = [madd(D, msc(lam, I2, p), p) for D in Ds]
        Bs = [madd(msc(mu, I2, p), msc(lam, D, p), p) for D in Ds]
        okAD = all(mm(a, D, p) == b for a, D, b in zip(As, Ds, Bs))
        inv = all(mdet(x, p) for x in As + Bs)
        chA = {(mtr(a, p), mdet(a, p)) for a in As}; chB = {(mtr(b, p), mdet(b, p)) for b in Bs}
        irr = all(not issq((s * s - 4 * d) % p, p) and (s * s - 4 * d) % p for s, d in chA | chB)
        diffs = all(mdet(msub(x[i], x[j], p), p) for x in (As, Bs, Ds) for i, j in itertools.combinations(range(len(Ds)), 2))
        ddneg = all(not dd_ok(Bs[i], Ds[i], Bs[j], Ds[j], Bs[k], Ds[k], p) for i, j, k in itertools.combinations(range(len(Ds)), 3))
        out_.append((len(Ds), okAD and inv and len(chA) == 1 and len(chB) == 1 and irr and diffs, ddneg))
    return out_

def two_dim_subspaces(p):
    """alle 2-dim. Teilraeume von F_p^4 als frozenset ihrer Vektoren (RREF-Aufzaehlung)."""
    seen = []
    for c1, c2 in itertools.combinations(range(4), 2):
        f1 = [k for k in range(c1 + 1, 4) if k != c2]
        f2 = [k for k in range(c2 + 1, 4)]
        for v1 in itertools.product(range(p), repeat=len(f1)):
            for v2 in itertools.product(range(p), repeat=len(f2)):
                r1 = [0] * 4; r2 = [0] * 4
                r1[c1] = 1; r2[c2] = 1
                for k, x in zip(f1, v1): r1[k] = x
                for k, x in zip(f2, v2): r2[k] = x
                seen.append(frozenset(tuple((a * r1[k] + b * r2[k]) % p for k in range(4)) for a in range(p) for b in range(p)))
    assert len(seen) == p**4 + p**3 + 2 * p**2 + p + 1
    return seen

def counter_G1(p, rng, nsamples=6):
    n = nonsq(p); mu = pow(n, p - 2, p)
    T0 = (0, n, 1, 0)                     # T0^2 = n I
    tau = (1, 0, 0, p - 1)                # tau T0 = -T0 tau, tau^2 = I
    assert madd(mm(T0, tau, p), mm(tau, T0, p), p) == (0, 0, 0, 0)
    K = [madd(msc(a, I2, p), msc(b, T0, p), p) for a in range(p) for b in range(p)]
    Kst = [k for k in K if mdet(k, p)]
    js = [j for j in Kst if mdet(j, p) == mu]
    results = []
    allsubs = two_dim_subspaces(p) if p <= 7 else None
    for _ in range(nsamples):
        c = rng.choice(Kst); j = rng.choice(js)
        C = mm(c, tau, p); J = mm(j, tau, p)
        assert mm(J, J, p) == msc(mu, I2, p) and mtr(J, p) == 0
        As = [madd(a, C, p) for a in K if mdet(madd(a, C, p), p)]
        Bs = [mm(J, A, p) for A in As]
        Ds = [mm(minv(A, p), mm(J, A, p), p) for A in As]
        mult = {}
        for D in Ds: mult[D] = mult.get(D, 0) + 1
        hist = sorted({(v, list(mult.values()).count(v)) for v in mult.values()})
        # ein Vertreter je D
        rep = {}
        for A, B, D in zip(As, Bs, Ds):
            rep.setdefault(D, (A, B, D))
        R = list(rep.values())
        diffs = all(mdet(msub(R[i][t], R[k][t], p), p) for i, k in itertools.combinations(range(len(R)), 2) for t in range(3))
        fails = sum(1 for i, k, l in itertools.combinations(range(len(R)), 3)
                    if not dd_ok(R[i][1], R[i][2], R[k][1], R[k][2], R[l][1], R[l][2], p))
        tot = len(R) * (len(R) - 1) * (len(R) - 2) // 6
        geo = None
        if allsubs is not None:
            # regulaere Spreizung S' = {graph(a+C)} u {E_inf}; E0 = {(u,0)} soll im Gegenregulus liegen
            def graph(G): return frozenset(tuple(list(u) + list(vm(u, G, p))) for u in itertools.product(range(p), repeat=2))
            comps = [graph(madd(a, C, p)) for a in K]
            Einf = frozenset((0, 0, v1, v2) for v1 in range(p) for v2 in range(p))
            E0 = frozenset((u1, u2, 0, 0) for u1 in range(p) for u2 in range(p))
            zero = (0, 0, 0, 0)
            spread_ok = len(set().union(*comps, Einf)) == p ** 4 and all(len(X & Y) == 1 for X, Y in itertools.combinations(comps + [Einf], 2))
            Rg = [X for X in comps if len(X & E0) > 1]
            opp = [S for S in allsubs if all(len(S & X) == p for X in Rg)]
            unionR = set().union(*Rg)
            geo = (spread_ok and len(Rg) == p + 1 and len(opp) == p + 1 and E0 in opp
                   and all(len(X & Y) == 1 for X, Y in itertools.combinations(opp, 2))
                   and set().union(*opp) == unionR and len(Einf & E0) == 1)
        results.append((len(As), len(mult), hist, diffs, fails, tot, geo))
    return results

# ================================================================ Tabellen
def tables():
    rows = []
    for p in (5, 7, 11, 13):
        for h in (0, 1, 2):
            M = p * p - p - h
            rows.append(("A-2.3", p, h, "RR", M > 2 * (p + 1), "R+H(Achsen regulaer)", M - (p + 1) > 2 * (p + 1), "HH", M - 2 * (p + 1) > 2 * (p + 1)))
    brows = []
    for p in (5, 7, 11, 13):
        for h in (0, 1):
            M = p * p - p - h
            C = 2 * (p + 1); C1 = (p + 1) ** 2 / 2; C2 = p + 1
            b = {"R": 0, "H0": p + 1, "H1": p, "H2": p - 1}
            res = {}
            for x, y, bound in (("R", "R", C), ("R", "H0", C), ("R", "H1", C1), ("R", "H2", C2), ("H0", "H0", C), ("H0", "H1", C1),
                                ("H0", "H2", C2), ("H1", "H2", C2)):
                res[x + "/" + y] = (M - b[x] - b[y], bound, M - b[x] - b[y] > bound)
            brows.append((p, h, res))
    return rows, brows

def main():
    rng = random.Random(20261226)
    say("== A-1.2 Segre homogen, Zufallsboegen (Punkt- und Tangentenvertreter zufaellig)")
    for p, tr in ((5, 40), (7, 15)):
        g, b, nd = segre_random(p, tr, rng)
        say(f"q={p*p}: Dreiecke {g+b}, Identitaet T_P(Q)T_Q(R)T_R(P)=(-1)^(t+1)T_P(R)T_Q(P)T_R(Q) gilt {g}, verletzt {b}; Negativkontrolle (Sekante statt Tangente) erkannt {nd}/{g+b}")
    say("== A-1.2 Kongruenz (S) an linearer Kegelschnittfamilie (Positivkontrolle)")
    for p in (5, 7):
        for h in (0, 1, 2):
            ok, zero, nM, t = segre_congruence(p, h, rng)
            say(f"p={p} h={h} |M|={nM} t={t}: (S) mit Restquotient vom Grad h in {ok}/20 Paaren, davon linke Seite identisch 0: {zero}")
    say("== A-1.2 Gegenbeispiel P-Q = (al^p-al)(U^pV-UV^p), P=Q auf F_p^2")
    for p in (5, 7, 11):
        cnt, bad = counterexample_PQ(p)
        say(f"p={p}: alle al ausserhalb F_p: {cnt}, Abweichungen {bad}")
    say("== A-2.1 Matrix (D) per Schnittpunkt (Brute Force)")
    for p in (5, 7, 11):
        say(f"p={p}:", check_D(p))
    say("== A-3.3 Produktparitaet")
    for p in (5, 7):
        say(f"p={p}:", parity(p))
    say("== B-1.2 Normalformen an der Hall-Spreizung (zufaellige Achsen und Basen) [G0, G1, G1 reziprok, G2]")
    for p in (5, 7):
        r = normal_forms(p, rng, trials=3)
        say(f"p={p}:", r)
    say("== B-1.4 Determinantenstufen (C2): max. Urbilder je Nichtnullstufe, affin / homogen")
    for p in (5, 7):
        nf, ma, mh = det_levels(p)
        say(f"p={p}: Koerper {nf}, affin max {ma}, homogen max {mh} (Schranke p+1={p+1})")
    say("== B-1.5 Gegenbeispiel G2/G2 [(|D|, Struktur ok, alle Dreier DD-negativ) je lambda]")
    for p in (5, 7):
        say(f"p={p}:", counter_G2(p))
    say("== B-1.5 Gegenbeispiel G1/G1 [(#A, #D, Vielfachheiten, Differenzen ok, DD-negative Dreier, Dreier, Regulus/Gegenregulus ok)]")
    for p in (5, 7):
        say(f"p={p}:", counter_G1(p, rng, nsamples=4 if p == 7 else 6))
    say("== Tabellen")
    rows, brows = tables()
    for r in rows: say(*r)
    for p, h, res in brows: say("B-2.1", p, h, res)

if __name__ == "__main__":
    main()
