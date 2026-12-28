"""Gemeinsame Hilfsfunktionen (eigenstaendig, nur Standardbibliothek).

Projektivpunkte von PG(2,p) als normierte Tripel (erste Nichtnull-Koordinate 1).
Eine Linearform u wird mit ihrem Koeffiziententripel identifiziert, u(w) = u.w.
"""
from itertools import combinations


def norm(v, p):
    v = tuple(x % p for x in v)
    for x in v:
        if x:
            inv = pow(x, p - 2, p)
            return tuple(y * inv % p for y in v)
    return None


def proj_points(p):
    pts = [(1, a, b) for a in range(p) for b in range(p)]
    pts += [(0, 1, b) for b in range(p)]
    pts.append((0, 0, 1))
    return pts


def dot(u, w, p):
    return (u[0] * w[0] + u[1] * w[1] + u[2] * w[2]) % p


def cross(a, b, p):
    return norm((a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2],
                 a[0] * b[1] - a[1] * b[0]), p)


def sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))


class Config:
    """Spaltenmenge K mit Sekanten, s(P), Z(K), m_k."""

    def __init__(self, K, p):
        self.p = p
        self.K = [norm(k, p) for k in K]
        assert len(set(self.K)) == len(self.K) == p, "K braucht p verschiedene Punkte"
        self.Kset = set(self.K)
        lines = {}
        for a, b in combinations(self.K, 2):
            l = cross(a, b, p)
            lines.setdefault(l, set()).update((a, b))
        self.sec = sorted(lines)                    # Normalen der Sekanten
        self.secK = lines
        assert len(self.sec) > 1, "K kollinear"
        self.pts = proj_points(p)
        self.s = {P: 0 for P in self.pts}
        for l in self.sec:
            for P in self.pts:
                if dot(l, P, p) == 0:
                    self.s[P] += 1
        self.Z = [P for P in self.pts if P not in self.Kset and self.s[P] == 0]
        self.m = {k: self.s[k] for k in self.K}

    def n_of(self, t):
        return sum(1 for k in self.K if self.m[k] > t)


def check_layer(C, W):
    """(B) und (G) pruefen; gibt Konfliktkanten-Bitmasken zurueck oder None."""
    p = C.p
    if len(set(W)) != len(W):
        return None
    for u in C.sec:
        if len({dot(u, w, p) for w in W}) != p:
            return None
    n = len(W)
    adj = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            P = norm(sub(W[i], W[j], p), p)
            if P in C.Kset:
                return None
            if C.s[P] > 0:
                adj[i] |= 1 << j
                adj[j] |= 1 << i
    return adj


def alpha(adj):
    """Unabhaengigkeitszahl, exakt (Verzweigen ueber Knoten maximalen Grades)."""
    n = len(adj)
    memo = {}

    def rec(S):
        if S in memo:
            return memo[S]
        if S == 0:
            return 0
        best_v, best_d = -1, -1
        T = S
        while T:
            b = T & -T
            v = b.bit_length() - 1
            T ^= b
            dg = bin(adj[v] & S).count("1")
            if dg > best_d:
                best_v, best_d = v, dg
        if best_d == 0:
            r = bin(S).count("1")
        elif best_d == 1:
            # Knoten vom Grad <=1 ueberall: Matching-Struktur, gierig korrekt
            v = best_v
            r = max(rec(S & ~(1 << v)), 1 + rec(S & ~(1 << v) & ~adj[v]))
        else:
            v = best_v
            r = max(rec(S & ~(1 << v)), 1 + rec(S & ~(1 << v) & ~adj[v]))
        memo[S] = r
        return r

    return rec((1 << n) - 1)


def matching(adj):
    """Groesstes Matching, exakt per Rekursion (kleine Graphen)."""
    n = len(adj)
    memo = {}

    def rec(S):
        if S in memo:
            return memo[S]
        if S == 0:
            return 0
        v = (S & -S).bit_length() - 1
        T = S & ~(1 << v)
        best = rec(T)
        N = adj[v] & T
        while N:
            b = N & -N
            N ^= b
            best = max(best, 1 + rec(T & ~b))
        memo[S] = best
        return best

    return rec((1 << n) - 1)


def esym(vals, J, p):
    """e_0..e_J der Werte (mod p)."""
    e = [1] + [0] * J
    for a in vals:
        for j in range(J, 0, -1):
            e[j] = (e[j] - 0 + e[j - 1] * a) % p
    return e


def moment_window(W, d, p, cap):
    """Groesstes t <= cap mit e_j(u(W)) = 0 fuer d < j <= t als Formen.

    Eine Form vom Grad j < p verschwindet genau dann identisch, wenn sie auf
    allen Projektivpunkten verschwindet (Homogenitaet, Grad < p je Variable).
    (M) bis t ist nach Newton (t < p) gleichwertig damit.
    """
    first_bad = cap + 1
    for u in proj_points(p):
        e = esym([dot(u, w, p) for w in W], cap, p)
        for j in range(d + 1, first_bad):
            if e[j]:
                first_bad = j
                break
        if first_bad == d + 1:
            break
    return first_bad - 1


def G_coeffs(W, d, u, p):
    """G(T,u) als e_0..e_d (Vorzeichen in esym enthalten: prod (T - a) = sum (-1)^j e_j T^{n-j})."""
    return esym([dot(u, w, p) for w in W], d, p)


def polymul_e(a, b, p):
    """Produkt zweier 'e-Folgen' (Koeffizienten von prod(1+aX)) bis volle Laenge."""
    r = [0] * (len(a) + len(b) - 1)
    for i, x in enumerate(a):
        if x:
            for j, y in enumerate(b):
                r[i + j] = (r[i + j] + x * y) % p
    return r
