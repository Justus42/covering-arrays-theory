"""Lineare Algebra ueber F_p (p prim), Lifts T = {x : Lambda x in W}. Eigener Code der Gegenlese."""
from itertools import combinations, product


def rang(vecs, p):
    rows = [list(v) for v in vecs]
    r = 0
    ncol = len(rows[0]) if rows else 0
    for c in range(ncol):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        r += 1
    return r


def annullator(vecs, p, dim):
    """Basis aller Funktionale a mit a.v = 0 fuer alle v in vecs."""
    rows = [list(v) for v in vecs]
    pivots = []
    r = 0
    for c in range(dim):
        piv = next((i for i in range(r, len(rows)) if rows[i][c] % p), None)
        if piv is None:
            continue
        rows[r], rows[piv] = rows[piv], rows[r]
        inv = pow(rows[r][c], -1, p)
        rows[r] = [x * inv % p for x in rows[r]]
        for i in range(len(rows)):
            if i != r and rows[i][c] % p:
                f = rows[i][c]
                rows[i] = [(a - f * b) % p for a, b in zip(rows[i], rows[r])]
        pivots.append(c)
        r += 1
    frei = [c for c in range(dim) if c not in pivots]
    basis = []
    for f in frei:
        a = [0] * dim
        a[f] = 1
        for i, c in enumerate(pivots):
            a[c] = (-rows[i][f]) % p
        basis.append(tuple(a))
    return basis


def schluessel(ann, w, p):
    return tuple(sum(a * x for a, x in zip(f, w)) % p for f in ann)


def add(x, y, p, t=1):
    return tuple((a + t * b) % p for a, b in zip(x, y))


def ueberschuss(cols, W, p, i, j):
    """e_ij als dict Klasse -> |W cap Klasse| - 1 (nur ueber getroffene Klassen)."""
    dim = len(cols[0])
    ann = annullator([cols[i], cols[j]], p, dim)
    cnt = {}
    for w in W:
        k = schluessel(ann, w, p)
        cnt[k] = cnt.get(k, 0) + 1
    return ann, cnt


def h2(cols, p):
    best = 0
    for i, j in combinations(range(len(cols)), 2):
        ann = annullator([cols[i], cols[j]], p, len(cols[0]))
        n = sum(all(sum(a * x for a, x in zip(f, c)) % p == 0 for f in ann) for c in cols)
        best = max(best, n)
    return best


def pruef_schicht(cols, W, p):
    """Blockierung (alle Klassen aller Paarebenen getroffen), Geradeneinfachheit,
    Summe der Ueberschuesse. Rueckgabe: dict (i,j) -> (ann, cnt), delta."""
    dim = len(cols[0])
    r = rang(cols, p)
    assert r == dim, "Rang"
    delta = len(W) - p ** (dim - 2)
    Wset = set(W)
    # Geradeneinfach: keine zwei W-Punkte auf einer Geraden z + <v_i>
    for c in cols:
        for w in W:
            for t in range(1, p):
                assert add(w, c, p, t) not in Wset, "Abstand 1"
    fasern = {}
    for i, j in combinations(range(len(cols)), 2):
        assert rang([cols[i], cols[j]], p) == 2, "parallele Spalten"
        ann, cnt = ueberschuss(cols, W, p, i, j)
        assert len(cnt) == p ** (dim - 2), "Blockierung"
        assert sum(v - 1 for v in cnt.values()) == delta
        assert max(cnt.values()) <= p
        fasern[i, j] = (ann, cnt)
    return fasern, delta


def p2_lift(fasern):
    """P2 / p^{p-r} = (1/2) sum_ij sum_z e(e+1)."""
    s = sum(v * (v - 1) for _, cnt in fasern.values() for v in cnt.values())
    assert s % 2 == 0
    return s // 2


def lift_woerter(cols, W, p):
    """Volle Aufzaehlung von T in [p]^p (nur fuer kleine p)."""
    Wset = set(W)
    dim = len(cols[0])
    T = []
    for x in product(range(p), repeat=len(cols)):
        s = [0] * dim
        for xi, c in zip(x, cols):
            if xi:
                for k in range(dim):
                    s[k] = (s[k] + xi * c[k]) % p
        if tuple(s) in Wset:
            T.append(x)
    return T


def direkt_p2_block(T, n, p):
    """Direkt auf T: Mindestabstand >= 2, Blockierung jeder 2-Flaeche, P2."""
    Tset = set(T)
    assert len(Tset) == len(T)
    for x in T:  # Abstand 1
        for a in range(n):
            for s in range(p):
                if s != x[a]:
                    assert x[:a] + (s,) + x[a + 1:] not in Tset
    p2 = 0
    for a, b in combinations(range(n), 2):
        gruppen = {}
        for x in T:
            key = x[:a] + x[a + 1:b] + x[b + 1:]
            gruppen[key] = gruppen.get(key, 0) + 1
        assert len(gruppen) == p ** (n - 2), "Blockierung direkt"
        p2 += sum(m * (m - 1) // 2 for m in gruppen.values())
    return p2
