#!/usr/bin/env python3
"""R1-VIER-SPALTEN, Stufe 1: gemeinsame Bausteine fuer Einblock-Zeugen.

Einblock-Zeuge zu (q, M, p): k = q+2, N = q^3 + q*M. Ein Zeilentyp L hat ein
Symbol a auf einem Block B der Laenge L, die uebrigen k-L Stellen tragen
paarweise verschiedene Symbole != a; Block, Symbol und Rest gleichverteilt,
Typ L mit Wahrscheinlichkeit p_L. Projektionen auf <= 3 Spalten sind genau
dann exakt (Ueberschuss M nur auf konstanten Zellen), wenn
  E[(L)_2] = (k)_2 (q+M)/(q^2+M),   E[(L)_3] = (k)_3 (1+M)/(q^2+M).

Alles exakt rational (Fraction / int). Alternierende Reihen mit fallenden
Gliedern werden abgebrochen; die Teilsummen schliessen den Wert ein
(Bonferroni), die Schranken werden nach aussen auf den Nenner 10^DIG
gerundet. Nur Standardbibliothek.
"""
from fractions import Fraction as F
from math import comb, isqrt

DIG = 45            # Nenner 10^DIG fuer nach aussen gerundete Schranken
TERMS = 60          # Abbruch der alternierenden Reihen (Fehler < 1/TERMS!)
SCALE = 10 ** DIG


def fall(n, j):
    r = 1
    for i in range(j):
        r *= (n - i)
    return r


def rdown(x):
    """Groesste Zahl mit Nenner 10^DIG, die <= x ist."""
    x = F(x)
    return F((x.numerator * SCALE) // x.denominator, SCALE)


def rup(x):
    x = F(x)
    return F(-((-x.numerator * SCALE) // x.denominator), SCALE)


_p0 = {}


def p0(n, Q):
    """Einschliessung (lo, hi) von P0(n; Q) = sum_j (-1)^j C(n,j)/(Q)_j.

    Wahrscheinlichkeit, dass eine gleichverteilte Injektion in Q Symbole an
    n festen Stellen je ein verbotenes Symbol meidet (0 <= n <= Q). Glieder
    fallen (Quotient (n-j)/((j+1)(Q-j)) <= 1), Teilsummen schliessen ein.
    Fuer n <= TERMS exakt (lo == hi vor dem Runden).
    """
    key = (n, Q)
    if key in _p0:
        return _p0[key]
    assert 0 <= n <= Q, (n, Q)
    s = F(0)
    a = F(1)
    lo = hi = None
    j = 0
    while True:
        s += a if j % 2 == 0 else -a
        if j % 2 == 0:
            hi = s
        else:
            lo = s
        if j == n:
            lo = hi = s
            break
        if j >= TERMS and lo is not None and hi is not None:
            break
        a = a * (n - j) / ((j + 1) * (Q - j))
        j += 1
    res = (rdown(lo), rup(hi))
    assert 0 <= res[0] <= res[1] <= 1
    _p0[key] = res
    return res


def p0_exact(n, Q):
    s = F(0)
    a = F(1)
    for j in range(n + 1):
        s += a if j % 2 == 0 else -a
        if j < n:
            a = a * (n - j) / ((j + 1) * (Q - j))
    return s


_kk = {}


def K(q, L, L2):
    """Einschliessung von K(L,L') = P(keine Uebereinstimmung ausserhalb der
    Bloecke | gleiches Symbol, festes Tripel J in beiden Bloecken)
    = sum_j (-1)^j (k-L)_j (k-L')_j / (j! ((q-1)_j)^2),  k = q+2.
    """
    key = (q, min(L, L2), max(L, L2))
    if key in _kk:
        return _kk[key]
    k = q + 2
    u, v = k - L, k - L2
    assert 0 <= u <= q - 1 and 0 <= v <= q - 1
    top = min(u, v)
    s = F(0)
    a = F(1)
    lo = hi = None
    j = 0
    while True:
        s += a if j % 2 == 0 else -a
        if j % 2 == 0:
            hi = s
        else:
            lo = s
        if j == top:
            lo = hi = s
            break
        if j >= TERMS and lo is not None and hi is not None:
            break
        a = a * (u - j) * (v - j) / ((j + 1) * (q - 1 - j) ** 2)
        j += 1
    res = (rdown(lo), rup(hi))
    assert 0 <= res[0] <= res[1] <= 1
    _kk[key] = res
    return res


def moments(q, M):
    k = q + 2
    return (F(fall(k, 2) * (q + M), q * q + M),
            F(fall(k, 3) * (1 + M), q * q + M))


def solve3(q, M, Ls):
    """Eindeutige Gewichte auf drei Laengen (exakt); None, falls singulaer."""
    A, B = moments(q, M)
    x = [fall(l, 2) for l in Ls]
    y = [fall(l, 3) for l in Ls]
    dx1, dx2 = x[1] - x[0], x[2] - x[0]
    dy1, dy2 = y[1] - y[0], y[2] - y[0]
    det = dx1 * dy2 - dx2 * dy1
    if det == 0:
        return None
    p1 = ((A - x[0]) * dy2 - (B - y[0]) * dx2) / det
    p2 = (dx1 * (B - y[0]) - dy1 * (A - x[0])) / det
    return [1 - p1 - p2, p1, p2]


def check_member(q, M, Ls, p):
    """Momentgleichungen und alle Zelltypen auf <= 3 Spalten exakt pruefen."""
    k = q + 2
    N = q ** 3 + q * M
    A, B = moments(q, M)
    assert sum(p) == 1 and min(p) > 0
    assert all(3 <= l <= k for l in Ls)
    assert sum(w * fall(l, 2) for w, l in zip(p, Ls)) == A
    assert sum(w * fall(l, 3) for w, l in zip(p, Ls)) == B
    n1 = F(N, q)
    n2 = n1 * A / fall(k, 2)          # n_ij(a,a)
    n3 = n1 * B / fall(k, 3)          # n_J(a,a,a)
    assert n1 == q * q + M and n2 == q + M and n3 == 1 + M
    assert (n1 - n2) / (q - 1) == q           # n_ij(a,b), a != b
    assert (n2 - n3) / (q - 1) == 1           # n_J(a,a,c)
    if q > 2:
        assert (q - 2) / F(q - 2) == 1        # n_J(a,b,c) = (q - 2)/(q - 2)
    return N


def omega(q, M, Ls, p):
    """Tripelmasse omega_L = N p_L (L)_3 / (q (k)_3); Summe 1 + M."""
    k = q + 2
    N = q ** 3 + q * M
    w = [F(N) * pl * fall(l, 3) / (q * fall(k, 3)) for pl, l in zip(p, Ls)]
    assert sum(w) == 1 + M
    return w


def literal(q):
    """Zeuge aus R1_EXPONENT_32 Abschnitt 2.1."""
    M = isqrt(16 * q)
    M += int(M * M < 16 * q)
    Ls = [isqrt(9 * q) // 4, 2 * isqrt(q), 12 * isqrt(q)]
    p = solve3(q, M, Ls)
    return M, Ls, p


# ---------------------------------------------------------------- exaktes LP

def simplex(c, A_eq, b_eq, A_ub, b_ub):
    """min c.x, A_eq x = b_eq, A_ub x <= b_ub, x >= 0; exakt (Fraction).

    Zwei Phasen, Regel von Bland. Rueckgabe ('opt', wert, x) oder
    ('infeasible', None, None) oder ('unbounded', None, None).
    Nur fuer kleine Probleme gedacht.
    """
    n = len(c)
    rows = []
    for a, b in zip(A_eq, b_eq):
        rows.append(([F(v) for v in a], F(b), None))
    for i, (a, b) in enumerate(zip(A_ub, b_ub)):
        rows.append(([F(v) for v in a], F(b), i))
    ns = len(A_ub)
    m = len(rows)
    ncol = n + ns + m            # x, Schlupf, kuenstlich
    T = []
    for r, (a, b, si) in enumerate(rows):
        row = a + [F(0)] * (ns + m)
        if si is not None:
            row[n + si] = F(1)
        if b < 0:
            row = [-v for v in row]
            b = -b
        row[n + ns + r] = F(1)
        T.append(row + [b])
    basis = [n + ns + r for r in range(m)]

    def run(cost, allowed):
        # reduzierte Kosten
        z = [F(0)] * (ncol + 1)
        for j in range(ncol + 1):
            z[j] = (cost[j] if j < ncol else F(0)) - sum(
                cost[basis[r]] * T[r][j] for r in range(m))
        while True:
            ent = None
            for j in range(ncol):
                if allowed[j] and z[j] < 0:
                    ent = j
                    break
            if ent is None:
                return 'opt', -z[ncol]
            best = None
            for r in range(m):
                if T[r][ent] > 0:
                    ratio = T[r][ncol] / T[r][ent]
                    if best is None or ratio < best[0] or (
                            ratio == best[0] and basis[r] < basis[best[1]]):
                        best = (ratio, r)
            if best is None:
                return 'unbounded', None
            r = best[1]
            piv = T[r][ent]
            T[r] = [v / piv for v in T[r]]
            for r2 in range(m):
                if r2 != r and T[r2][ent] != 0:
                    f = T[r2][ent]
                    T[r2] = [v - f * w for v, w in zip(T[r2], T[r])]
            f = z[ent]
            z = [v - f * w for v, w in zip(z, T[r])]
            basis[r] = ent

    cost1 = [F(0)] * (n + ns) + [F(1)] * m
    st, val = run(cost1, [True] * ncol)
    assert st == 'opt'
    if val != 0:
        return 'infeasible', None, None
    # kuenstliche Variablen aus der Basis draengen
    for r in range(m):
        if basis[r] >= n + ns:
            for j in range(n + ns):
                if T[r][j] != 0:
                    piv = T[r][j]
                    T[r] = [v / piv for v in T[r]]
                    for r2 in range(m):
                        if r2 != r and T[r2][j] != 0:
                            f = T[r2][j]
                            T[r2] = [v - f * w for v, w in zip(T[r2], T[r])]
                    basis[r] = j
                    break
    cost2 = [F(v) for v in c] + [F(0)] * (ns + m)
    allowed = [True] * (n + ns) + [False] * m
    st, val = run(cost2, allowed)
    if st != 'opt':
        return st, None, None
    x = [F(0)] * n
    for r in range(m):
        if basis[r] < n:
            x[basis[r]] = T[r][ncol]
    return 'opt', val, x


def cstar_F(q, M, Ls, p, which):
    """Kleinstes C, fuer das (B)+(F) loesbar ist, wenn K durch seine untere
    (which = 0) bzw. obere (which = 1) Schranke ersetzt wird.

    Reduktion: Y(L,L') = Summe der Paarmasse ueber alle Blockschnitte,
    gewichtet mit C(t,3). (B)+(F) ist gleichwertig zu: G symmetrisch,
    0 <= G <= C, sum_L' omega_L' K(L,L') G(L,L') = M fuer jedes L.
    C* faellt monoton in K, also C*(K_hi) <= C* <= C*(K_lo).
    Rueckgabe (C, G als dict, avail-Liste).
    """
    m = len(Ls)
    w = omega(q, M, Ls, p)
    a = [[w[j] * K(q, Ls[i], Ls[j])[which] for j in range(m)]
         for i in range(m)]
    idx = {}
    for i in range(m):
        for j in range(i, m):
            idx[(i, j)] = len(idx)
    nv = len(idx) + 1                 # letzte Variable: C
    A_eq, b_eq, A_ub, b_ub = [], [], [], []
    for i in range(m):
        row = [F(0)] * nv
        for j in range(m):
            row[idx[(min(i, j), max(i, j))]] += a[i][j]
        A_eq.append(row)
        b_eq.append(F(M))
    for key, v in idx.items():
        row = [F(0)] * nv
        row[v] = F(1)
        row[nv - 1] = F(-1)
        A_ub.append(row)
        b_ub.append(F(0))
    c = [F(0)] * (nv - 1) + [F(1)]
    st, val, x = simplex(c, A_eq, b_eq, A_ub, b_ub)
    assert st == 'opt', st
    G = {key: x[v] for key, v in idx.items()}
    # Probe der Loesung
    for i in range(m):
        assert sum(a[i][j] * G[(min(i, j), max(i, j))]
                   for j in range(m)) == M
    assert all(0 <= g <= val for g in G.values())
    avail = [sum(a[i]) for i in range(m)]
    return val, G, avail


def dec(x, nd=6):
    """Dezimaldarstellung nur fuer die Anzeige (abgeschnitten)."""
    x = F(x)
    s = '-' if x < 0 else ''
    x = abs(x)
    ip = x.numerator // x.denominator
    fp = ((x - ip) * 10 ** nd)
    fp = fp.numerator // fp.denominator
    return f"{s}{ip}.{fp:0{nd}d}"
