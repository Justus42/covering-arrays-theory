#!/usr/bin/env python3
"""H4-Moonshot, Rechnung 1: Drei-Punkt-Relaxation fuer MDS-Codes (n, q^k, n-k+1)_q, exakt.

Frage: Schliesst die Tripelstufe (Schrijver / Gijswijt-Schrijver-Tanaka, Terwilliger-Algebra von
H(n, q)), verschaerft um alle Design-Gleichungen der Staerke k, einen MDS-Code der Laenge q + 2 aus?

Konfiguration c = (c0..c4) eines geordneten Tripels (x, y, z), Summe n; je Koordinate:
  0: x = y = z   1: y != x = z   2: z != x = y   3: y = z != x   4: alle verschieden.
  i = d(x,y) = c1+c3+c4,  j = d(x,z) = c2+c3+c4,  l = d(y,z) = c1+c2+c4.
  Lambda_c = #{(x,y,z) in C^3 mit Konfiguration c},  x_c = Lambda_c / (|C| gamma_c),
  gamma_c = #{(y,z) mit Konfiguration c zu festem x},  v_c = x_c q^(2(n-k)) (Dichte gegen Zufall).
Bedingungen an v:
  (D) v_c = 0, falls eines von i, j, l in 1..d-1 liegt (oder A_w = 0 fuer eines davon).
  (P) Sind zwei der drei Woerter gleich, so ist x_c = A_w / (C(n,w)(q-1)^w) (MDS-Gewichte).
  (S) v ist invariant unter Permutation von (c1, c2, c3) (Rollentausch von x, y, z).
  (M) fuer jedes i und jedes s = (s0..s4) mit |s| = k:
        sum_{c: i(c)=i} prod_r C(c_r, s_r) gamma_c x_c
          = Multinom(n; s, n-k) C(n-k, i-s1-s3-s4) A_i / C(n,i) (q-1)^s2 (q-2)^s4.
      (x in C; y in C im Abstand i, je Traeger A_i / C(n,i) Woerter; z in C ist durch seine Werte auf
      k Koordinaten bestimmt. Gleichungen mit |s| < k folgen durch Summation.)
  (N) 0 <= x_c <= x_Paar fuer jedes der drei Paare.
  (R) R = sum_c x_c M_c >= 0 und R' = sum_c (x_{l(c)} - x_c) M_c >= 0.
Blockzerlegung: C^q = U + W je Koordinate (U = <e_0, u>, W = Summe-Null auf den q-1 anderen Symbolen),
T(n, q) = Sym^n(A_1), A_1 = M_2 + C; Bloecke (a, k') der Groesse n - a - 2k' + 1. Gerechnet wird mit der
rationalen, zu den symmetrischen Bloecken kongruenten Form (Eintrag S * beta / (q-1)^t').

Rechnung: (D), (P), (S), (M) exakt ueber Q geloest: v = v0 + N w, dim w = "frei". Danach Schnittebenen:
Tschebyschow-Zentrum (Gleitkomma-LP, nur als Vorschlag) des Polytops (N) plus Schnitte; an einem rationalen
Punkt w wird jeder Block exakt auf PSD geprueft (Kongruenz-Elimination ueber Q); ein Verstoss liefert einen
rationalen Vektor u und den exakten Schnitt u^T B(w') u >= 0. Das Urteil ist in beiden Richtungen exakt:
  zulaessig   = ein rationaler Punkt erfuellt (N) und alle Bloecke exakt;
  unzulaessig = exakter Farkas-Beleg (exakter Simplex ueber Q) aus Zeilen von (N) und Schnitten.

Aufruf:  tripel.py selftest | cell q n k [--punkt] [-v] | table
"""
import itertools
import sys
import time
from fractions import Fraction as Fr
from math import comb, factorial, sqrt

import numpy as np

def configs(n):
    for c0 in range(n + 1):
        for c1 in range(n + 1 - c0):
            for c2 in range(n + 1 - c0 - c1):
                for c3 in range(n + 1 - c0 - c1 - c2):
                    yield (c0, c1, c2, c3, n - c0 - c1 - c2 - c3)


def dists(c):
    return c[1] + c[3] + c[4], c[2] + c[3] + c[4], c[1] + c[2] + c[4]


def multinom(n, parts):
    r = factorial(n)
    for p in parts:
        r //= factorial(p)
    return r


def gamma(n, q, c):
    return multinom(n, c) * (q - 1) ** (c[1] + c[2] + c[3]) * ((q - 1) * (q - 2)) ** c[4]


def mds_weights(n, q, k):
    d = n - k + 1
    A = [0] * (n + 1)
    A[0] = 1
    for w in range(d, n + 1):
        A[w] = comb(n, w) * sum((-1) ** s * comb(w, s) * (q ** (w - d + 1 - s) - 1) for s in range(w - d + 1))
    assert sum(A) == q ** k and min(A) >= 0
    return A


def canon(c):
    a = sorted((c[1], c[2], c[3]))
    return (c[0], a[0], a[1], a[2], c[4])


# ---------------------------------------------------------------- Blockzerlegung
def beta(m, i, j, k, t):
    return sum((-1) ** (u - t) * comb(u, t) * comb(m - 2 * k, u - k) * comb(m - k - u, i - u) * comb(m - k - u, j - u)
               for u in range(max(t, k), min(m - k, i, j) + 1))


def block_coeffs(n, q):
    """{(a, kk): {c: (i'-kk, j'-kk, Koeffizient in Q)}}; rationale Form B~. Die symmetrische Form ist
    D B~ D mit D = diag((q-1)^(i'/2) / sqrt(C(m-2kk, i'-kk)))."""
    out = {}
    for a in range(n + 1):
        m = n - a
        for kk in range(m // 2 + 1):
            d = {}
            for c in configs(n):
                tp = c[3] + c[4] - a
                if tp < 0:
                    continue
                ip, jp = c[1] + tp, c[2] + tp
                if not (kk <= ip <= m - kk and kk <= jp <= m - kk):
                    continue
                S = sum((-1) ** (a - g) * comb(a, g) * comb(tp, c[3] - g) * (q - 2) ** (c[4] - a + g)
                        for g in range(max(0, a - c[4]), min(a, c[3]) + 1))
                if S == 0:
                    continue
                b = beta(m, ip, jp, kk, tp)
                if b:
                    d[c] = (ip - kk, jp - kk, Fr(S * b, (q - 1) ** tp))
            out[(a, kk)] = d
    return out


def dscale(n, q, a, kk):
    m = n - a
    return [sqrt((q - 1) ** ip / comb(m - 2 * kk, ip - kk)) for ip in range(kk, m - kk + 1)]


def selftest():
    """Blockformeln gegen die volle q^n x q^n-Matrix: gleiche Eigenwerte mit Vielfachheiten."""
    rng = np.random.default_rng(1)
    for n, q in ((2, 3), (3, 3), (4, 3), (3, 4), (2, 5), (3, 5), (5, 2), (4, 4)):
        words = list(itertools.product(range(q), repeat=n))
        N = len(words)
        cf = {}
        for c in configs(n):
            cc = (c[0], c[2], c[1], c[3], c[4])  # y <-> z, damit die Matrix symmetrisch ist
            cf[c] = cf[cc] = cf.get(c, cf.get(cc, rng.normal()))
        M = np.zeros((N, N))
        for a, y in enumerate(words):
            for b, z in enumerate(words):
                c = [0] * 5
                for yy, zz in zip(y, z):
                    c[0 if yy == 0 and zz == 0 else 1 if zz == 0 else 2 if yy == 0 else 3 if yy == zz else 4] += 1
                M[a, b] = cf[tuple(c)]
        ev_full = np.sort(np.linalg.eigvalsh(M))
        ev = []
        blocks = block_coeffs(n, q)
        for (a, kk), d in blocks.items():
            m = n - a
            size = m - 2 * kk + 1
            D = dscale(n, q, a, kk)
            B = np.zeros((size, size))
            for c, (ip, jp, val) in d.items():
                B[ip, jp] += cf[c] * float(val) * D[ip] * D[jp]
            assert np.allclose(B, B.T, atol=1e-9), (n, q, a, kk)
            mult = comb(n, a) * (q - 2) ** a * (comb(m, kk) - (comb(m, kk - 1) if kk else 0))
            ev += list(np.repeat(np.linalg.eigvalsh(B), mult))
        ev = np.sort(np.array(ev))
        ok = len(ev) == N and np.allclose(ev, ev_full, atol=1e-7 * max(1, abs(ev_full).max()))  # nur Selbsttest
        print(f"selftest n={n} q={q}: dim {N}, Bloecke {len(blocks)}, Eigenwerte gleich: {ok}")
        assert ok
    # Gleichungen (M), (P), (S), (D) und (R) an echten Codes (Reed-Solomon mit Punkt im Unendlichen, q prim)
    for q, k in ((5, 2), (5, 3), (5, 4), (7, 3), (7, 4)):
        n = q + 1
        C = [tuple([sum(a[i] * pow(t, i, q) for i in range(k)) % q for t in range(q)] + [a[k - 1]])
             for a in itertools.product(range(q), repeat=k)]
        Lam = {}
        x = C[0]                      # Nullwort; der Code ist linear, also genuegt x = 0 (mal |C|)
        assert not any(x)
        for y in C:
            for z in C:
                c = [0] * 5
                for a, b, cc in zip(x, y, z):
                    c[0 if a == b == cc else 1 if a == cc else 2 if a == b else 3 if b == cc else 4] += 1
                Lam[tuple(c)] = Lam.get(tuple(c), 0) + len(C)
        mod = build(n, q, k)
        xs = {c: Fr(Lam.get(c, 0), len(C) * gamma(n, q, c)) for c in configs(n)}
        assert all(xs[c] == val for c, val in mod['fixed'].items())
        assert all(len({xs[c] for c in cs}) == 1 for cs in mod['free'].values())
        v = [xs[o] * mod['scale'] for o in mod['orbs']]
        assert all(sum(cf * v[t] for t, cf in row.items()) == b for row, b in zip(mod['rows'], mod['rhs']))
        cons, rk, v0, N = eliminate(mod)
        bl = blocks_exact(mod, v, [])
        ok = all(psd_cut(exact_block(B, [])) is None for B in bl)
        print(f"selftest RS({n},{k})_{q}: {len(mod['rows'])} Gleichungen erfuellt, Rang {rk} von {len(v)}, "
              f"{len(bl)} Bloecke exakt PSD: {ok}")
        assert ok
    # psd_cut an Zufallsmatrizen
    for trial in range(200):
        sz = int(rng.integers(1, 6))
        G = [[Fr(int(rng.integers(-3, 4))) for _ in range(sz)] for _ in range(int(rng.integers(1, 6)))]
        M = [[sum(g[a] * g[b] for g in G) for b in range(sz)] for a in range(sz)]
        assert psd_cut(M) is None
        a = int(rng.integers(0, sz))
        M[a][a] -= Fr(int(rng.integers(1, 30)), 7)
        u = psd_cut(M)
        lam = np.linalg.eigvalsh(np.array([[float(x) for x in row] for row in M])).min()
        assert (u is None) == (lam > -1e-12) or abs(lam) < 1e-9, (M, lam)
        assert u is None or quad(u, M) < 0
    print('selftest psd_cut: 200 Zufallsmatrizen bestanden')


# ---------------------------------------------------------------- Modell
def build(n, q, k):
    d = n - k + 1
    A = mds_weights(n, q, k)
    scale = Fr(q) ** (2 * (n - k))
    xpair = [Fr(A[w], comb(n, w) * (q - 1) ** w) for w in range(n + 1)]
    fixed, free = {}, {}
    for c in configs(n):
        i, j, l = dists(c)
        if 0 in (i, j, l):
            fixed[c] = xpair[max(i, j, l)]
        elif min(A[i], A[j], A[l]) == 0:     # Abstand in 1..d-1 oder Gewicht ohne Codewort
            fixed[c] = Fr(0)
        else:
            free.setdefault(canon(c), []).append(c)
    orbs = sorted(free)
    idx = {o: t for t, o in enumerate(orbs)}
    byi = {}
    for c in configs(n):
        byi.setdefault(dists(c)[0], []).append(c)
    rows, rhs = [], []
    for i in [0] + list(range(d, n + 1)):
        for s in configs(k):
            sb = s[1] + s[3] + s[4]
            R = (Fr(multinom(n, s + (n - k,)) * comb(n - k, i - sb) * A[i], comb(n, i))
                 * (q - 1) ** s[2] * (q - 2) ** s[4]) if 0 <= i - sb <= n - k else Fr(0)
            row, const = {}, Fr(0)
            for c in byi[i]:
                h = 1
                for r in range(5):
                    h *= comb(c[r], s[r])
                    if h == 0:
                        break
                if h == 0:
                    continue
                coef = h * gamma(n, q, c)
                if c in fixed:
                    const += coef * fixed[c]
                else:
                    t = idx[canon(c)]
                    row[t] = row.get(t, 0) + coef
            if not row:
                assert const == R, ('feste Konfigurationen verletzen (M)', i, s)
                continue
            g = max(row.values())
            rows.append({t: Fr(cf, g) for t, cf in row.items()})
            rhs.append((R - const) * scale / g)
    ub = [min(xpair[t] for t in dists(o)) * scale for o in orbs]
    return dict(n=n, q=q, k=k, d=d, A=A, xpair=xpair, fixed=fixed, orbs=orbs, idx=idx, free=free,
                rows=rows, rhs=rhs, scale=scale, ub=ub)


def eliminate(mod):
    """Loest (M) exakt: v = v0 + N w. Rueckgabe (konsistent, Rang, v0, N); N als Liste von Spalten."""
    from flint import fmpq, fmpq_mat
    nv = len(mod['orbs'])
    M = fmpq_mat(len(mod['rows']), nv + 1)
    for r, (row, b) in enumerate(zip(mod['rows'], mod['rhs'])):
        for t, cf in row.items():
            M[r, t] = fmpq(cf.numerator, cf.denominator)
        M[r, nv] = fmpq(b.numerator, b.denominator)
    R, rk = M.rref()
    piv = []
    for r in range(rk):
        lead = next(j for j in range(nv + 1) if R[r, j] != 0)
        if lead == nv:
            return False, rk - 1, None, None
        piv.append(lead)
    fr = lambda z: Fr(int(z.p), int(z.q))
    ps = set(piv)
    v0 = [Fr(0)] * nv
    for r, p in enumerate(piv):
        v0[p] = fr(R[r, nv])
    N = []
    for f in (j for j in range(nv) if j not in ps):
        col = [Fr(0)] * nv
        col[f] = Fr(1)
        for r, p in enumerate(piv):
            col[p] = -fr(R[r, f])
        N.append(col)
    # Umparametrisierung auf gut konditionierte Koordinaten (rational, also weiter exakt)
    if N:
        Nf = np.array([[float(x) for x in col] for col in N]).T
        Q, Rm = np.linalg.qr(Nf)
        T = np.linalg.inv(Rm)
        Tq = [[Fr(float(T[a, b])).limit_denominator(10 ** 9) for b in range(len(N))] for a in range(len(N))]
        N = [[sum(N[a][t] * Tq[a][b] for a in range(len(N))) for t in range(nv)] for b in range(len(N))]
        w0 = np.linalg.lstsq(np.array([[float(x) for x in col] for col in N]).T, -np.array([float(x) for x in v0]), rcond=None)[0]
        w0 = [Fr(float(z)).limit_denominator(10 ** 9) for z in w0]
        v0 = [v0[t] + sum(N[b][t] * w0[b] for b in range(len(N))) for t in range(nv)]
    return True, rk, v0, N


def blocks_exact(mod, v0, N):
    """Liste von Bloecken: dict(key, E, B0, Bw). Mit v0 = None: Bv je Bahn (zum Einsetzen eines v).
    R: Zeilen der Gewichte w mit A_w = 0 entfallen (dort ist R exakt 0); R': Zeile des Gewichts 0 entfaellt."""
    n, q = mod['n'], mod['q']
    sc = mod['scale']
    xp = [x * sc for x in mod['xpair']]
    out = []
    for (a, kk), dct in block_coeffs(n, q).items():
        size = n - a - 2 * kk + 1
        D = dscale(n, q, a, kk)
        for prime in (False, True):
            wt = lambda t: t + kk + a
            keep = [t for t in range(size) if (wt(t) > 0 if prime else xp[wt(t)] > 0)]
            if not keep:
                continue
            pos = {t: u for u, t in enumerate(keep)}
            E = [D[t] / sqrt(float((sc - xp[wt(t)]) if prime else xp[wt(t)])) for t in keep]
            sz = len(keep)
            B0 = [[Fr(0)] * sz for _ in range(sz)]
            Bv = {}
            for c, (ip, jp, val) in dct.items():
                if c in mod['fixed']:
                    xc, xv = mod['fixed'][c] * sc, None
                else:
                    xc, xv = Fr(0), mod['idx'][canon(c)]
                contrib = val * ((xp[dists(c)[2]] - xc) if prime else xc)
                if ip not in pos or jp not in pos:
                    assert contrib == 0 and (xv is None or True)
                    if xv is not None:
                        raise AssertionError('freie Variable in gestrichener Zeile')
                    continue
                u, w = pos[ip], pos[jp]
                B0[u][w] += contrib
                if xv is not None:
                    Bv.setdefault(xv, {})
                    Bv[xv][(u, w)] = Bv[xv].get((u, w), Fr(0)) + (-val if prime else val)
            blk = dict(key=(a, kk, int(prime)), E=E, size=sz, B0=B0, Bv=Bv)
            if v0 is not None:
                C0 = [row[:] for row in B0]
                for t, ent in Bv.items():
                    for (u, w), cf in ent.items():
                        C0[u][w] += cf * v0[t]
                Bw = []
                for col in N:
                    Mx = [[Fr(0)] * sz for _ in range(sz)]
                    for t, ent in Bv.items():
                        if col[t]:
                            for (u, w), cf in ent.items():
                                Mx[u][w] += cf * col[t]
                    Bw.append(Mx)
                blk.update(C0=C0, Bw=Bw)
            out.append(blk)
    return out


# ---------------------------------------------------------------- exakter Simplex
def exact_max_slack(rows, rhs):
    """max t mit  a_i . w + t <= b_i  (w frei), t <= 1. Exakt ueber Q (Bland). Rueckgabe (t*, w*, y) mit
    y >= 0 Multiplikatoren der Zeilen: sum y_i a_i = 0, sum y_i <= 1, t* = sum y_i b_i + (1 - sum y_i)."""
    m = len(rows[0])
    R = len(rows) + 1
    # Spalten: w+ (m), w- (m), t+ , t-, Schlupf (R), rechte Seite
    ncol = 2 * m + 2 + R
    T = []
    for i, (a, b) in enumerate(zip(rows + [[Fr(0)] * m], rhs + [Fr(1)])):
        T.append(list(a) + [-x for x in a] + [Fr(1), Fr(-1)] + [Fr(int(i == j)) for j in range(R)] + [b])
    basis = [2 * m + 2 + i for i in range(R)]
    cost = [Fr(0)] * (2 * m) + [Fr(1), Fr(-1)] + [Fr(0)] * R   # maximiere t+ - t-

    def pivot(r, c):
        pv = T[r][c]
        T[r] = [x / pv for x in T[r]]
        for i in range(R):
            if i != r and T[i][c]:
                f = T[i][c]
                T[i] = [x - f * y for x, y in zip(T[i], T[r])]
        basis[r] = c

    rmin = min(range(R), key=lambda i: T[i][-1])
    if T[rmin][-1] < 0:
        pivot(rmin, 2 * m + 1)
    while True:
        # reduzierte Kosten
        z = [cost[j] - sum(cost[basis[i]] * T[i][j] for i in range(R)) for j in range(ncol)]
        enter = next((j for j in range(ncol) if z[j] > 0), None)
        if enter is None:
            break
        cand = [(T[i][-1] / T[i][enter], basis[i], i) for i in range(R) if T[i][enter] > 0]
        assert cand, 'unbeschraenkt'
        pivot(min(cand)[2], enter)
    val = sum(cost[basis[i]] * T[i][-1] for i in range(R))
    x = [Fr(0)] * ncol
    for i in range(R):
        x[basis[i]] = T[i][-1]
    w = [x[j] - x[m + j] for j in range(m)]
    z = [cost[j] - sum(cost[basis[i]] * T[i][j] for i in range(R)) for j in range(ncol)]
    y = [-z[2 * m + 2 + i] for i in range(R)]
    assert all(v >= 0 for v in y)
    assert all(sum(y[i] * rows[i][j] for i in range(R - 1)) == 0 for j in range(m))
    assert sum(y) == 1 and val == sum(y[i] * rhs[i] for i in range(R - 1)) + y[-1]
    return val, w, y[:-1]


# ---------------------------------------------------------------- exakter PSD-Test
def exact_block(blk, w):
    """Blockmatrix B~(w) exakt ueber Q (unskaliert)."""
    sz = blk['size']
    M = [row[:] for row in blk['C0']]
    for r, Mx in enumerate(blk['Bw']):
        if w[r]:
            for u in range(sz):
                for x in range(sz):
                    if Mx[u][x]:
                        M[u][x] += Mx[u][x] * w[r]
    return M


def psd_cut(M):
    """None, falls M positiv semidefinit ist (exakte Kongruenz-Elimination); sonst ein rationaler Vektor u
    mit u^T M u < 0."""
    n = len(M)
    S = [row[:] for row in M]
    P = [[Fr(int(a == b)) for a in range(n)] for b in range(n)]   # P[j] = Bild des j-ten Basisvektors
    for i in range(n):
        if S[i][i] < 0:
            return P[i]
        if S[i][i] == 0:
            for j in range(i + 1, n):
                if S[i][j] != 0:
                    t = -(S[j][j] + 1) / (2 * S[i][j])
                    return [t * a + b for a, b in zip(P[i], P[j])]
            continue
        for j in range(i + 1, n):
            if S[i][j] != 0:
                f = S[i][j] / S[i][i]
                P[j] = [b - f * a for a, b in zip(P[i], P[j])]
                for l in range(i + 1, n):
                    S[j][l] -= f * S[i][l]
        for j in range(i + 1, n):
            S[j][i] = Fr(0)
            for l in range(j):
                S[j][l] = S[l][j] if l > i else S[j][l]
    return None


def quad(u, M):
    return sum(u[a] * M[a][b] * u[b] for a in range(len(u)) for b in range(len(u)) if u[a] and u[b])


def check_point(mod, v0, N, blocks, w):
    """Exakte Pruefung eines rationalen Punkts: 0 <= v <= ub und alle Bloecke PSD."""
    v = [v0[t] + sum(N[r][t] * w[r] for r in range(len(N))) for t in range(len(v0))]
    if not all(0 <= v[t] <= mod['ub'][t] for t in range(len(v))):
        return False
    return all(psd_cut(exact_block(B, w)) is None for B in blocks)


# ---------------------------------------------------------------- Schnittebenen
def cutting(mod, v0, N, use_psd=True, maxit=300, log=None):
    """Exaktes Urteil: rationaler Punkt, der alle Bedingungen exakt erfuellt, oder exakter Farkas-Beleg."""
    from scipy.optimize import linprog
    m = len(N)
    nv = len(mod['orbs'])
    blocks = mod.get('blocks_fn', blocks_exact)(mod, v0, N) if use_psd else []
    if m == 0:
        ok_lin = all(0 <= v0[t] <= mod['ub'][t] for t in range(nv))
        bad = [B['key'] for B in blocks if psd_cut(exact_block(B, [])) is not None]
        return dict(urteil='zulaessig (exakt, einziger Punkt)' if ok_lin and not bad else
                    'unzulaessig (exakt, einziger Punkt)', w=[], verletzt=([] if ok_lin else ['linear']) + bad)
    ineq, tag = [], []
    for t in range(nv):
        a = [-N[r][t] for r in range(m)]
        if any(a):
            ineq.append((a, v0[t]))
            tag.append(('v>=0', mod['orbs'][t]))
            ineq.append(([-x for x in a], mod['ub'][t] - v0[t]))
            tag.append(('v<=ub', mod['orbs'][t]))
        elif not (0 <= v0[t] <= mod['ub'][t]):
            return dict(urteil='unzulaessig (exakt, feste Variable)', beleg=[(('fest', mod['orbs'][t]), str(v0[t]))])
    nlin = len(ineq)

    def norm(a):
        return sqrt(sum(float(x) ** 2 for x in a)) or 1.0

    nrm = [norm(a) for a, _ in ineq]

    def add_cuts(w):
        new = 0
        for B in blocks:
            M = exact_block(B, w)
            u = psd_cut(M)
            if u is None:
                continue
            # Vektor kuerzen (Schnitt bleibt gueltig, solange er w abschneidet)
            sc = max(abs(float(x)) for x in u) or 1.0
            ur = [Fr(float(x) / sc).limit_denominator(10 ** 12) for x in u]
            if quad(ur, M) >= 0:
                ur = u
            g0 = quad(ur, B['C0'])
            g = [quad(ur, Mx) for Mx in B['Bw']]
            a = [-x for x in g]
            ineq.append((a, g0))
            nrm.append(norm(a) if any(a) else max(abs(float(g0)), 1e-300))
            tag.append(('psd', B['key'], [str(x) for x in ur]))
            new += 1
        return new

    for it in range(1, maxit + 1):
        Af = np.array([[float(x) / nr for x in a] + [1.0] for (a, _), nr in zip(ineq, nrm)])
        bf = np.array([float(b) / nr for (_, b), nr in zip(ineq, nrm)])
        res = linprog(c=[0.0] * m + [-1.0], A_ub=Af, b_ub=bf, bounds=[(None, None)] * m + [(None, 1e3)], method='highs')
        if res.status != 0:
            return dict(urteil='unklar (LP-Loeser: ' + res.message[:40] + ')', it=it)
        rad = float(res.x[-1])
        if rad < 1e-7:
            # exakter Simplex auf den Zeilen mit dualem Gewicht und den engsten Zeilen
            dual = -res.ineqlin.marginals
            slack = bf - Af @ res.x
            sel = sorted(range(len(ineq)), key=lambda i: (0 if dual[i] > 1e-12 else 1, slack[i]))[:max(4 * m + 8, 40)]
            while True:
                rows = [[x / Fr(nrm[i]) for x in ineq[i][0]] for i in sel]
                rhs = [ineq[i][1] / Fr(nrm[i]) for i in sel]
                tstar, w, y = exact_max_slack(rows, rhs)
                if tstar < 0:
                    beleg = [(tag[sel[i]], str(y[i])) for i in range(len(sel)) if y[i]]
                    return dict(urteil='unzulaessig (exakter Farkas-Beleg)', tstar=float(tstar), beleg=beleg, it=it,
                                schnitte=len(ineq) - nlin)
                viol = [i for i in range(len(ineq)) if i not in set(sel)
                        and sum(ineq[i][0][r] * w[r] for r in range(m)) > ineq[i][1]]
                if not viol:
                    break
                sel += viol[:20]
        else:
            w = [Fr(float(z)) for z in res.x[:m]]
        new = add_cuts(w)
        if log:
            print(f"   it {it}: Radius {rad:.3e}, neue Schnitte {new}, Schnitte gesamt {len(ineq) - nlin}", file=log, flush=True)
        if new == 0:
            if not check_point(mod, v0, N, blocks, w):
                return dict(urteil='unklar (Punkt besteht die exakte Schlusspruefung nicht)', rad=rad, it=it)
            return dict(urteil='zulaessig (exakter Punkt)' + (' am Rand' if rad < 1e-7 else ''), rad=rad, it=it,
                        schnitte=len(ineq) - nlin, w=[str(z) for z in w])
    return dict(urteil='unklar (Iterationsgrenze)', rad=rad, it=maxit, schnitte=len(ineq) - nlin)


def cell(q, n, k, log=None):
    t0 = time.time()
    mod = build(n, q, k)
    cons, rk, v0, N = eliminate(mod)
    res = dict(q=q, n=n, k=k, d=mod['d'], bahnen=len(mod['orbs']), rang=rk, frei=len(mod['orbs']) - rk if cons else None)
    if not cons:
        res['lp'] = res['sdp'] = dict(urteil='unzulaessig (Gleichungen)')
    else:
        res['lp'] = cutting(mod, v0, N, use_psd=False, log=log)
        res['sdp'] = cutting(mod, v0, N, use_psd=True, log=log) if res['lp']['urteil'].startswith('zul') else dict(urteil='-')
    print(f"   Zeit {time.time() - t0:.1f} s", file=sys.stderr)
    return res


def fmt(r):
    f = lambda z: '' if z is None else format(z, '.1e')
    s = r['sdp']
    extra = (f", Radius {f(s.get('rad'))}, {s.get('schnitte')} Schnitte" if 'rad' in s else
             f", t* = {f(s.get('tstar'))}, {len(s.get('beleg', []))} Zeilen" if 'tstar' in s else '')
    return (f"q={r['q']:2d} n={r['n']:2d} k={r['k']:2d} d={r['d']:2d} | Bahnen {r['bahnen']:3d} Rang {r['rang']:3d} frei {r['frei']} | "
            f"LP: {r['lp']['urteil']} | SDP: {s['urteil']}{extra}")


CONTROLS = [(4, 5, 3), (4, 6, 3), (5, 6, 3), (5, 6, 4), (7, 8, 3), (7, 8, 4), (7, 8, 5), (7, 8, 6), (8, 9, 5),
            (8, 10, 3), (8, 10, 7), (9, 10, 3), (9, 10, 4), (9, 10, 5), (9, 10, 6), (9, 10, 7), (9, 10, 8)]
TARGETS = ([(5, 7, k) for k in (3, 4)] + [(7, 9, k) for k in (3, 4, 5, 6)] + [(8, 10, k) for k in (4, 5, 6)]
           + [(9, 11, k) for k in (3, 4, 5, 6, 7, 8)])

if __name__ == '__main__':
    if sys.argv[1] == 'selftest':
        selftest()
    elif sys.argv[1] == 'cell':
        q, n, k = map(int, sys.argv[2:5])
        r = cell(q, n, k, log=sys.stdout if '-v' in sys.argv else None)
        print(fmt(r), flush=True)
        if '--punkt' in sys.argv and 'w' in r['sdp']:
            print('  exakter Punkt w =', ', '.join(r['sdp']['w']))
    elif sys.argv[1] == 'table':
        print('Positivkontrollen (Code existiert):')
        for q, n, k in CONTROLS:
            print(fmt(cell(q, n, k)), flush=True)
        print('Zellen der Laenge q + 2 (kein Code):')
        for q, n, k in TARGETS:
            print(fmt(cell(q, n, k)), flush=True)
