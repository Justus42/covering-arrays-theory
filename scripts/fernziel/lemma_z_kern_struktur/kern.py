"""Gemeinsame Routinen: Kernmenge Z(K) einer p-Menge K in PG(2,p), p prim.

Punkte als normierte Tripel (erste nichtnull Koordinate = 1). Z(K) = Punkte
ausserhalb K auf keiner Sekante von K. Zwei unabhaengige Berechnungswege:
  zset_proj(K): projektiv, Punkt fuer Punkt (Verbindungsgeraden zaehlen);
  zset_graph(f): im Graphchart (K = Graph von f, Ferngerade K-frei).
"""
from itertools import combinations


def norm(v, p):
    for c in v:
        if c % p:
            inv = pow(c, p - 2, p)
            return tuple(x * inv % p for x in v)
    raise ValueError("Nullvektor")


def points(p):
    pts = [(1, a, b) for a in range(p) for b in range(p)]
    pts += [(0, 1, b) for b in range(p)] + [(0, 0, 1)]
    return pts


def cross(u, v, p):
    return norm(((u[1] * v[2] - u[2] * v[1]) % p, (u[2] * v[0] - u[0] * v[2]) % p,
                 (u[0] * v[1] - u[1] * v[0]) % p), p)


def on(P, L, p):
    return (P[0] * L[0] + P[1] * L[1] + P[2] * L[2]) % p == 0


def zset_proj(K, p):
    """Z(K) direkt: P nicht in K, die Geraden P-k (k in K) paarweise verschieden."""
    Ks = set(K)
    Z = []
    for P in points(p):
        if P in Ks:
            continue
        seen = set()
        ok = True
        for k in K:
            L = cross(P, k, p)
            if L in seen:
                ok = False
                break
            seen.add(L)
        if ok:
            Z.append(P)
    return Z


def zset_graph(f, p):
    """Z fuer K = {(1,x,f(x))}: Vertikalrichtung (0,0,1), nichtbestimmte
    Richtungen (0,1,m) und affine Nuklei (1,a,b)."""
    inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]
    Z = [(0, 0, 1)]
    for m in range(p):
        if len({(f[x] - m * x) % p for x in range(p)}) == p:
            Z.append((0, 1, m))
    for a in range(p):
        for b in range(p):
            if b == f[a]:
                continue
            s = set()
            ok = True
            for x in range(p):
                if x == a:
                    continue
                t = (f[x] - b) * inv[(x - a) % p] % p
                if t in s:
                    ok = False
                    break
                s.add(t)
            if ok:
                Z.append((1, a, b))
    return Z


def graph_K(f, p):
    return [(1, x, f[x] % p) for x in range(p)]


def lines(p):
    return points(p)  # dual: Geraden als Koordinatentripel


def line_occ(S, p, Ls=None):
    """Belegung aller Geraden mit Punkten aus S: dict L -> Anzahl."""
    Ls = Ls or lines(p)
    return {L: sum(1 for P in S if on(P, L, p)) for L in Ls}


def max_line(S, p, Ls=None):
    occ = line_occ(S, p, Ls)
    L = max(occ, key=lambda L: (occ[L], L))
    return occ[L], L


def b_value(Z, p, Ls=None):
    """b(Z) = min_l |Z \\ l| (Abstand von der Kollinearitaet)."""
    if not Z:
        return 0
    m, _ = max_line(Z, p, Ls)
    return len(Z) - m


def free_line(z, K, p):
    """Die einzige K-freie Gerade durch den Kernpunkt z."""
    used = {cross(z, k, p) for k in K}
    for P in points(p):
        if P != z:
            L = cross(z, P, p)
            if L not in used:
                return L
    raise AssertionError


def secants(K, p):
    return {cross(a, b, p) for a, b in combinations(K, 2)}


def m_k(K, p):
    """m_k = Zahl der Sekanten durch k."""
    return [len({cross(k, l, p) for l in K if l != k}) for k in K]


def rho_profile(Z, p, Ls=None):
    """R(Z) = min_l max_{z in Z \\ l} rho(z), rho(z) = sum_{L durch z} (s_L-1)(s_L-2),
    s_L = |Z cap L|. Liefert (R, beste Gerade l, |Z \\ l|)."""
    Ls = Ls or lines(p)
    occ = line_occ(Z, p, Ls)
    rich = [L for L in Ls if occ[L] >= 3]
    rho = {z: sum((occ[L] - 1) * (occ[L] - 2) for L in rich if on(z, L, p)) for z in Z}
    best = None
    for l in Ls:
        out = [z for z in Z if not on(z, l, p)]
        R = max((rho[z] for z in out), default=0)
        key = (R, len(out))
        if best is None or key < best[0]:
            best = (key, l)
    (R, nout), l = best
    return R, l, nout
