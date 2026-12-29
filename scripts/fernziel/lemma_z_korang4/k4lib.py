"""Korang-4-Modell ueber F_p (p prim): Spalten K in PG(3,p), W in F_p^4.

Nur Standardbibliothek. Konventionen wie docs/fernziel/LEMMA_Z_KORANG4_OPUS.md §1:
  (B) W trifft jede Nebenklasse jedes U_L, L Sekante;
  (G) keine Differenz zweier W-Punkte in <k>, k in K;
  Konflikt: w != w' mit [w - w'] auf einer Sekante, nicht in K.
"""
import itertools
import os
import random


def inv(a, p):
    return pow(a % p, p - 2, p)


def normalize(v, p):
    """Projektiver Normalvertreter: erste Nicht-Null-Koordinate = 1."""
    v = tuple(x % p for x in v)
    for x in v:
        if x:
            i = inv(x, p)
            return tuple((y * i) % p for y in v)
    return None


def pg_points(p, n=4):
    pts = []
    for v in itertools.product(range(p), repeat=n):
        if any(v) and normalize(v, p) == v:
            pts.append(v)
    return pts


def all_vectors(p, n=4):
    return list(itertools.product(range(p), repeat=n))


def sub(a, b, p):
    return tuple((x - y) % p for x, y in zip(a, b))


def add(a, b, p):
    return tuple((x + y) % p for x, y in zip(a, b))


def scal(c, a, p):
    return tuple((c * x) % p for x in a)


def dot(u, w, p):
    return sum(x * y for x, y in zip(u, w)) % p


def rank(vecs, p):
    rows = [list(v) for v in vecs]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = inv(rows[r][c], p)
        rows[r] = [(x * iv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        r += 1
    return r


def nullspace(vecs, p, n=4):
    """Basis des Annullators {u : u.v = 0 fuer alle v in vecs}."""
    rows = [list(v) for v in vecs]
    piv_cols = []
    r = 0
    for c in range(n):
        piv = None
        for i in range(r, len(rows)):
            if rows[i][c] % p:
                piv = i
                break
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        iv = inv(rows[r][c], p)
        rows[r] = [(x * iv) % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(x - f * y) % p for x, y in zip(rows[i], rows[r])]
        piv_cols.append(c)
        r += 1
    free = [c for c in range(n) if c not in piv_cols]
    basis = []
    for fc in free:
        u = [0] * n
        u[fc] = 1
        for i, pc in enumerate(piv_cols):
            u[pc] = (-rows[i][fc]) % p
        basis.append(tuple(u))
    return basis


def line_points(a, b, p):
    """Projektive Punkte der Geraden durch die Punkte a, b."""
    pts = {normalize(a, p)}
    for s in range(p):
        pts.add(normalize(add(scal(s, a, p), b, p), p))
    return frozenset(pts)


# ---------------------------------------------------------------- Spaltenmengen

def K_normkurve(p):
    return [normalize((1, t, t * t, t ** 3), p) for t in range(p)]


def K_kegel_plus(p):
    """p-1 Punkte eines Kegelschnitts in der Ebene x3 = 0 plus ein Punkt ausserhalb."""
    K = [normalize((1, t, t * t, 0), p) for t in range(p - 1)]
    K.append((0, 0, 0, 1))
    return K


def K_zwei_kegel(p):
    """(p+1)/2 bzw. (p-1)/2 Punkte zweier Kegelschnitte in verschiedenen Ebenen."""
    a = (p + 1) // 2
    K = [normalize((1, t, t * t, 0), p) for t in range(a)]
    K += [normalize((1, 0, t * t + 1, t + 1), p) for t in range(1, p - a + 1)]
    return K


def K_linie_plus(p, m=2):
    """p-m Punkte auf der Geraden <e0,e1>, dazu m Punkte ausserhalb (spannend)."""
    K = [normalize((1, t, 0, 0), p) for t in range(p - m)]
    extra = [(0, 0, 1, 0), (0, 0, 0, 1), (0, 0, 1, 1), (1, 0, 1, 2), (0, 1, 2, 1)]
    K += extra[:m]
    return K


def K_zufall(p, seed):
    rng = random.Random(seed)
    pts = pg_points(p)
    while True:
        K = rng.sample(pts, p)
        if rank(K, p) == 4:
            return sorted(K)


def K_moment(p, e):
    """Momentkurve (1, t, t^2, t^e)."""
    return [normalize((1, t, t * t, pow(t, e, p)), p) for t in range(p)]


FAMILIEN = {
    "normkurve": lambda p: K_normkurve(p),
    "kegel_plus": lambda p: K_kegel_plus(p),
    "zwei_kegel": lambda p: K_zwei_kegel(p),
    "linie_plus2": lambda p: K_linie_plus(p, 2),
    "linie_plus3": lambda p: K_linie_plus(p, 3),
    "moment4": lambda p: K_moment(p, 4),
    "zufall1": lambda p: K_zufall(p, 1),
    "zufall2": lambda p: K_zufall(p, 2),
}


# ---------------------------------------------------------------- Geometrie von K

class Geo:
    def __init__(self, K, p):
        self.p = p
        self.K = [normalize(k, p) for k in K]
        assert len(set(self.K)) == len(self.K)
        assert rank(self.K, p) == 4, "K spannt nicht"
        self.Kset = set(self.K)
        lines = {}
        for i, j in itertools.combinations(range(len(self.K)), 2):
            L = line_points(self.K[i], self.K[j], p)
            lines.setdefault(L, set()).update((i, j))
        self.sec = list(lines.keys())            # Sekanten als Punktmengen
        self.sec_cols = [sorted(lines[L]) for L in self.sec]
        # Annullator (2 Formen) je Sekante
        self.forms = []
        for L, cols in zip(self.sec, self.sec_cols):
            a, b = self.K[cols[0]], self.K[cols[1]]
            self.forms.append(nullspace([a, b], p))
        self.secpts = set().union(*self.sec) if self.sec else set()
        self.conf_dirs = self.secpts - self.Kset   # Konfliktrichtungen
        self.m = [sum(1 for c in self.sec_cols if i in c) for i in range(len(self.K))]

    def coset(self, si, w):
        f1, f2 = self.forms[si]
        return (dot(f1, w, self.p), dot(f2, w, self.p))

    def s_count(self):
        cnt = {}
        for L in self.sec:
            for P in L:
                cnt[P] = cnt.get(P, 0) + 1
        return cnt

    def n_of_t(self, t):
        return sum(1 for mk in self.m if mk > t)

    def lam(self):
        best = 2
        for L, cols in zip(self.sec, self.sec_cols):
            best = max(best, len(cols))
        return best


def check_layer(geo, W):
    """Gibt (B_ok, G_ok, delta) zurueck."""
    p = geo.p
    W = list(W)
    Wset = set(W)
    assert len(Wset) == len(W)
    delta = len(W) - p * p
    for si in range(len(geo.sec)):
        hit = set(geo.coset(si, w) for w in W)
        if len(hit) != p * p:
            return False, None, delta
    for k in geo.K:
        seen = set()
        # Nebenklassen von <k>: Normalform w - lambda k mit erster Nicht-Null-Koord. von k = 0
        piv = next(i for i, x in enumerate(k) if x)
        for w in W:
            lam_ = w[piv]  # k[piv] == 1
            rep = sub(w, scal(lam_, k, p), p)
            if rep in seen:
                return True, False, delta
            seen.add(rep)
    return True, True, delta


def conflict_edges(geo, W):
    p = geo.p
    W = list(W)
    E = []
    for a, b in itertools.combinations(range(len(W)), 2):
        d = normalize(sub(W[a], W[b], p), p)
        if d in geo.conf_dirs:
            E.append((a, b))
    return E


def occupancy_stats(geo, W):
    """Fuer jede Sekante: (Summe C(a,2), Zahl der Klassen mit a>=2)."""
    out = []
    for si in range(len(geo.sec)):
        cnt = {}
        for w in W:
            c = geo.coset(si, w)
            cnt[c] = cnt.get(c, 0) + 1
        out.append(sum(a * (a - 1) // 2 for a in cnt.values()))
    return out


def max_hyperplane(W, p):
    """max |W cap Pi| ueber alle affinen Hyperebenen Pi und eine maximierende Normale."""
    best = (-1, None, None)
    for u in pg_points(p):
        cnt = [0] * p
        for w in W:
            cnt[dot(u, w, p)] += 1
        c = max(range(p), key=lambda i: cnt[i])
        if cnt[c] > best[0]:
            best = (cnt[c], u, c)
    return best


def affine_rank(W, p):
    W = list(W)
    w0 = W[0]
    return rank([sub(w, w0, p) for w in W[1:]], p) if len(W) > 1 else 0


# ---------------------------------------------------------------- Graphen

def tau_exact(n, E, time_limit=60.0):
    """Knotenueberdeckungszahl via CP-SAT (exakt, falls OPTIMAL)."""
    from ortools.sat.python import cp_model
    if not E:
        return 0, True
    m = cp_model.CpModel()
    x = [m.NewBoolVar("x%d" % i) for i in range(n)]
    for a, b in E:
        m.AddBoolOr([x[a], x[b]])
    m.Minimize(sum(x))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_search_workers = 1
    s.parameters.random_seed = 1
    st = s.Solve(m)
    return int(s.ObjectiveValue()), st == cp_model.OPTIMAL


def matching_exact(n, E, time_limit=60.0):
    from ortools.sat.python import cp_model
    if not E:
        return 0, True
    m = cp_model.CpModel()
    y = [m.NewBoolVar("y%d" % i) for i in range(len(E))]
    inc = [[] for _ in range(n)]
    for i, (a, b) in enumerate(E):
        inc[a].append(y[i])
        inc[b].append(y[i])
    for l in inc:
        if len(l) > 1:
            m.AddAtMostOne(l)
    m.Maximize(sum(y))
    s = cp_model.CpSolver()
    s.parameters.max_time_in_seconds = time_limit
    s.parameters.num_search_workers = 1
    s.parameters.random_seed = 1
    st = s.Solve(m)
    return int(s.ObjectiveValue()), st == cp_model.OPTIMAL


def write_W(path, W):
    with open(path, "w") as f:
        for w in sorted(W):
            f.write(" ".join(map(str, w)) + "\n")


def read_W(path):
    with open(path) as f:
        return [tuple(int(x) for x in line.split()) for line in f if line.strip()]


# ---------------------------------------------------------------- reine Standardbibliothek

def tau_bb(n, E, kmax=40):
    """Exakte Knotenueberdeckungszahl durch Verzweigen (fuer kleine tau), ohne Loeser."""
    def cover(edges, k):
        if not edges:
            return True
        if k == 0:
            return False
        a, b = edges[0]
        for v in (a, b):
            rest = [e for e in edges if v not in e]
            if cover(rest, k - 1):
                return True
        return False
    E = list(E)
    for k in range(0, kmax + 1):
        if cover(E, k):
            return k
    return None


def matching_greedy_lb(E):
    used, m = set(), 0
    for a, b in E:
        if a not in used and b not in used:
            used |= {a, b}
            m += 1
    return m


def zpath(name):
    """Ablageort fuer neu gefundene Zeugen (Umgebungsvariable ZEUGEN_DIR, sonst zeugen/)."""
    d = os.environ.get("ZEUGEN_DIR", "zeugen")
    os.makedirs(d, exist_ok=True)
    return os.path.join(d, name)
