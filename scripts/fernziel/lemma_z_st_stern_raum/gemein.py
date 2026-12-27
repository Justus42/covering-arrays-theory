"""Gemeinsame Hilfsfunktionen: Raummodell (Korang 3) ueber F_p.
Python 3, Standardbibliothek, deterministisch."""
import itertools


def norm(v, p):
    for c in v:
        if c % p:
            inv = pow(c, -1, p)
            return tuple(x * inv % p for x in v)
    return None


def cross(a, b, p):
    return ((a[1] * b[2] - a[2] * b[1]) % p, (a[2] * b[0] - a[0] * b[2]) % p,
            (a[0] * b[1] - a[1] * b[0]) % p)


def dot(a, b, p):
    return (a[0] * b[0] + a[1] * b[1] + a[2] * b[2]) % p


def all_points(p):
    return [v for v in itertools.product(range(p), repeat=3) if norm(v, p) == v]


def secant_data(K, p):
    """m_k je Spalte, Sekanten (als Normalen), s(P) je Punkt, Z(K)."""
    m = []
    secs = set()
    for i, k in enumerate(K):
        lines = {norm(cross(k, l, p), p) for j, l in enumerate(K) if j != i}
        m.append(len(lines))
        secs |= lines
    pts = all_points(p)
    s = {P: sum(1 for n in secs if dot(n, P, p) == 0) for P in pts}
    Kset = set(K)
    Z = [P for P in pts if s[P] == 0 and P not in Kset]
    return m, sorted(secs), s, Z


def check_B(W, secs, p):
    """(B): jede Sekantenform nimmt auf W alle p Werte an."""
    for n in secs:
        if len({dot(n, w, p) for w in W}) != p:
            return False
    return True


def check_G(W, K, p):
    Kset = set(K)
    for a, b in itertools.combinations(W, 2):
        d = norm(tuple((x - y) % p for x, y in zip(a, b)), p)
        if d is None or d in Kset:
            return False
    return True


def conflict_edges(W, secs, p):
    E = []
    for i, j in itertools.combinations(range(len(W)), 2):
        d = tuple((x - y) % p for x, y in zip(W[i], W[j]))
        if any(dot(n, d, p) == 0 for n in secs):
            E.append((i, j))
    return E


def min_vertex_cover(n, E, kmax):
    """Kleinste Knotenueberdeckung (Groesse <= kmax) durch Verzweigen; None, falls groesser."""
    def vc(edges, k):
        if not edges:
            return 0
        if k == 0:
            return None
        a, b = edges[0]
        best = None
        for v in (a, b):
            r = vc([e for e in edges if v not in e], k - 1)
            if r is not None and (best is None or r + 1 < best):
                best = r + 1
        return best
    for k in range(kmax + 1):
        r = vc(E, k)
        if r is not None:
            return r
    return None


def max_matching(n, E, kmax):
    """Groesstes Matching (Groesse <= kmax) durch Verzweigen ueber die erste Kante."""
    best = [0]

    def rec(edges, size):
        if size > best[0]:
            best[0] = size
        if not edges or best[0] >= kmax:
            return
        a, b = edges[0]
        rec([e for e in edges if a not in e and b not in e], size + 1)
        rec([e for e in edges[1:]], size)
    rec(E, 0)
    return best[0]
