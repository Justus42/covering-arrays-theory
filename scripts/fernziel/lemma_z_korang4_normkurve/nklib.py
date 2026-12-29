"""Normkurve K = {(1,t,t^2,t^3) : t in F_p} in PG(3,p), nur Standardbibliothek.

Konventionen wie docs/fernziel/LEMMA_Z_KORANG4_NORMKURVE_OPUS.md:
  Form u = (u0,u1,u2,u3) <-> Polynom f_u(t) = u0 + u1 t + u2 t^2 + u3 t^3;
  u verschwindet in k_t genau dann, wenn f_u(t) = 0.
  S = Punkte auf Sekanten (einschliesslich K); sichere Punkte/Geraden meiden S.
  frei: f_u hat hoechstens eine verschiedene Nullstelle in F_p.
"""
import itertools
from math import comb


def inv(a, p):
    return pow(a % p, p - 2, p)


def normalize(v, p):
    for x in v:
        if x % p:
            i = inv(x, p)
            return tuple((y * i) % p for y in v)
    return None


def pg_points(p, n=4):
    return [v for v in itertools.product(range(p), repeat=n) if any(v) and normalize(v, p) == v]


def dot(u, v, p):
    return sum(a * b for a, b in zip(u, v)) % p


def fu(u, t, p):
    return (u[0] + u[1] * t + u[2] * t * t + u[3] * t * t * t) % p


def roots(u, p):
    return [t for t in range(p) if fu(u, t, p) == 0]


def kpoint(t, p):
    return (1, t % p, t * t % p, t ** 3 % p)


def secant_set(p):
    """Alle Punkte auf Sekanten k_a k_b (a < b), dazu K."""
    K = [kpoint(t, p) for t in range(p)]
    S = set(K)
    for a, b in itertools.combinations(range(p), 2):
        for s in range(p):
            S.add(normalize(tuple((s * x + y) % p for x, y in zip(K[a], K[b])), p))
    return S


def line_points(a, b, p):
    pts = {normalize(a, p)}
    for s in range(p):
        pts.add(normalize(tuple((s * x + y) % p for x, y in zip(a, b)), p))
    return frozenset(pts)


def all_lines_rref(p):
    """Alle Geraden von PG(3,p) als Paare (a, b) in reduzierter Stufenform."""
    out = []
    for i, j in itertools.combinations(range(4), 2):
        free_a = [c for c in range(4) if c > i and c != j]
        free_b = [c for c in range(4) if c > j]
        for va in itertools.product(range(p), repeat=len(free_a)):
            for vb in itertools.product(range(p), repeat=len(free_b)):
                a = [0] * 4
                b = [0] * 4
                a[i] = 1
                b[j] = 1
                for c, x in zip(free_a, va):
                    a[c] = x
                for c, x in zip(free_b, vb):
                    b[c] = x
                out.append((tuple(a), tuple(b)))
    return out


def annihilator(vecs, p, n=4):
    rows = [list(v) for v in vecs]
    piv = []
    r = 0
    for c in range(n):
        q = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if q is None:
            continue
        rows[r], rows[q] = rows[q], rows[r]
        iv = inv(rows[r][c], p)
        rows[r] = [(x * iv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv.append(c)
        r += 1
    basis = []
    for fc in [c for c in range(n) if c not in piv]:
        u = [0] * n
        u[fc] = 1
        for i, pc in enumerate(piv):
            u[pc] = (-rows[i][fc]) % p
        basis.append(tuple(u))
    return basis


def act(u, a, b, p):
    """Form zu f_u(a t + b) (Wirkung von t -> a t + b), normiert."""
    c = [0] * 4
    for k in range(4):
        for j in range(k + 1):
            c[j] = (c[j] + u[k] * comb(k, j) * pow(a, j, p) * pow(b, k - j, p)) % p
    return normalize(tuple(c), p)


def free_plane_orbits(p):
    """Bahnvertreter freier Formen (Ebenen mit <= 1 Spalte) unter t -> a t + b."""
    seen = set()
    reps = []
    for u in pg_points(p):
        if len(roots(u, p)) > 1 or u in seen:
            continue
        orb = {act(u, a, b, p) for a in range(1, p) for b in range(p)}
        seen |= orb
        reps.append((u, len(orb)))
    return reps


def degree(u):
    return max(i for i in range(4) if u[i])


# ---------------------------------------------------------------- F_{p^2}
class Fp2:
    """F_p[i]/(i^2 - n), n Nichtrest."""

    def __init__(self, p):
        self.p = p
        self.n = next(x for x in range(2, p) if pow(x, (p - 1) // 2, p) == p - 1)

    def mul(self, x, y):
        p, n = self.p, self.n
        return ((x[0] * y[0] + n * x[1] * y[1]) % p, (x[0] * y[1] + x[1] * y[0]) % p)

    def elems_nonrational(self):
        p = self.p
        return [(a, b) for a in range(p) for b in range(1, p)]


def osculating_pencil(theta, F):
    """Reelle Formen, die die Schmiegebenen in theta und conj(theta) aufspannen:
    Real- und Imaginaerteil von (t - theta)^3 (Koeffizientenvektor)."""
    p = F.p
    mt = ((-theta[0]) % p, (-theta[1]) % p)
    # (t + mt)^3 = t^3 + 3 mt t^2 + 3 mt^2 t + mt^3
    mt2 = F.mul(mt, mt)
    mt3 = F.mul(mt2, mt)
    coeffs = [mt3, ((3 * mt2[0]) % p, (3 * mt2[1]) % p), ((3 * mt[0]) % p, (3 * mt[1]) % p), (1, 0)]
    re = tuple(c[0] for c in coeffs)
    im = tuple(c[1] for c in coeffs)
    return re, im


def chord_pencil(theta, F):
    """Formen der Ebenen durch die imaginaere Sehne zu theta: q(t) * (t - x), q Minimalpolynom."""
    p = F.p
    a, b = theta  # theta = a + b i, q(t) = t^2 - 2a t + a^2 - n b^2
    q = ((a * a - F.n * b * b) % p, (-2 * a) % p, 1)
    u1 = (q[0], q[1], q[2], 0)            # q * 1
    u2 = (0, q[0], q[1], q[2])            # q * t
    return u1, u2


def pencil_key(u1, u2, p):
    """Kanonischer Schluessel eines Formenbueschels (2-dim Unterraum)."""
    mem = set()
    for s in range(p):
        mem.add(normalize(tuple((s * x + y) % p for x, y in zip(u1, u2)), p))
    mem.add(normalize(u1, p))
    return frozenset(mem)
