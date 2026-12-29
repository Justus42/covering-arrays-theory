"""Gemeinsame Hilfsfunktionen: projektive Raeume ueber F_p (nur Standardbibliothek)."""
import itertools


def norm(v, p):
    """Projektiver Vertreter: erste Nichtnull-Koordinate = 1."""
    for x in v:
        if x % p:
            inv = pow(x, p - 2, p)
            return tuple((y * inv) % p for y in v)
    return None


def points(n, p):
    """Alle Punkte von PG(n-1, p) als normierte n-Tupel."""
    pts = []
    for v in itertools.product(range(p), repeat=n):
        if any(v) and norm(v, p) == v:
            pts.append(v)
    return pts


def det(m, p):
    m = [list(r) for r in m]
    n = len(m)
    d = 1
    for c in range(n):
        piv = next((r for r in range(c, n) if m[r][c] % p), None)
        if piv is None:
            return 0
        if piv != c:
            m[c], m[piv] = m[piv], m[c]
            d = -d
        d = d * m[c][c] % p
        inv = pow(m[c][c], p - 2, p)
        for r in range(c + 1, n):
            f = m[r][c] * inv % p
            if f:
                m[r] = [(a - f * b) % p for a, b in zip(m[r], m[c])]
    return d % p


def rank(rows, p):
    m = [list(r) for r in rows]
    rk = 0
    ncol = len(m[0]) if m else 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(m)) if m[r][c] % p), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][c], p - 2, p)
        m[rk] = [(a * inv) % p for a in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][c] % p:
                f = m[r][c]
                m[r] = [(a - f * b) % p for a, b in zip(m[r], m[rk])]
        rk += 1
    return rk


def nullspace(rows, p, ncol):
    """Basis des Kerns von rows (als Liste von Vektoren)."""
    m = [list(r) for r in rows]
    pivcols = []
    rk = 0
    for c in range(ncol):
        piv = next((r for r in range(rk, len(m)) if m[r][c] % p), None)
        if piv is None:
            continue
        m[rk], m[piv] = m[piv], m[rk]
        inv = pow(m[rk][c], p - 2, p)
        m[rk] = [(a * inv) % p for a in m[rk]]
        for r in range(len(m)):
            if r != rk and m[r][c] % p:
                f = m[r][c]
                m[r] = [(a - f * b) % p for a, b in zip(m[r], m[rk])]
        pivcols.append(c)
        rk += 1
    free = [c for c in range(ncol) if c not in pivcols]
    basis = []
    for fc in free:
        v = [0] * ncol
        v[fc] = 1
        for i, pc in enumerate(pivcols):
            v[pc] = (-m[i][fc]) % p
        basis.append(v)
    return basis


def matinv(m, p):
    n = len(m)
    a = [list(r) + [1 if i == j else 0 for j in range(n)] for i, r in enumerate(m)]
    for c in range(n):
        piv = next(r for r in range(c, n) if a[r][c] % p)
        a[c], a[piv] = a[piv], a[c]
        inv = pow(a[c][c], p - 2, p)
        a[c] = [(x * inv) % p for x in a[c]]
        for r in range(n):
            if r != c and a[r][c] % p:
                f = a[r][c]
                a[r] = [(x - f * y) % p for x, y in zip(a[r], a[c])]
    return [r[n:] for r in a]


def apply(m, v, p):
    return tuple(sum(a * b for a, b in zip(row, v)) % p for row in m)


def frame_map(q4, p):
    """Projektivitaet (3x3) mit q4[0..2] -> e1,e2,e3 und q4[3] -> (1,1,1); None, falls nicht in allg. Lage."""
    a, b, c, d = q4
    M = [[a[i], b[i], c[i]] for i in range(3)]  # Spalten a,b,c
    if det(M, p) == 0:
        return None
    Mi = matinv(M, p)
    lam = apply(Mi, d, p)  # d = lam0 a + lam1 b + lam2 c
    if any(x == 0 for x in lam):
        return None
    # g = diag(lam)^-1 * Mi : a -> e1/lam0 ~ e1 ... d -> (1,1,1)
    return [[(Mi[i][j] * pow(lam[i], p - 2, p)) % p for j in range(3)] for i in range(3)]


def veronese2(v, p):
    x, y, z = v
    return [x * x % p, y * y % p, z * z % p, x * y % p, x * z % p, y * z % p]


def on_conic(pts, p):
    """Liegen die Punkte (>= 5, Bogen) auf einem Kegelschnitt?"""
    return rank([veronese2(v, p) for v in pts], p) <= 5


def veronese3(v, p):
    """Die 10 quadratischen Monome in 4 Variablen."""
    out = []
    for i in range(4):
        for j in range(i, 4):
            out.append(v[i] * v[j] % p)
    return out
