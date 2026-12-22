#!/usr/bin/env python3
"""Kernbibliothek zur Rangroute: k-Netze der Ordnung p (p prim) als Liste von k Klassen.

Ein Netz ist eine Liste `cls` aus k Listen der Laenge p*p: cls[j][P] ist die Nummer (0..p-1) der
Geraden der Klasse j durch den Punkt P. Alle Raenge ueber F_p.

  M        Punkt-Geraden-Inzidenzmatrix, p^2 Zeilen, k*p Spalten
  W        Spaltenraum von M in F_p^(p^2), d = dim W = rang(M)
  V        Kern von M in F_p^(kp) (Relationen samt den k-1 konstanten)
  v        dim V - (k-1) = k(p-1)+1 - d  (Relationen modulo Konstanten)
"""
import itertools
import numpy as np


def is_net(cls, p):
    k = len(cls)
    for i in range(k):
        for j in range(i + 1, k):
            if len({(a, b) for a, b in zip(cls[i], cls[j])}) != p * p:
                return False
    return all(len(c) == p * p for c in cls)


def inc(cls, p):
    k = len(cls)
    M = np.zeros((p * p, k * p), dtype=np.int64)
    for j, c in enumerate(cls):
        M[np.arange(p * p), j * p + np.asarray(c)] = 1
    return M


def rref(A, p):
    """Zeilenstufenform ueber F_p. Rueckgabe (R, pivots)."""
    A = np.array(A, dtype=np.int64) % p
    r = 0
    piv = []
    rows, cols = A.shape
    for c in range(cols):
        if r == rows:
            break
        nz = np.nonzero(A[r:, c])[0]
        if nz.size == 0:
            continue
        i = r + nz[0]
        if i != r:
            A[[r, i]] = A[[i, r]]
        A[r] = (A[r] * pow(int(A[r, c]), -1, p)) % p
        f = A[:, c].copy()
        f[r] = 0
        idx = np.nonzero(f)[0]
        if idx.size:
            A[idx] = (A[idx] - np.outer(f[idx], A[r])) % p
        piv.append(c)
        r += 1
    return A[:r], piv


def rank(A, p):
    return len(rref(A, p)[1])


def kernel(A, p):
    """Basis des Rechtskerns {x : A x = 0} als Zeilen."""
    R, piv = rref(A, p)
    n = A.shape[1]
    free = [c for c in range(n) if c not in set(piv)]
    B = np.zeros((len(free), n), dtype=np.int64)
    for t, f in enumerate(free):
        B[t, f] = 1
        for r, c in enumerate(piv):
            B[t, c] = (-R[r, f]) % p
    return B


def net_rank(cls, p):
    return rank(inc(cls, p), p)


def v0(cls, p):
    return len(cls) * (p - 1) + 1 - net_rank(cls, p)


def sub(cls, T):
    return [cls[j] for j in T]


def cyclic_triples(cls, p):
    """Liste der Tripel mit Rang 3p-3 (genau die zu Z_p isotopen, Moorhouse Thm. 3.3)."""
    return [T for T in itertools.combinations(range(len(cls)), 3) if net_rank(sub(cls, T), p) == 3 * p - 3]


def is_cyclic_square(cls3, p):
    """Unabhaengiger Test: Zeilenabbildungen des lateinischen Quadrats bilden eine zyklische Gruppe."""
    a, b, c = cls3
    L = [[None] * p for _ in range(p)]
    for x, y, z in zip(a, b, c):
        L[x][y] = z
    inv = [0] * p
    for i, s in enumerate(L[0]):
        inv[s] = i
    rows = {tuple(r[inv[i]] for i in range(p)) for r in L}
    g = tuple(L[1][inv[i]] for i in range(p))
    P = set()
    h = tuple(range(p))
    for _ in range(p):
        P.add(h)
        h = tuple(g[i] for i in h)
    return rows == P and len(P) == p


def support_profile(cls, p, maxsize=None):
    """v_T fuer alle Teilmengen T (|T| >= 3). Rueckgabe dict groesse -> Zaehler der v_T."""
    k = len(cls)
    out = {}
    for s in range(3, (maxsize or k) + 1):
        cnt = {}
        for T in itertools.combinations(range(k), s):
            v = v0(sub(cls, T), p)
            cnt[v] = cnt.get(v, 0) + 1
        out[s] = dict(sorted(cnt.items()))
    return out


def sym_diag(G, p):
    """Diagonalisiert eine symmetrische Matrix ueber F_p (p ungerade) durch Kongruenz.
    Rueckgabe: Liste der Diagonaleintraege ungleich 0 (Rang = Laenge)."""
    G = np.array(G, dtype=np.int64) % p
    n = G.shape[0]
    diag = []
    active = list(range(n))
    while active:
        i = next((a for a in active if G[a, a] % p), None)
        if i is None:
            pair = next(((a, b) for a in active for b in active if a < b and G[a, b] % p), None)
            if pair is None:
                break
            a, b = pair
            # e_a -> e_a + e_b macht den Diagonaleintrag 2 G[a,b] != 0
            G[a, :] = (G[a, :] + G[b, :]) % p
            G[:, a] = (G[:, a] + G[:, b]) % p
            i = a
        d = int(G[i, i])
        diag.append(d)
        inv = pow(d, -1, p)
        active.remove(i)
        for a in active:
            f = int(G[a, i]) * inv % p
            if f:
                G[a, :] = (G[a, :] - f * G[i, :]) % p
                G[:, a] = (G[:, a] - f * G[:, i]) % p
    return diag


def is_square(x, p):
    x %= p
    return x != 0 and pow(x, (p - 1) // 2, p) == 1


def invariants(cls, p):
    """Alle Groessen aus Teil 1 des Berichts fuer ein Netz; prueft die Identitaeten und gibt ein dict zurueck.
      d            rang(M)
      v            k(p-1)+1 - d
      iso          V ist total isotrop (K K^T = 0)
      rank_MMt     rang(M M^T), Soll 2d - kp
      dimq         dim W^perp / Rad = p^2 + k - 2d
      disc_ok      Diskriminante der Form auf W^perp/Rad liegt in der Klasse von (-1)^(d-1) (k-1)
    Voraussetzung fuer die Soll-Werte: p teilt k-1 nicht."""
    k = len(cls)
    M = inc(cls, p)
    d = rank(M, p)
    K = kernel(M, p)
    iso = not np.any((K @ K.T) % p)
    rmm = rank((M @ M.T) % p, p)
    B = kernel(M.T.copy(), p)          # W^perp: y mit M^T y = 0
    diag = sym_diag((B @ B.T) % p, p)
    dimq = len(diag)
    disc = 1
    for x in diag:
        disc = disc * x % p
    want = ((-1) ** (d - 1) * (k - 1)) % p
    disc_ok = (dimq == 0 and True) or (is_square(disc, p) == is_square(want, p))
    if dimq == 0:
        disc_ok = is_square(want, p)
    return dict(k=k, d=d, v=k * (p - 1) + 1 - d, iso=iso, rank_MMt=rmm, rank_MMt_soll=2 * d - k * p,
                dimq=dimq, dimq_soll=p * p + k - 2 * d, disc_ok=disc_ok)


def ag_net(p, slopes):
    """Desarguessches Netz: Klasse 'inf' -> x, sonst y + m x."""
    pts = [(x, y) for x in range(p) for y in range(p)]
    cls = []
    for m in slopes:
        if m == 'inf':
            cls.append([x for x, y in pts])
        else:
            cls.append([(y + m * x) % p for x, y in pts])
    return cls


def bound_R(p, k):
    """Satz R (Fable, Gram-Korollar)."""
    return (p * p + k - (1 if k % p == 1 else 0)) // 2


def bound_Rplus(p, k):
    """Satz R+ : bei p^2 + k gerade und p teilt k-1 nicht ist Gleichheit nur moeglich, wenn
    (-1)^(d-1) (k-1) ein Quadrat ist (d = (p^2+k)/2); sonst gilt d <= (p^2+k)/2 - 1."""
    b = bound_R(p, k)
    if (k - 1) % p and (p * p + k) % 2 == 0:
        d = (p * p + k) // 2
        if not is_square((-1) ** (d - 1) * (k - 1), p):
            return b - 1
    return b


if __name__ == "__main__":
    for p in (5, 7, 11, 13):
        for k in range(3, p + 1):
            cls = ag_net(p, ['inf'] + list(range(k - 1)))
            assert is_net(cls, p)
            inv = invariants(cls, p)
            ok = inv['iso'] and inv['rank_MMt'] == inv['rank_MMt_soll'] and inv['dimq'] == inv['dimq_soll'] and inv['disc_ok']
            print(p, k, inv, 'R', bound_R(p, k), 'R+', bound_Rplus(p, k), 'OK' if ok and inv['d'] <= bound_Rplus(p, k) else 'FEHLER')
