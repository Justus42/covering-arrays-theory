#!/usr/bin/env python3
"""Unabhaengige Gegenrechnung des Eingangs (eigener Code, nur numpy).

1. Paarbahnen: Bahnen der Paare {id, y} unter AGL(1,11) auf den Stellen und
   Vertauschung (y -> y^-1), Werte projektiv modulo Konstanten. Nummerierung nach
   lexikographisch kleinstem Vertreter (Diagonale = 0). Zaehlt Bahnen,
   orthogonale, nichtorthogonale, solche mit Zentrum.
2. Fuer ausgewaehlte Anker k: Zahl der zulaessigen Spalten und kleinste
   Poolgroesse (Zahl verschiedener Bildpunkte in W/L) ueber alle 550 Zeilen.
3. Familie U ⊇ O(c) fuer Anker 3: Zahl der Raeume, in denen jede der 550 Zeilen
   eine zulaessige Spalte hat (direkte Deckung), Vergleich mit rang7 kontrolle.
"""
import itertools, sys
import numpy as np

P = 11
INV = [0] + [pow(a, P - 2, P) for a in range(1, P)]


def norm(v):
    c = v[0]
    w = [(x - c) % P for x in v]
    j = next((i for i in range(P) if w[i]), None)
    if j is None:
        return tuple(w)
    f = INV[w[j]]
    return tuple(x * f % P for x in w)


def orbits():
    perms = [(0, 1) + p for p in itertools.permutations(range(2, P))]
    oid = {}
    reps = []
    for y in perms:  # lexikographisch aufsteigend
        if y in oid:
            continue
        k = len(reps)
        reps.append(y)
        stack = [y]
        oid[y] = k
        while stack:
            z = stack.pop()
            zi = [0] * P
            for i, v in enumerate(z):
                zi[v] = i
            for g in (z, tuple(zi)):
                for s in range(1, P):
                    for t in range(P):
                        u = norm([g[(s * i + t) % P] for i in range(P)])
                        if u not in oid:
                            oid[u] = k
                            stack.append(u)
    return oid, reps


def dot(a, b):
    return sum(x * y for x, y in zip(a, b)) % P


def centre(b):
    cs = [c for c in range(P) if all((b[(c + i) % P] + b[(c - i) % P] - 2 * b[c]) % P == 0 for i in range(1, 6))]
    return cs[0] if cs else -1


def pair_orbit(oid, u, v):
    # relative Permutation r = v o u^-1, normiert
    r = [0] * P
    for i in range(P):
        r[u[i]] = v[i]
    return oid[norm(r)]


def decompositions(w):
    out = []
    x = [0] * P

    def rec(pos, ux, uy):
        if pos == P:
            y = tuple((w[i] - x[i]) % P for i in range(P))
            if tuple(x) < y:
                out.append((tuple(x), y))
            return
        for v in range(P):
            if ux >> v & 1:
                continue
            yv = (w[pos] - v) % P
            if uy >> yv & 1:
                continue
            x[pos] = v
            rec(pos + 1, ux | 1 << v, uy | 1 << yv)
    rec(1, 1, 1)
    return out


DPAIRS = [(i, j) for i in range(P) for j in range(i)]


def rowsig(x, y):
    # Zeile (D = {i, j}, d = |(x - y)(D)|)
    res = []
    for i, j in DPAIRS:
        v = (x[i] - x[j] - y[i] + y[j]) % P
        res.append(min(v, P - v))
    return res


def rank_mod(rows):
    A = [list(r) for r in rows]
    r = 0
    m = len(A[0]) if A else 0
    for c in range(m):
        p = next((i for i in range(r, len(A)) if A[i][c] % P), None)
        if p is None:
            continue
        A[r], A[p] = A[p], A[r]
        f = INV[A[r][c] % P]
        A[r] = [v * f % P for v in A[r]]
        for i in range(len(A)):
            if i != r and A[i][c] % P:
                g = A[i][c]
                A[i] = [(vi - g * vr) % P for vi, vr in zip(A[i], A[r])]
        r += 1
    return r, A


def anchor_data(oid, orth, k, a, b):
    """Zulaessige Spalten je t: Liste (x, y, Zeilenwerte) und Ankerzeilenwerte."""
    ok = lambda l: l == 0 or orth[l] or l >= k
    data = {}
    for t in range(1, P):
        w = tuple((a[i] + t * b[i]) % P for i in range(P))
        cols, arow = [], None
        for x, y in decompositions(w):
            if {norm(x), norm(y)} == {norm(a), norm(b)}:
                arow = rowsig(x, y)
                continue
            if all(ok(pair_orbit(oid, *pq)) for pq in ((a, x), (a, y), (b, x), (b, y), (x, y))):
                cols.append((x, y, rowsig(x, y)))
        assert arow is not None
        data[t] = (cols, arow)
    return data


def quotient_basis(a, b):
    """Lineare Abbildung W -> W/<a,b> ~ F^7 als Matrix ueber Koordinaten x1..x10 (x0 = 0)."""
    # Basis von W (x0 = 0, Summe 0): e_i - e_10 fuer i = 1..9 ; Koordinaten x1..x9
    # Projektion: Komplement zu <a,b> per Zeilenreduktion
    L = [[(a[i] - a[0]) % P for i in range(1, 10)], [(b[i] - b[0]) % P for i in range(1, 10)]]
    r, R = rank_mod(L)
    assert r == 2
    piv = [next(c for c in range(9) if R[i][c]) for i in range(2)]
    keep = [c for c in range(9) if c not in piv]

    def phi(x):
        v = [(x[i] - x[0]) % P for i in range(1, 10)]
        for i in range(2):
            g = v[piv[i]]
            v = [(vi - g * ri) % P for vi, ri in zip(v, R[i])]
        return [v[c] for c in keep]
    return phi


def pkey(v):
    j = next((i for i in range(len(v)) if v[i] % P), None)
    if j is None:
        return None
    f = INV[v[j] % P]
    return tuple(x * f % P for x in v)


def main():
    oid, reps = orbits()
    ident = tuple(range(P))
    orth = [k > 0 and dot(ident, reps[k]) == 0 for k in range(len(reps))]
    cen = [centre(r) for r in reps]
    n = len(reps) - 1
    no = [k for k in range(1, len(reps)) if not orth[k]]
    print(f"Paarbahnen {n} orthogonal {sum(orth)} nichtorthogonal {len(no)} "
          f"nichtorth_mit_Zentrum {sum(1 for k in no if cen[k] >= 0)} orth_mit_Zentrum {sum(1 for k in range(1, len(reps)) if orth[k] and cen[k] >= 0)}")
    for k in (1, 3, 1810):
        print(f"Bahn {k} Vertreter {''.join('0123456789A'[v] for v in reps[k])} Zentrum {cen[k]}")
    a = ident
    for k in map(int, sys.argv[1:]):
        b = reps[k]
        phi = quotient_basis(a, b)
        data = anchor_data(oid, orth, k, a, b)
        ncol = sum(len(data[t][0]) for t in data)
        mp = 10 ** 9
        for t, (cols, arow) in data.items():
            for j in range(55):
                pts = {pkey(phi(x)) for x, y, rs in cols if rs[j] == arow[j]}
                mp = min(mp, len(pts))
        print(f"Anker {k} b {''.join('0123456789A'[v] for v in b)} Zentrum {cen[k]} zulaessige_Spalten {ncol} minpool {mp}")
    # Familie U ⊇ O(3) fuer Anker 3
    k = 3
    b = reps[k]
    c = cen[k]
    data = anchor_data(oid, orth, k, a, b)
    # O(c)^perp in W: gerade Formen um c, Basis h_i = e_{c+i} + e_{c-i} - 2 e_c (i = 1..4; h_5 abhaengig mod Konstanten)
    H = []
    for i in range(1, 6):
        h = [0] * P
        h[(c + i) % P] += 1
        h[(c - i) % P] += 1
        h[c] -= 2
        H.append([v % P for v in h])
    # x in W liegt in U  <=>  x orthogonal zu U^perp; U ⊇ O(c) <=> U^perp ⊆ O(c)^perp = <H>
    # sum h_i = Einsvektor (modulo Konstanten 0); h_1..h_4 bleiben modulo Konstanten unabhaengig
    E = H[:4]
    assert rank_mod(E + [[1] * P])[0] == 5 and rank_mod(H + [[1] * P])[0] == 5
    # alle 2-dim Unterraeume von F^4 (RREF), als Paare (u, v)
    def vecs():
        for tup in itertools.product(range(P), repeat=4):
            j = next((i for i in range(4) if tup[i]), None)
            if j is not None and tup[j] == 1:
                yield j, tup
    V4 = list(vecs())
    subs = []
    for lu, u in V4:
        for lv, v in V4:
            if lv > lu and u[lv] == 0:
                subs.append((u, v))
    print(f"Familie U ⊇ O({c}): Raeume {len(subs)}")
    # Normalen g = sum u_q E_q als 11-Vektoren; Spalte x in U <=> g.x = 0 fuer beide Normalen
    N = np.array([[sum(u[q] * E[q][p] for q in range(4)) % P for p in range(P)] for uv in subs for u in uv], dtype=np.int64)
    N = N.reshape(len(subs), 2, P)
    covered = np.ones(len(subs), dtype=bool)
    for t, (cols, arow) in data.items():
        X = np.array([x for x, y, rs in cols], dtype=np.int64)          # (m, 11)
        INC = np.array([[1 if rs[j] == arow[j] else 0 for j in range(55)] for x, y, rs in cols], dtype=np.float32)
        for s0 in range(0, len(subs), 500):                             # blockweise (Speicher)
            Nb = N[s0:s0 + 500]
            inU = ((Nb[:, 0, :] @ X.T) % P == 0) & ((Nb[:, 1, :] @ X.T) % P == 0)   # (S, m)
            cov = inU.astype(np.float32) @ INC                          # (S, 55)
            covered[s0:s0 + 500] &= (cov > 0).all(axis=1)
    print(f"Familie U ⊇ O({c}): direkt deckend {int(covered.sum())}")


if __name__ == '__main__':
    main()
