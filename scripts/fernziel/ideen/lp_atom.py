#!/usr/bin/env python3
"""LP-Schranke (Delsarte + Projektionen + gemittelte Paritaet) fuer Zelle R1.

Zelle R1: q ungerade, k = q+2 Spalten, Alphabet q, Staerke 3, N = q^3 + d.
Variablen a_0..a_k (Distanzverteilung, normiert mit 1/N, a_0 >= 1 = "Atom").
Nebenbedingungen C1 (Summe), C2 (Delsarte/Krawtchouk), C3 (Projektionen j=1,2,3),
C4 (gemittelte Paritaetsungleichung (4.1) aus docs/fernziel/R1_KOPPLUNG_SUPERLINEAR.md).

Methode: Float-Simplex (reines Python) nur als Wegweiser; JEDE gemeldete
Entscheidung ist exakt belegt:
  * "zulaessig": exakter rationaler Punkt, im Skript exakt gegen alle
    Nebenbedingungen geprueft;
  * "unzulaessig": exaktes Farkas-Zertifikat (y >= 0, z frei) mit
    y^T G + z^T E <= 0 komponentenweise und y^T h + z^T e > 0, exakt geprueft.
Falls die Rundung des Float-Wegweisers kein Zertifikat liefert, laeuft ein
exakter Phase-1-Simplex (Fraction, Bland-Regel); auch dessen Ergebnis wird
als Punkt bzw. Farkas-Zertifikat (aus den Simplexmultiplikatoren) exakt geprueft.

Nur Python-Standardbibliothek, deterministisch, einfaedig.
Aufruf: python3 scripts/fernziel/ideen/lp_atom.py [--out PFAD] [--qmax Q]
"""

import argparse
import math
import sys
from fractions import Fraction
from math import comb

# --------------------------------------------------------------------------
# Daten des LP
# --------------------------------------------------------------------------


def kraw(k, q, j, i):
    return sum((-1) ** l * (q - 1) ** (j - l) * comb(i, l) * comb(k - i, j - l)
               for l in range(0, j + 1))


def lo_j(q, j, d):
    m = q ** j
    a, b = divmod(d, m)
    return (m - b) * a * a + b * (a + 1) * (a + 1)


def build_lp(q, d, atom, parity):
    """Liefert (G, h, E, e, names): G a >= h, E a = e, a >= 0, ganzzahlig."""
    k = q + 2
    n = k + 1
    N = q ** 3 + d
    G, h, gn = [], [], []
    E, e, en = [], [], []
    # C1
    E.append([1] * n); e.append(N); en.append("C1")
    if atom:
        row = [0] * n; row[0] = 1
        G.append(row); h.append(1); gn.append("atom")
    for j in range(1, k + 1):
        G.append([kraw(k, q, j, i) for i in range(n)]); h.append(0)
        gn.append("C2 j=%d" % j)
    for j in (1, 2, 3):
        coef = [N * comb(k - i, j) for i in range(n)]
        base = q ** (6 - j) + 2 * q ** (3 - j) * d
        L = comb(k, j) * (base + lo_j(q, j, d))
        U = comb(k, j) * (base + d * d)
        if L == U:
            E.append(coef); e.append(L); en.append("C3 j=%d (=)" % j)
        else:
            G.append(coef); h.append(L); gn.append("C3 j=%d lo" % j)
            G.append([-c for c in coef]); h.append(-U); gn.append("C3 j=%d hi" % j)
    if parity:
        # 4q(P3 - C(k,3)) + 2q(P1 - k q^2) >= (q-1)(q^2-1)
        G.append([4 * q * comb(k - i, 3) + 2 * q * (k - i) for i in range(n)])
        h.append(4 * q * comb(k, 3) + (q - 1) * (q * q - 1) + 2 * q * k * q * q)
        gn.append("C4")
    return G, h, E, e


# --------------------------------------------------------------------------
# Exakte Pruefungen
# --------------------------------------------------------------------------


def check_point(G, h, E, e, a):
    if any(x < 0 for x in a):
        return False
    for row, rhs in zip(E, e):
        if sum(c * x for c, x in zip(row, a) if c) != rhs:
            return False
    for row, rhs in zip(G, h):
        if sum(c * x for c, x in zip(row, a) if c) < rhs:
            return False
    return True


def check_farkas(G, h, E, e, y, z):
    if any(v < 0 for v in y):
        return False
    n = len(E[0])
    for i in range(n):
        g = sum(y[r] * G[r][i] for r in range(len(G)) if y[r]) + \
            sum(z[s] * E[s][i] for s in range(len(E)) if z[s])
        if g > 0:
            return False
    val = sum(y[r] * h[r] for r in range(len(G)) if y[r]) + \
        sum(z[s] * e[s] for s in range(len(E)) if z[s])
    return val > 0


def repair_farkas(G, h, E, e, y, z):
    """Verschiebe den Multiplikator der C1-Zeile (Zeile E[0] = alles Einsen)
    so, dass max_i (y^T G + z^T E)_i = 0 exakt gilt."""
    n = len(E[0])
    gs = []
    for i in range(n):
        gs.append(sum(y[r] * G[r][i] for r in range(len(G)) if y[r]) +
                  sum(z[s] * E[s][i] for s in range(len(E)) if z[s]))
    delta = max(gs)
    z = list(z)
    z[0] -= delta
    return y, z


def solve_exact(M, rhs):
    """Gauss ueber Fraction fuer quadratisches regulaeres M."""
    m = len(M)
    A = [[Fraction(x) for x in row] + [Fraction(r)] for row, r in zip(M, rhs)]
    for c in range(m):
        p = next(i for i in range(c, m) if A[i][c] != 0)
        A[c], A[p] = A[p], A[c]
        pv = A[c][c]
        A[c] = [x / pv for x in A[c]]
        for i in range(m):
            if i != c and A[i][c] != 0:
                f = A[i][c]
                A[i] = [x - f * y for x, y in zip(A[i], A[c])]
    return [A[i][m] for i in range(m)]


def fix_equalities(E, e, a):
    """Waehle Basisspalten (groesste Werte zuerst), loese E a = e exakt nach ihnen."""
    order = sorted(range(len(a)), key=lambda i: (-a[i], i))
    chosen = []
    ech = []  # Zeilenstufenform der gewaehlten Spalten (als Vektoren in R^{|E|})
    for i in order:
        v = [Fraction(row[i]) for row in E]
        for (piv, w) in ech:
            if v[piv] != 0:
                f = v[piv] / w[piv]
                v = [x - f * y for x, y in zip(v, w)]
        nz = next((t for t in range(len(v)) if v[t] != 0), None)
        if nz is not None:
            ech.append((nz, v))
            chosen.append(i)
            if len(chosen) == len(E):
                break
    if len(chosen) < len(E):
        return None
    rest = [i for i in range(len(a)) if i not in chosen]
    rhs = [e[s] - sum(E[s][i] * a[i] for i in rest) for s in range(len(E))]
    M = [[E[s][i] for i in chosen] for s in range(len(E))]
    sol = solve_exact(M, rhs)
    b = list(a)
    for i, v in zip(chosen, sol):
        b[i] = v
    return b


# --------------------------------------------------------------------------
# Float-Simplex (nur Wegweiser)
# --------------------------------------------------------------------------


def lp_max_float(c, Aub, bub, Aeq, beq, tol=1e-9, maxit=20000):
    """max c^T x, Aub x <= bub, Aeq x = beq, x >= 0. Rueckgabe (status, x)."""
    n = len(c)
    mub, meq = len(Aub), len(Aeq)
    m = mub + meq
    art_rows = []
    for r in range(mub):
        if bub[r] < 0:
            art_rows.append(r)
    for r in range(meq):
        art_rows.append(mub + r)
    nart = len(art_rows)
    ncol = n + mub + nart
    T = []
    basis = []
    ai = 0
    art_of_row = {}
    for r in range(m):
        row = [0.0] * (ncol + 1)
        if r < mub:
            sgn = -1.0 if bub[r] < 0 else 1.0
            for j in range(n):
                row[j] = sgn * Aub[r][j]
            row[n + r] = sgn
            row[ncol] = sgn * bub[r]
        else:
            s = r - mub
            sgn = -1.0 if beq[s] < 0 else 1.0
            for j in range(n):
                row[j] = sgn * Aeq[s][j]
            row[ncol] = sgn * beq[s]
        if r in art_rows or r >= mub:
            col = n + mub + ai
            art_of_row[r] = col
            ai += 1
            row[col] = 1.0
            basis.append(col)
        else:
            basis.append(n + r)
        T.append(row)
    art_start = n + mub

    def run(cost, banned):
        it = 0
        while it < maxit:
            it += 1
            # reduzierte Kosten
            cb = [cost[b] for b in basis]
            best, s = tol, -1
            bland = it > 3000
            for j in range(ncol):
                if j in banned:
                    continue
                dj = cost[j] - sum(cb[i] * T[i][j] for i in range(m) if cb[i])
                if dj > tol:
                    if bland:
                        s = j
                        break
                    if dj > best:
                        best, s = dj, j
            if s < 0:
                return "opt"
            r, rbest = -1, None
            for i in range(m):
                a = T[i][s]
                if a > tol:
                    ratio = T[i][ncol] / a
                    if rbest is None or ratio < rbest - 1e-12 or \
                            (abs(ratio - rbest) <= 1e-12 and basis[i] < basis[r]):
                        r, rbest = i, ratio
            if r < 0:
                return "unbounded"
            pivot(r, s)
        return "maxit"

    def pivot(r, s):
        Tr = T[r]
        pv = Tr[s]
        Tr = [x / pv for x in Tr]
        T[r] = Tr
        for i in range(m):
            if i != r:
                f = T[i][s]
                if f != 0.0:
                    Ti = T[i]
                    T[i] = [x - f * y for x, y in zip(Ti, Tr)]
        basis[r] = s

    cost1 = [0.0] * ncol
    for j in range(art_start, ncol):
        cost1[j] = -1.0
    st = run(cost1, set())
    if st != "opt":
        return st, None
    infeas = sum(T[i][ncol] for i in range(m) if basis[i] >= art_start)
    if infeas > 1e-7:
        return "infeasible", None
    # Artifizielle aus der Basis treiben
    for i in range(m):
        if basis[i] >= art_start:
            for j in range(art_start):
                if abs(T[i][j]) > 1e-9:
                    pivot(i, j)
                    break
    banned = set(range(art_start, ncol))
    cost2 = [0.0] * ncol
    for j in range(n):
        cost2[j] = float(c[j])
    st = run(cost2, banned)
    if st != "opt":
        return st, None
    x = [0.0] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = T[i][ncol]
    return "opt", x


# --------------------------------------------------------------------------
# Exakter Phase-1-Simplex (Fallback), Bland-Regel
# --------------------------------------------------------------------------


def exact_phase1(G, h, E, e):
    """Liefert ('feas', a) oder ('infeas', (y, z)), beides exakt."""
    n = len(E[0])
    mg, me = len(G), len(E)
    m = mg + me
    # Variablen: a (n), Ueberschuss s_r (mg), Artifizielle (m)
    ncol = n + mg + m
    T = []
    sig = []
    for r in range(m):
        row = [Fraction(0)] * (ncol + 1)
        if r < mg:
            coef, rhs = G[r], h[r]
            row[n + r] = Fraction(-1)
        else:
            coef, rhs = E[r - mg], e[r - mg]
        for j in range(n):
            row[j] = Fraction(coef[j])
        row[ncol] = Fraction(rhs)
        sg = 1
        if rhs < 0:
            sg = -1
            row = [-x for x in row]
        sig.append(sg)
        row[n + mg + r] = Fraction(1)
        T.append(row)
    basis = [n + mg + r for r in range(m)]
    cost = [0] * (n + mg) + [1] * m  # minimiere Summe der Artifiziellen
    while True:
        cb = [cost[b] for b in basis]
        s = -1
        for j in range(ncol):
            rc = cost[j] - sum(T[i][j] for i in range(m) if cb[i])
            if rc < 0:
                s = j
                break
        if s < 0:
            break
        r = -1
        best = None
        for i in range(m):
            if T[i][s] > 0:
                ratio = T[i][ncol] / T[i][s]
                if best is None or ratio < best or (ratio == best and basis[i] < basis[r]):
                    best, r = ratio, i
        pv = T[r][s]
        T[r] = [x / pv for x in T[r]]
        for i in range(m):
            if i != r and T[i][s] != 0:
                f = T[i][s]
                T[i] = [x - f * y for x, y in zip(T[i], T[r])]
        basis[r] = s
    val = sum(T[i][ncol] for i in range(m) if basis[i] >= n + mg)
    if val == 0:
        a = [Fraction(0)] * n
        for i in range(m):
            if basis[i] < n:
                a[basis[i]] = T[i][ncol]
        return "feas", a
    cb = [cost[b] for b in basis]
    pi = [sum(T[i][n + mg + r] for i in range(m) if cb[i]) for r in range(m)]
    y = [pi[r] * sig[r] for r in range(mg)]
    z = [pi[mg + s] * sig[mg + s] for s in range(me)]
    return "infeas", (y, z)


# --------------------------------------------------------------------------
# Entscheidung einer LP-Instanz
# --------------------------------------------------------------------------

STATS = {"float_feas": 0, "float_farkas": 0, "exact_feas": 0, "exact_infeas": 0}


def pow2_scale(x):
    """Groesster Exponent f mit 2^f <= |x| (x != 0 ganzzahlig)."""
    return abs(x).bit_length() - 1


def decide(q, d, atom, parity):
    G, h, E, e = build_lp(q, d, atom, parity)
    k = q + 2
    n = k + 1
    N = q ** 3 + d
    # Spaltenskalierung c_i = 2^ce_i ~ N*C(k,i)(q-1)^i/q^k, mindestens 1
    qk = q ** k
    ce = []
    for i in range(n):
        w = N * comb(k, i) * (q - 1) ** i
        ce.append(max(0, w.bit_length() - qk.bit_length()))

    def scaled_rows(rows, rhs):
        out, ob, fs = [], [], []
        for row, b in zip(rows, rhs):
            vals = [row[i] << ce[i] for i in range(n)]
            mx = max(abs(v) for v in vals)
            f = pow2_scale(mx)
            out.append([math.ldexp(float(v >> 0), -f) if abs(v) < (1 << 1000)
                        else float(Fraction(v, 1 << f)) for v in vals])
            ob.append(float(Fraction(b, 1 << f)))
            fs.append(f)
        return out, ob, fs

    Gs, hs, gf = scaled_rows(G, h)
    Es, es, ef = scaled_rows(E, e)

    # (1) max t: G' x - t >= h'
    Aub = [[-v for v in row] + [1.0, -1.0] for row in Gs]
    bub = [-b for b in hs]
    Aub.append([0.0] * n + [1.0, 0.0]); bub.append(1.0)
    Aeq = [row + [0.0, 0.0] for row in Es]
    st, x = lp_max_float([0.0] * n + [1.0, -1.0], Aub, bub, Aeq, es)
    if st == "opt" and x[n] - x[n + 1] > 1e-9:
        a = [Fraction(max(0.0, x[i])) * (1 << ce[i]) for i in range(n)]
        a2 = fix_equalities(E, e, a)
        if a2 is not None and check_point(G, h, E, e, a2):
            STATS["float_feas"] += 1
            return True, ("point", a2)
    # (2) Farkas-LP
    mg, me = len(G), len(E)
    nv = mg + 2 * me
    Aub2 = []
    for i in range(n):
        Aub2.append([Gs[r][i] for r in range(mg)] + [Es[s][i] for s in range(me)] +
                    [-Es[s][i] for s in range(me)])
    bub2 = [0.0] * n
    Aub2.append([1.0] * nv); bub2.append(1.0)
    cobj = hs + es + [-v for v in es]
    st2, yv = lp_max_float(cobj, Aub2, bub2, [], [])
    if st2 == "opt":
        val = sum(cv * v for cv, v in zip(cobj, yv))
        if val > 1e-9:
            y = [Fraction(max(0.0, yv[r])) / (1 << gf[r]) for r in range(mg)]
            z = [(Fraction(yv[mg + s]) - Fraction(yv[mg + me + s])) / (1 << ef[s])
                 for s in range(me)]
            y, z = repair_farkas(G, h, E, e, y, z)
            if check_farkas(G, h, E, e, y, z):
                STATS["float_farkas"] += 1
                return False, ("farkas", y, z)
    # (3) exakter Fallback
    res, data = exact_phase1(G, h, E, e)
    if res == "feas":
        assert check_point(G, h, E, e, data), "exakter Punkt verletzt LP"
        STATS["exact_feas"] += 1
        return True, ("point", data)
    y, z = data
    assert check_farkas(G, h, E, e, y, z), "Farkas-Zertifikat ungueltig"
    STATS["exact_infeas"] += 1
    return False, ("farkas", y, z)


# --------------------------------------------------------------------------
# Suche
# --------------------------------------------------------------------------

VARIANTS = [(False, False), (True, False), (False, True), (True, True)]
VNAME = {(False, False): "-atom,-par", (True, False): "+atom,-par",
         (False, True): "-atom,+par", (True, True): "+atom,+par"}


def scan_small(q, atom, parity, cap):
    res = {}
    d = 0
    dmin = None
    while d <= cap:
        f, _ = decide(q, d, atom, parity)
        res[d] = f
        if f and dmin is None:
            dmin = d
        if dmin is not None and d >= min(cap, 2 * dmin + 10):
            break
        d += 1
    return dmin, res


def search_large(q, atom, parity, cap, lb):
    """Kleinstes zulaessiges d >= lb (lb-1 als unzulaessig bekannt oder lb=0).
    Monotonie zwischen den Proben angenommen; d_min und d_min-1 exakt belegt."""
    probes = {}

    def P(d):
        if d not in probes:
            probes[d] = decide(q, d, atom, parity)[0]
        return probes[d]

    if P(lb):
        dmin = lb
    else:
        lo = lb  # unzulaessig
        step = 1
        hi = None
        while True:
            dd = lo + step
            if dd >= cap:
                dd = cap
            if P(dd):
                hi = dd
                break
            lo = dd
            if dd == cap:
                return None, probes
            step *= 2
        while hi - lo > 1:
            mid = (lo + hi) // 2
            if P(mid):
                hi = mid
            else:
                lo = mid
        dmin = hi
    if dmin > 0:
        P(dmin - 1)
        assert probes[dmin - 1] is False
    return dmin, probes


# --------------------------------------------------------------------------
# Vergleichswerte, Ausgabe
# --------------------------------------------------------------------------


def iroot5_floor_cmp(q):
    """floor(q^(7/5) (9/4)^(1/5)) = max m mit 4 m^5 <= 9 q^7."""
    t = 9 * q ** 7
    m = int(round((t / 4) ** 0.2)) + 2
    while 4 * m ** 5 > t:
        m -= 1
    while 4 * (m + 1) ** 5 <= t:
        m += 1
    return m


def dec6(fr):
    """Exakte Rundung (halb aufwaerts) eines nichtnegativen Bruchs auf 6 Stellen."""
    fr = Fraction(fr)
    v = (fr * 10 ** 6 * 2 + 1) // 2
    return "%d.%06d" % divmod(int(v), 10 ** 6)


def ranges(ds):
    ds = sorted(ds)
    out = []
    i = 0
    while i < len(ds):
        j = i
        while j + 1 < len(ds) and ds[j + 1] == ds[j] + 1:
            j += 1
        out.append(str(ds[i]) if i == j else "%d-%d" % (ds[i], ds[j]))
        i = j + 1
    return ",".join(out) if out else "-"


# --------------------------------------------------------------------------
# Echte Arrays (Plausibilitaetspruefung von C1-C4)
# --------------------------------------------------------------------------


def gf_mul(a, b, Q, poly):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
        if a & Q:
            a ^= poly
    return r


def fusion_array(q):
    Q = q + 1
    poly = {4: 0b111, 8: 0b1011}[Q]
    rows = set()
    for a in range(Q):
        for b in range(Q):
            for c in range(Q):
                row = []
                for x in range(Q):
                    v = c ^ gf_mul(b, x, Q, poly) ^ gf_mul(a, gf_mul(x, x, Q, poly), Q, poly)
                    row.append(v)
                row.append(a)
                pi = tuple(0 if v <= 1 else v - 1 for v in row)
                rows.add(pi)
    return sorted(rows)


class XorShift:
    def __init__(self, seed):
        self.s = seed & ((1 << 64) - 1) or 1

    def next(self):
        s = self.s
        s ^= (s << 13) & ((1 << 64) - 1)
        s ^= s >> 7
        s ^= (s << 17) & ((1 << 64) - 1)
        self.s = s
        return s

    def below(self, m):
        return self.next() % m


def triples_of(k):
    out = []
    for x in range(k):
        for y in range(x + 1, k):
            for z in range(y + 1, k):
                out.append((x, y, z))
    return out


def greedy_array(q, seed):
    k = q + 2
    rng = XorShift(seed)
    T = triples_of(k)
    cov = [bytearray(q ** 3) for _ in T]
    unc = len(T) * q ** 3
    rows = []

    def add(row):
        nonlocal unc
        for t, (x, y, z) in enumerate(T):
            c = (row[x] * q + row[y]) * q + row[z]
            if not cov[t][c]:
                cov[t][c] = 1
                unc -= 1
        rows.append(tuple(row))

    for _ in range(q ** 3 // 2):
        add([rng.below(q) for _ in range(k)])
    tix = {t: i for i, t in enumerate(T)}
    for t, (x, y, z) in enumerate(T):
        for c in range(q ** 3):
            if cov[t][c]:
                continue
            row = [None] * k
            row[x], row[y], row[z] = c // (q * q), (c // q) % q, c % q
            for col in range(k):
                if row[col] is not None:
                    continue
                fixed = [i for i in range(k) if row[i] is not None]
                best, bs = -1, 0
                for s in range(q):
                    cnt = 0
                    for ii in range(len(fixed)):
                        for jj in range(ii + 1, len(fixed)):
                            u, v = fixed[ii], fixed[jj]
                            tri = tuple(sorted((u, v, col)))
                            vals = {u: row[u], v: row[v], col: s}
                            cc = (vals[tri[0]] * q + vals[tri[1]]) * q + vals[tri[2]]
                            if not cov[tix[tri]][cc]:
                                cnt += 1
                    if cnt > best:
                        best, bs = cnt, s
                row[col] = bs
            add(row)
    assert unc == 0
    return rows


def check_real(q, rows):
    k = q + 2
    N = len(rows)
    d = N - q ** 3
    # direkte 3-Ueberdeckung
    for (x, y, z) in triples_of(k):
        seen = set((r[x], r[y], r[z]) for r in rows)
        if len(seen) != q ** 3:
            return None
    cnt = [0] * (k + 1)
    for r in rows:
        for s in rows:
            cnt[sum(1 for u, v in zip(r, s) if u != v)] += 1
    a = [Fraction(c, N) for c in cnt]
    res = {"N": N, "d": d}
    res["C1"] = sum(a) == N
    dels = [sum(a[i] * kraw(k, q, j, i) for i in range(k + 1)) for j in range(1, k + 1)]
    res["C2"] = min(dels) >= 0
    res["C2min"] = min(dels)
    ok3 = True
    ident = True
    from itertools import combinations
    for j in (1, 2, 3):
        Pj = sum(comb(k - i, j) * a[i] for i in range(k + 1))
        # direkte Projektionssumme sum_J sum_u m_J(u)^2
        direct = 0
        for J in combinations(range(k), j):
            mc = {}
            for r in rows:
                key = tuple(r[c] for c in J)
                mc[key] = mc.get(key, 0) + 1
            direct += sum(v * v for v in mc.values())
        if N * Pj != direct:
            ident = False
        base = q ** (6 - j) + 2 * q ** (3 - j) * d
        L = comb(k, j) * (base + lo_j(q, j, d))
        U = comb(k, j) * (base + d * d)
        if not (L <= N * Pj <= U):
            ok3 = False
    res["C3"] = ok3
    res["ident"] = ident
    P1 = sum(comb(k - i, 1) * a[i] for i in range(k + 1))
    P3 = sum(comb(k - i, 3) * a[i] for i in range(k + 1))
    Aq = Fraction((q - 1) * (q * q - 1), 4 * q)
    slack = P3 - comb(k, 3) - Aq + (P1 - k * q * q) / 2
    res["C4"] = slack >= 0
    res["C4slack"] = slack
    # Konsistenz mit dem LP-Modell (ganzzahlige Form)
    G, h, E, e = build_lp(q, d, True, True)
    res["lp"] = check_point(G, h, E, e, a)
    return res


# --------------------------------------------------------------------------


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default="docs/fernziel/ideen/lp_atom.txt")
    ap.add_argument("--qmax", type=int, default=41)
    args = ap.parse_args()
    L = []
    w = L.append
    w("# lp_atom: LP-Schranke fuer Zelle R1 (q ungerade, k=q+2, t=3, N=q^3+d)")
    w("# Erzeugt von scripts/fernziel/ideen/lp_atom.py (--qmax %d); deterministisch." % args.qmax)
    w("#")
    w("# Variablen a_0..a_k (Distanzverteilung/N). C1: sum a_i = N. C2: Delsarte j=1..k.")
    w("# C3: Projektionen j=1,2,3 mit Lo_j(d) <= sum z^2 <= d^2. C4: gemittelte Paritaet")
    w("#     P3 - C(k,3) >= A_q - (P1 - k q^2)/2, A_q=(q-1)(q^2-1)/(4q).")
    w("# Atom an: a_0 >= 1; aus: a_0 >= 0.")
    w("# Methode: Float-Simplex (reines Python) nur als Wegweiser. Jede Entscheidung exakt")
    w("#   belegt: zulaessig = exakter rationaler Punkt, exakt gegen C1-C4 geprueft;")
    w("#   unzulaessig = exaktes Farkas-Zertifikat (y>=0, z frei), exakt geprueft.")
    w("#   Fallback: exakter Phase-1-Simplex (Fraction, Bland), Ergebnis ebenso geprueft.")
    w("# Suche: q<=9 lueckenloser Scan d=0..max(erstes zulaessiges d,...)  bis 2*d_min+10;")
    w("#   q>=11 exponentielle Suche + Bisektion (Monotonie zwischen den Proben ANGENOMMEN),")
    w("#   d_min zulaessig und d_min-1 unzulaessig jeweils exakt belegt. Kappe d <= 6 q^2.")
    w("#   Fuer staerkere Varianten startet die Suche bei max(d_min der schwaecheren Varianten)")
    w("#   (Teilmengenbeziehung der Nebenbedingungen; Unzulaessigkeit darunter folgt).")
    w("")
    table = []
    w("## Scan q <= 9 (zulaessige / unzulaessige d im gescannten Bereich)")
    for q in range(3, args.qmax + 1, 2):
        cap = 6 * q * q
        dm = {}
        if q <= 9:
            for v in VARIANTS:
                dmin, res = scan_small(q, v[0], v[1], cap)
                dm[v] = dmin
                fe = [d for d in res if res[d]]
                inf = [d for d in res if not res[d]]
                w("q=%d %s: d_min=%s; gescannt 0-%d; zulaessig: %s; unzulaessig: %s" % (
                    q, VNAME[v], dmin if dmin is not None else ">cap", max(res),
                    ranges(fe), ranges(inf)))
        else:
            dm[(False, False)], _ = search_large(q, False, False, cap, 0)
            for v in [(True, False), (False, True)]:
                lb = dm[(False, False)]
                dm[v] = None if lb is None else search_large(q, v[0], v[1], cap, lb)[0]
            lbs = [dm[(True, False)], dm[(False, True)]]
            if None in lbs:
                dm[(True, True)] = None
            else:
                dm[(True, True)], _ = search_large(q, True, True, cap, max(lbs))
        table.append((q, dm))
        print("q=%d done" % q, file=sys.stderr, flush=True)
    w("")
    w("## Tabelle d_min (kleinstes d mit zulaessigem LP)")
    w("# c1 = floor(q^(7/5)(9/4)^(1/5)) [exakt: max m mit 4m^5 <= 9q^7], c2 = floor(q^(3/2)),")
    w("# c3 = 4*floor(q^(3/2)), c4 = q^2. Quotienten fuer Variante +atom,+par (exakt gerundet).")
    hdr = "%4s | %10s %10s %10s %10s | %6s %6s %6s %6s | %10s %10s" % (
        "q", "-at,-par", "+at,-par", "-at,+par", "+at,+par", "c1", "c2", "c3", "c4",
        "dmin/q", "dmin/q^2")
    w(hdr)
    for q, dm in table:
        def f(v):
            return ">cap" if dm[v] is None else str(dm[v])
        c2 = math.isqrt(q ** 3)
        D = dm[(True, True)]
        r1 = dec6(Fraction(D, q)) if D is not None else "-"
        r2 = dec6(Fraction(D, q * q)) if D is not None else "-"
        w("%4d | %10s %10s %10s %10s | %6d %6d %6d %6d | %10s %10s" % (
            q, f(VARIANTS[0]), f(VARIANTS[1]), f(VARIANTS[2]), f(VARIANTS[3]),
            iroot5_floor_cmp(q), c2, 4 * c2, q * q, r1, r2))
    w("")
    w("## Aufgabe 4: hypothetische MDS-Verteilung bei d=0 (a_0=1, a_q=C(q+2,2)(q-1),")
    w("##   a_{q+2}=q(q-1)^2/2, sonst 0); Pruefung C1, C3 (d=0) und min_j sum a_i K_j(i)")
    for q, _ in table:
        k = q + 2
        a = [0] * (k + 1)
        a[0] = 1
        a[q] = comb(q + 2, 2) * (q - 1)
        a[q + 2] = q * (q - 1) ** 2 // 2
        G, h, E, e = build_lp(q, 0, True, False)
        c1 = sum(a) == q ** 3
        c3 = True
        for j in (1, 2, 3):
            val = q ** 3 * sum(comb(k - i, j) * a[i] for i in range(k + 1))
            if val != comb(k, j) * q ** (6 - j):
                c3 = False
        dels = [sum(a[i] * kraw(k, q, j, i) for i in range(k + 1)) for j in range(1, k + 1)]
        mn = min(dels)
        jm = [j + 1 for j in range(k) if dels[j] == mn]
        w("q=%d: C1 %s, C3 %s, min_j Delsarte = %d (bei j=%s), C2 %s, C1-C3 gesamt %s" % (
            q, "ja" if c1 else "nein", "ja" if c3 else "nein", mn,
            ",".join(map(str, jm)), "ja" if mn >= 0 else "nein",
            "zulaessig" if check_point(G, h, E, e, a) else "unzulaessig"))
    w("")
    w("## Aufgabe 5: echte CA(N;3,q+2,q) - Pruefung von C1-C4 und Modellkonsistenz")
    w("# ident = N*P_j stimmt mit direkter Projektionssumme sum_J sum_u m_J(u)^2 ueberein (j=1,2,3)")
    w("# LP = exakte Verteilung erfuellt das ganzzahlige LP-Modell (+atom,+par) bei diesem d")
    arrs = []
    for q in (3, 7):
        arrs.append(("Fusion U2a (Q=%d, Duplikate entfernt)" % (q + 1), q, fusion_array(q)))
    for q in (3, 5, 7, 9):
        arrs.append(("Greedy (xorshift64 Seed 20261206, q^3//2 Zufallszeilen)", q,
                     greedy_array(q, 20261206)))
    for name, q, rows in arrs:
        r = check_real(q, rows)
        if r is None:
            w("q=%d %s: KEINE 3-Ueberdeckung" % (q, name))
            continue
        yn = lambda b: "ja" if b else "nein"
        w("q=%d %s: N=%d d=%d | Ueberdeckung ja | C1 %s C2 %s (min %s) C3 %s ident %s C4 %s "
          "| C4-Schlupf = %s ~ %s | LP %s" % (
              q, name, r["N"], r["d"], yn(r["C1"]), yn(r["C2"]), r["C2min"], yn(r["C3"]),
              yn(r["ident"]), yn(r["C4"]), r["C4slack"],
              ("-" if r["C4slack"] < 0 else "") + dec6(abs(r["C4slack"])), yn(r["lp"])))
    w("")
    w("## Belegstatistik (Anzahl LP-Entscheidungen nach Belegweg)")
    w("float-geleiteter exakter Punkt: %d; float-geleitetes exaktes Farkas: %d; "
      "exakter Simplex zulaessig: %d; exakter Simplex unzulaessig: %d" % (
          STATS["float_feas"], STATS["float_farkas"], STATS["exact_feas"], STATS["exact_infeas"]))
    with open(args.out, "w") as fh:
        fh.write("\n".join(L) + "\n")


if __name__ == "__main__":
    main()
