"""Gemeinsame Bausteine der Gegenlese Fenster (E), Opus.
Eigener Code; Astras check.py wird nicht benutzt.
- lineare Algebra modulo einer Primzahl q
- Spaltenfamilien in F_q^5 und die W-Familie U ∪ E
- Lift T = {x in F_q^q : Lambda x in W} als boolesches Feld
- Fermat-Schichten p = 5 (F_4) und p = 8 (F_7) aus #867 als Nicht-Lift-Beispiele
"""
import itertools
import numpy as np


# ---------- lineare Algebra mod q ----------
def rank_mod(rows, q):
    A = [list(map(int, r)) for r in rows]
    if not A:
        return 0
    m, n = len(A), len(A[0])
    r = 0
    for c in range(n):
        piv = next((i for i in range(r, m) if A[i][c] % q), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], q - 2, q)
        A[r] = [(x * inv) % q for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] % q:
                f = A[i][c]
                A[i] = [(a - f * b) % q for a, b in zip(A[i], A[r])]
        r += 1
        if r == m:
            break
    return r


def annihilator(vecs, q, dim=5):
    """Zeilen y (Basis) mit y.v = 0 fuer alle v in vecs (Kern einer Projektion)."""
    rows = [list(map(int, v)) for v in vecs]
    # Nullraum von rows (als Matrix len(vecs) x dim)
    A = [r[:] for r in rows]
    m = len(A)
    pivcols, r = [], 0
    for c in range(dim):
        piv = next((i for i in range(r, m) if A[i][c] % q), None)
        if piv is None:
            continue
        A[r], A[piv] = A[piv], A[r]
        inv = pow(A[r][c], q - 2, q)
        A[r] = [(x * inv) % q for x in A[r]]
        for i in range(m):
            if i != r and A[i][c] % q:
                f = A[i][c]
                A[i] = [(a - f * b) % q for a, b in zip(A[i], A[r])]
        pivcols.append(c)
        r += 1
    free = [c for c in range(dim) if c not in pivcols]
    basis = []
    for fc in free:
        y = [0] * dim
        y[fc] = 1
        for i, pc in enumerate(pivcols):
            y[pc] = (-A[i][fc]) % q
        basis.append(y)
    P = np.array(basis, dtype=np.int64)
    for v in vecs:
        assert not (P @ np.array(v, dtype=np.int64) % q).any()
    return P


def code(Z, q):
    """Vektoren (Zeilen von Z) -> ganze Zahlen."""
    Z = np.asarray(Z, dtype=np.int64) % q
    w = q ** np.arange(Z.shape[1] - 1, -1, -1, dtype=np.int64)
    return Z @ w


def H_values(cols, q):
    """H_s = groesste Zahl von Spalten in einem linearen Unterraum der Dimension s (s = 1..4)."""
    n = len(cols)
    H = {}
    for s in range(1, 5):
        best = 0
        for S in itertools.combinations(range(n), s):
            if rank_mod([cols[i] for i in S], q) != s:
                continue
            P = annihilator([cols[i] for i in S], q)
            cnt = sum(1 for v in cols if not (P @ np.array(v) % q).any())
            best = max(best, cnt)
        H[s] = best
    return H


# ---------- Spalten und W ----------
def normkurve(q):
    return [[1, t, t * t % q, t ** 3 % q, t ** 4 % q] for t in range(q)]


def hyperebene_plus_eins(q):
    """q-1 Spalten in der Hyperebene x4 = 0 (Normkurve Grad 3 dort), eine ausserhalb: H_4 = q-1."""
    cols = [[1, t, t * t % q, t ** 3 % q, 0] for t in range(q - 1)]
    cols.append([1, q - 1, 1, (q - 1) ** 3 % q, 1])
    return cols


def dreierraum_plus_zwei(q):
    """q-2 Spalten im Dreierraum x3 = x4 = 0, zwei ausserhalb: H_3 = q-2."""
    cols = [[1, t, t * t % q, 0, 0] for t in range(q - 2)]
    cols.append([1, q - 2, (q - 2) ** 2 % q, 1, 0])
    cols.append([1, q - 1, 1, 0, 1])
    return cols


def W_familie(q, E):
    """W = U ∪ E mit U = {x0 = x1 = 0}, E in {x0 = 0} ohne U.
    Fuer Spalten mit x0 = 1 und paarweise verschiedenem x1 ist W blockierend
    (U transversal zu jedem <v_i,v_j>) und geradeneinfach (x0 = 0 trifft jede Gerade <v_i> einmal)."""
    U = [(0, 0, a, b, c) for a in range(q) for b in range(q) for c in range(q)]
    for e in E:
        assert e[0] % q == 0 and e[1] % q != 0
    return np.array(U + [tuple(x % q for x in e) for e in E], dtype=np.int64)


def E_astra(q):
    return [(0, t, t, t, t) for t in range(1, q)]


def E_zufall(q, d, rng):
    pts = set()
    while len(pts) < d:
        e = (0, int(rng.integers(1, q)), *map(int, rng.integers(0, q, 3)))
        pts.add(e)
    return sorted(pts)


# ---------- Lift ----------
def lift(cols, W, q):
    """T als boolesches Feld der Form (q,)*q."""
    n = len(cols)
    assert n == q
    Lam = np.array(cols, dtype=np.int64).T  # 5 x q
    shape = (q,) * q
    syn = np.zeros(shape, dtype=np.int64)
    base = q ** np.arange(4, -1, -1, dtype=np.int64)
    comp = [np.zeros(shape, dtype=np.int64) for _ in range(5)]
    for ax in range(q):
        sh = [1] * q
        sh[ax] = q
        vals = np.arange(q, dtype=np.int64).reshape(sh)
        for c in range(5):
            comp[c] = comp[c] + vals * Lam[c, ax]
    for c in range(5):
        syn = syn + (comp[c] % q) * base[c]
    Wc = np.unique(code(W, q))
    return np.isin(syn, Wc)


# ---------- Fermat-Schichten (#867) ----------
F4_MUL = [[0, 0, 0, 0], [0, 1, 2, 3], [0, 2, 3, 1], [0, 3, 1, 2]]


def fermat(n):
    """p = n+1 Achsen (endlich 0..n-1, unendlich n), Symbole 0..n-1 und Stern n.
    Beitrag endliche Achse i: t -> (t, i t), Stern -> (0,1); Achse unendlich: t -> (0,t), Stern -> (1,0).
    T = {x : Summe der Beitraege = 0}.  n = 4 (F_4) oder n prim."""
    p = n + 1
    if n == 4:
        mul = lambda a, b: F4_MUL[a][b]
        add = lambda a, b: a ^ b
    else:
        mul = lambda a, b: (a * b) % n
        add = lambda a, b: (a + b) % n
    contrib = []
    for i in range(n):
        contrib.append([(t, mul(i, t)) for t in range(n)] + [(0, 1)])
    contrib.append([(0, t) for t in range(n)] + [(1, 0)])
    shape = (p,) * p
    A = np.zeros(shape, dtype=np.int64)
    B = np.zeros(shape, dtype=np.int64)
    for ax in range(p):
        sh = [1] * p
        sh[ax] = p
        ca = np.array([c[0] for c in contrib[ax]], dtype=np.int64).reshape(sh)
        cb = np.array([c[1] for c in contrib[ax]], dtype=np.int64).reshape(sh)
        if n == 4:
            A = A ^ ca
            B = B ^ cb
        else:
            A = (A + ca) % n
            B = (B + cb) % n
    return (A == 0) & (B == 0)
