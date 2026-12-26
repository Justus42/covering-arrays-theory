"""Codes und Strukturtests fuer exakte OA(q^{N-2}; N-2, N, q) (MDS-Codes (N, q^{N-2}, 3)_q).

Begriffe (Bericht docs/fernziel/LEMMA_Z_LIN_STRICH_OPUS.md, §1):
  GA      gruppenaffin: nach spaltenweiser Umbenennung Nebenklasse einer Untergruppe von G^N (G abelsch, |G| = q)
  F_s     faseraffin ueber Achse s: jede Faser D cap {x_s = v} ist (in eigener Umbenennung) GA
  PF_s    parallel faseraffin ueber s: in EINER Umbenennung der Spalten != s sind alle Fasern Nebenklassen
          derselben Untergruppe
Bezugs-OAs: C(a, theta) (GDR, Nr. 402), der GDR-Code der Laenge 6, lineare Codes, C* (Nr. 305 §7.2, q = 9).
"""
import os, sys
from itertools import product, combinations
import importlib.util as _ilu

_HERE = os.path.dirname(os.path.abspath(__file__))
_spec = _ilu.spec_from_file_location('geo_st1q', os.path.join(_HERE, '..', 'lemma_z_st1q_klein', 'geo.py'))
geo = _ilu.module_from_spec(_spec); _spec.loader.exec_module(geo)   # unveraendert wiederverwendet


# ---------------------------------------------------------------- Primkoerper
def chi(x, p):
    """quadratischer Charakter in F_p (0, 1, -1)."""
    x %= p
    if x == 0:
        return 0
    return 1 if pow(x, (p - 1) // 2, p) == 1 else -1


def theta_AB(A, B, p):
    """quadratischer Orthomorphismus-Kandidat theta_[A,B]: z -> A z (z Quadrat), B z (Nichtquadrat), 0 -> 0."""
    return tuple(0 if z == 0 else (A * z % p if chi(z, p) == 1 else B * z % p) for z in range(p))


def is_perm(f, p):
    return len(set(f)) == p


def mates(th, p):
    """Menge der b in F_p mit z -> theta(z) - b z bijektiv (nicht bestimmte Richtungen des Graphen)."""
    return [b for b in range(p) if is_perm([(th[z] - b * z) % p for z in range(p)], p)]


def quad_orthos(p):
    """alle (A, B), A != B, mit theta_[A,B] Permutation und Orthomorphismus (theta - id bijektiv)."""
    out = []
    for A in range(1, p):
        for B in range(1, p):
            if A != B:
                th = theta_AB(A, B, p)
                ms = mates(th, p)
                if 0 in ms and 1 in ms:
                    out.append((A, B, th, ms))
    return out


def C_a_theta(a, th, p):
    """GDR: C(a, theta) = {(x, y, z, x + y + z, x + a y + theta(z))} in F_p^5."""
    return [(x, y, z, (x + y + z) % p, (x + a * y + th[z]) % p)
            for x in range(p) for y in range(p) for z in range(p)]


def C_lang(bs, th, p):
    """{(x_1..x_k, z, sum x + z, sum b_i x_i + theta(z))}, Laenge k + 3 (allgemeine Form, §2 Lemma R)."""
    k = len(bs)
    C = []
    for xs in product(range(p), repeat=k):
        for z in range(p):
            C.append(tuple(xs) + (z, (sum(xs) + z) % p, (sum(b * x for b, x in zip(bs, xs)) + th[z]) % p))
    return C


def lin_code(p, n):
    """linearer Code {x : sum x_i = 0, sum alpha_i x_i = 0} (geo.lin), Positivkontrolle."""
    return geo.lin(p, n)


def cstern(n):
    return geo.cstern(n)


# ---------------------------------------------------------------- exaktes OA
def is_exact_oa(C, q, N):
    """|C| = q^{N-2} und jede Projektion auf N-2 Spalten injektiv (gleichwertig Mindestabstand 3)."""
    if len(C) != q ** (N - 2) or len(set(C)) != len(C):
        return False
    for drop in combinations(range(N), 2):
        keep = [i for i in range(N) if i not in drop]
        if len({tuple(x[i] for i in keep) for x in C}) != len(C):
            return False
    return True


# ---------------------------------------------------------------- Gruppenaffinitaet
def ga_labeling(D, q, N):
    """Test GA fuer ein exaktes OA D (Laenge N >= 4) und, falls ja, eine Umbenennung.

    Rueckgabe None (nicht GA) oder (add, sig): add[g][h] Gruppentafel (Elemente 0..q-1, neutral = add-Identitaet),
    sig[i][symbol] = Gruppenelement. Vollstaendig: ist D GA, so liefert das Verfahren eine Umbenennung
    (sie ist bis auf gruppenaffine Abbildungen eindeutig, Nr. 305 Satz 4 Schritt 1, Dimension N - 2 >= 2).
    Info-Spalten 0..N-3, Pruefspalten c0 = N-2, c1 = N-1.
    """
    k = N - 2
    c0, c1 = N - 2, N - 1
    idx = {x[:k]: x for x in D}
    w = D[0]

    def word(i_vals):  # Info-Teil = w ausser den angegebenen Spalten
        y = list(w[:k])
        for i, v in i_vals:
            y[i] = v
        return idx[tuple(y)]
    # Lateinisches Quadrat auf (Spalte 0, Spalte 1) -> c0; T_u: L(w0, v) -> L(u, v)
    T = []
    for u in range(q):
        t = [None] * q
        for v in range(q):
            t[word([(1, v)])[c0]] = word([(0, u), (1, v)])[c0]
        if None in t:
            return None
        T.append(tuple(t))
    pos = {t: u for u, t in enumerate(T)}
    if len(pos) != q:
        return None
    add = [[None] * q for _ in range(q)]
    for u in range(q):
        for v in range(q):
            comp = tuple(T[u][T[v][s]] for s in range(q))
            if comp not in pos:
                return None
            add[u][v] = pos[comp]
    e = w[0]                     # T_{w0} = Identitaet
    if any(add[u][v] != add[v][u] for u in range(q) for v in range(q)):
        return None
    sc0 = {T[u][w[c0]]: u for u in range(q)}          # sigma_c0(s) = u mit T_u(w_c0) = s
    if len(sc0) != q:
        return None
    sig = [None] * N
    sig[0] = {u: u for u in range(q)}
    for i in range(1, k):
        sig[i] = {v: sc0[word([(i, v)])[c0]] for v in range(q)}
    sig[c0] = sc0
    sig[c1] = {word([(0, u)])[c1]: u for u in range(q)}
    if len(sig[c1]) != q or any(len(set(sig[i].values())) != q for i in range(N)):
        return None
    # phi_i: Koeffizient der Info-Spalte i in c1 (phi_0 = id)
    phi = [{g: g for g in range(q)}]
    for i in range(1, k):
        phi.append({sig[i][v]: sig[c1][word([(i, v)])[c1]] for v in range(q)})
    for f in phi:
        if any(f[add[g][h]] != add[f[g]][f[h]] for g in range(q) for h in range(q)):
            return None
    for x in D:
        s0 = e; s1 = e
        for i in range(k):
            g = sig[i][x[i]]
            s0 = add[s0][g]; s1 = add[s1][phi[i][g]]
        if sig[c0][x[c0]] != s0 or sig[c1][x[c1]] != s1:
            return None
    return add, sig


def is_ga(D, q, N):
    return ga_labeling(D, q, N) is not None


def fibers(D, s):
    out = {}
    for x in D:
        out.setdefault(x[s], []).append(x[:s] + x[s + 1:])
    return out


def is_F(D, q, N, s):
    """faseraffin ueber s (jede Faser GA, eigene Umbenennung)."""
    return all(is_ga(F, q, N - 1) for F in fibers(D, s).values())


def is_PF(D, q, N, s):
    """parallel faseraffin ueber s: alle Fasern Nebenklassen derselben Untergruppe in einer Umbenennung.
    Vollstaendig fuer N - 1 >= 4 (Starrheit, Fasern der Dimension N - 3 >= 2 fuer N >= 5)."""
    fb = fibers(D, s)
    keys = sorted(fb)
    lab = ga_labeling(fb[keys[0]], q, N - 1)
    if lab is None:
        return False
    add, sig = lab
    neg = [None] * q
    e = next(g for g in range(q) if all(add[g][h] == h for h in range(q)))
    for g in range(q):
        neg[g] = next(h for h in range(q) if add[g][h] == e)

    def img(F):
        return [tuple(sig[i][x[i]] for i in range(N - 1)) for x in F]

    def diffs(Y):
        b = Y[0]
        return frozenset(tuple(add[y[i]][neg[b[i]]] for i in range(N - 1)) for y in Y)
    H = diffs(img(fb[keys[0]]))
    return all(diffs(img(fb[z])) == H for z in keys[1:])


def profil(D, q, N):
    """(GA, [F_s], [PF_s]) fuer s = 0..N-1."""
    return (is_ga(D, q, N), [is_F(D, q, N, s) for s in range(N)], [is_PF(D, q, N, s) for s in range(N)])


def fmt_axes(flags):
    a = [str(i) for i, f in enumerate(flags) if f]
    return '{' + ','.join(a) + '}'
