"""Volldimensionale Geometrie [q]^n: Woerter, Flaechen, exakte OAs (Bezugs-OAs), Phantom aus Nr. 288 (d).

Woerter sind Indizes w = sum_i x_i q^i. Eine Flaeche F_I(x) (I = {i, j}) ist die Menge der Woerter,
die ausserhalb von I mit x uebereinstimmen; Schluessel (I, x mit x_i = x_j = 0).
Bezugs-OAs:
  lin(q, n)   : {x : sum x_i = 0, sum alpha_i x_i = 0} ueber GF(q), alpha_i paarweise verschieden (gruppenaffin)
  cstern(n)   : C* aus Nr. 305 §7.2 fuer q = 9 = 3^2 (nicht gruppenaffin), Symbole (e0, e1) -> e0 + 3 e1
"""
from itertools import combinations, product
import sys, os

import importlib.util as _ilu
_spec = _ilu.spec_from_file_location('gf_st4', os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'lemma_z_st4', 'gf.py'))
_gf = _ilu.module_from_spec(_spec); _spec.loader.exec_module(_gf)
field = _gf.field  # GF(q)-Tabellen aus lemma_z_st4/gf.py, unveraendert


def dec(w, q, n):
    x = []
    for _ in range(n):
        x.append(w % q); w //= q
    return tuple(x)


def enc(x, q):
    w = 0
    for i in reversed(range(len(x))):
        w = w * q + x[i]
    return w


def pairs(n):
    return list(combinations(range(n), 2))


def face_key(x, I):
    i, j = I
    y = list(x); y[i] = 0; y[j] = 0
    return (I, tuple(y))


def faces_of(x, n):
    return [face_key(x, I) for I in pairs(n)]


def face_members(key, q):
    (i, j), y = key
    out = []
    for a in range(q):
        for b in range(q):
            z = list(y); z[i] = a; z[j] = b
            out.append(tuple(z))
    return out


def all_faces(q, n):
    for I in pairs(n):
        rest = [k for k in range(n) if k not in I]
        for vals in product(range(q), repeat=n - 2):
            y = [0] * n
            for k, v in zip(rest, vals):
                y[k] = v
            yield (I, tuple(y))


def dist(x, y):
    return sum(a != b for a, b in zip(x, y))


def is_exact_oa(C, q, n):
    cnt = {}
    for x in C:
        for f in faces_of(x, n):
            cnt[f] = cnt.get(f, 0) + 1
    return len(C) == q ** (n - 2) and len(cnt) == len(C) * len(pairs(n)) and all(v == 1 for v in cnt.values())


def face_counts(T, n):
    cnt = {}
    for x in T:
        for f in faces_of(x, n):
            cnt[f] = cnt.get(f, 0) + 1
    return cnt


def is_layer(T, q, n):
    cnt = face_counts(T, n)
    return len(cnt) == len(pairs(n)) * q ** (n - 2)


def lin(q, n):
    A, M, neg, inv = field(q)
    assert n <= q + 1
    alpha = list(range(n))  # Elemente 0..n-1 von GF(q), paarweise verschieden
    C = []
    # x_0 + x_1 = -s0, alpha_0 x_0 + alpha_1 x_1 = -s1 (alpha_0 = 0, alpha_1 = 1)
    for rest in product(range(q), repeat=n - 2):
        s0 = 0; s1 = 0
        for k, v in enumerate(rest, start=2):
            s0 = A[s0][v]; s1 = A[s1][M[alpha[k]][v]]
        x1 = neg[s1]                  # da alpha_0 = 0, alpha_1 = 1
        x0 = A[neg[s0]][neg[x1]]
        C.append((x0, x1) + tuple(rest))
    return C


# --- C* (Nr. 305 §7.2), q = 9 = 3^2, G = F_3^2 -------------------------------------------------
def _v(e):
    return (e % 3, e // 3)


def _e(v):
    return (v[0] % 3) + 3 * (v[1] % 3)


def _mulvm(u, m):  # Zeilenvektor u (2) mal 2x2-Matrix m
    return ((u[0] * m[0][0] + u[1] * m[1][0]) % 3, (u[0] * m[0][1] + u[1] * m[1][1]) % 3)


def _dot(u, x):
    return (u[0] * x[0] + u[1] * x[1]) % 3


M0 = ((0, 1), (2, 0))   # alpha = 2 Nichtquadrat mod 3, Diskriminante 2
M1 = ((0, 1), (1, 1))   # (alpha - 1)/4 = 1 mod 3; char. Polynom t^2 - t - 1, Diskriminante 5 = 2
U9 = [(0, 0), (0, 1), (1, 0), (1, 1), (2, 0), (0, 2), (2, 2), (1, 2), (2, 1)]


def cstern(n):
    """C* der Laenge n (5 <= n <= 9): Koordinate 0 = (a1, a2), Koordinaten 1..n-1 = x_i in F_3^2."""
    assert 5 <= n <= 9
    u = U9[:n - 1]
    C = []
    for xs in product(range(9), repeat=n - 2):
        xv = [_v(e) for e in xs]
        last = (-sum(v[0] for v in xv) % 3, -sum(v[1] for v in xv) % 3)
        xv.append(last)
        a1 = sum(_dot(u[i], xv[i]) for i in range(n - 1)) % 3
        Mm = M0 if a1 == 0 else M1
        a2 = sum(_dot(_mulvm(u[i], Mm), xv[i]) for i in range(n - 1)) % 3
        C.append((_e((a1, a2)),) + tuple(_e(v) for v in xv))
    return C


def phantom288(r=3):
    """Viererschnitt-Phantom aus Nr. 288 (d), q = 3r: q^2 + 1 Woerter in [q]^4, Phantom = Nullwort
    nach Umbenennung (ghost (0,0,1,0) im Original; hier so verschoben, dass das Phantom 0 ist)."""
    q = 3 * r

    def encp(i, b):
        return i * r + b
    rows = []
    for i in range(3):
        for j in range(3):
            for b in range(r):
                for c in range(r):
                    C = (i + j) % 3; D = (i + 2 * j) % 3
                    shift = 1 if (C == 0 and D == 1) else 0
                    rows.append([encp(i, b), encp(j, c), encp(C, (b + c + shift) % r), encp(D, (b + 2 * c) % r)])
    # Nachbau der Vertauschung (Anhang B von R3_TQ_PHANTOM_VIERER_DOT.md, dort im js-Pruefer)
    d0, d1 = encp(0, 0), encp(1, 0)
    cells = []
    for k, row in enumerate(rows):
        i, b = divmod(row[0], r); j, c = divmod(row[1], r)
        if b == 0 and c == 0 and (i + 2 * j) % 3 in (0, 1):
            cells.append(k)
    for k in cells:
        rows[k][3] = d1 if rows[k][3] == d0 else (d0 if rows[k][3] == d1 else rows[k][3])
    c0, c1 = encp(0, 0), encp(0, 1)
    tgt = [k for k, row in enumerate(rows) if row[0] == 0 and row[1] == 0 and row[2] == c0 and row[3] == d1]
    assert len(tgt) == 1
    k = tgt[0]
    rows[k] = [0, 0, c0, d0]
    rows.append([0, 0, c1, d1])
    S = [tuple(x) for x in rows]
    ghost = (0, 0, c1, d0)
    # verschiebe Spalte 2 so, dass das Phantom das Nullwort ist (Symbolpermutation c1 <-> 0 in Spalte 2)
    def sw(v, a, b):
        return b if v == a else (a if v == b else v)
    S = [(x[0], x[1], sw(x[2], c1, 0), sw(x[3], d0, 0)) for x in S]
    ghost = (ghost[0], ghost[1], sw(ghost[2], c1, 0), sw(ghost[3], d0, 0))
    assert ghost == (0, 0, 0, 0)
    return q, S


def is_pure_phantom(S, q, n, m=1):
    """|S cap F| = 1 + m [0 in F] fuer jede Flaeche, 0 nicht in S."""
    zero = (0,) * n
    if zero in S or len(set(S)) != len(S):
        return False
    cnt = face_counts(S, n)
    for f in all_faces(q, n):
        want = 1 + (m if f[1] == zero else 0)
        if cnt.get(f, 0) != want:
            return False
    return True


if __name__ == "__main__":
    for q, n in ((4, 4), (5, 5), (7, 5), (8, 5), (9, 5), (9, 6)):
        print(f"lin({q},{n}) exaktes OA: {is_exact_oa(lin(q, n), q, n)}")
    for n in (5, 6):
        print(f"cstern({n}) exaktes OA: {is_exact_oa(cstern(n), 9, n)}")
    q, S = phantom288(3)
    print(f"Phantom Nr. 288 (d), q = {q}: |S| = {len(S)}, reines 1-Phantom: {is_pure_phantom(S, q, 4)}")
