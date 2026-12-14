#!/usr/bin/env python3
"""Quotientenmodell (Bericht §1): psi: F_q^r -> F_q^c, psi(e_i) = u_i.

Fuer C ⊆ F_q^c ist S(C) = {y in L : psi(y) in C}.  S(C) trifft genau dann
jede 2-Flaeche, wenn C jede Gerade von F_q^c mit einer Richtung u_i - u_j
trifft.  B(a) ⊆ S(C) wird auf die Homothetie psi(a) - delta P abgebildet
(delta = Summe von a, P = {u_1..u_r}).

Dieses Modul rechnet nur in F_q^c (hier c = 2) und hebt nach L.
"""
from itertools import combinations, product

from koerper import Koerper


def richtungen(K, P):
    """Menge der normierten Richtungen u_i - u_j, mit Vielfachheit je Typ."""
    out = {}
    for i, j in combinations(range(len(P)), 2):
        d = K.vsub(P[i], P[j])
        assert any(d), "Punkte von P muessen verschieden sein"
        lead = next(c for c in d if c)
        d = K.skal(K.inv[lead], d)
        out.setdefault(d, []).append((i, j))
    return out


def blockiert(K, P, C):
    """Trifft C jede Gerade mit Richtung in D(P)?  Liefert (ok, Liste der
    Trefferzahl-Histogramme je Richtung)."""
    q = K.q
    C = set(C)
    c = len(P[0])
    ok = True
    hist = {}
    for d in richtungen(K, P):
        gesehen = set()
        h = {}
        for x in product(range(q), repeat=c):
            if x in gesehen:
                continue
            g = [K.vadd(x, K.skal(t, d)) for t in range(q)]
            gesehen.update(g)
            n = sum(1 for y in g if y in C)
            h[n] = h.get(n, 0) + 1
            if n == 0:
                ok = False
        hist[d] = dict(sorted(h.items()))
    return ok, hist


def homothetien(K, P, C):
    """Alle (z, delta) mit z - delta P ⊆ C, als Mengen (ohne Doppelte)."""
    q = K.q
    C = set(C)
    out = {}
    for c0 in C:
        for d in range(1, q):
            # c0 = z - d u_1  =>  z = c0 + d u_1
            z = K.vadd(c0, K.skal(d, P[0]))
            H = frozenset(K.vsub(z, K.skal(d, u)) for u in P)
            if len(H) == len(P) and H <= C:
                out[H] = (z, d)
    return out


def hebe(K, P, C):
    """S(C) = {y in L : sum y_i u_i in C} als Liste von r-Tupeln."""
    q, r = K.q, len(P)
    C = set(C)
    c = len(P[0])
    S = []
    for y in product(range(q), repeat=r - 1):
        last = K.neg[K.summe(y)]
        yy = y + (last,)
        v = tuple([0] * c)
        for yi, u in zip(yy, P):
            v = K.vadd(v, K.skal(yi, u))
        if v in C:
            S.append(yy)
    return S


def mult_modell(K, P, n=None):
    """C = {0} ∪ Delta * P, Delta = Untergruppe vom Index n = r - 1."""
    q, r = K.q, len(P)
    n = n or r - 1
    assert (q - 1) % n == 0
    delta = [K.pot[i] for i in range(0, q - 1, n)]
    C = {tuple([0] * len(P[0]))}
    for d in delta:
        for u in P:
            C.add(K.skal(d, u))
    return C, delta


def perfekt_mult(K, P):
    """Bedingung (M) aus dem Bericht: fuer i != j liegen die Werte
    lambda_ij(u_k) = det(u_k, u_i - u_j), k != j, in paarweise verschiedenen
    Nebenklassen der Untergruppe vom Index r - 1 (und sind != 0)."""
    q, r = K.q, len(P)
    n = r - 1
    if (q - 1) % n:
        return False
    for i, j in combinations(range(r), 2):
        w = K.vsub(P[i], P[j])
        kl = set()
        for k in range(r):
            if k == j:
                continue
            v = K.det(P[k], w)
            if v == 0:
                return False
            kl.add(K.log[v] % n)
        if len(kl) != r - 1:
            return False
    return True


def suche_perfekt(q, r, anzahl=1, knoten_max=10 ** 8):
    """Tiefensuche nach P mit (M); u_1 = (1,0), u_2 = (0,1) (GL_2 wirkt
    scharf transitiv auf geordneten Basen, und je zwei Punkte von P sind
    linear unabhaengig)."""
    K = Koerper(q)
    n = r - 1
    assert (q - 1) % n == 0
    P = [(1, 0), (0, 1)]
    out = []
    zaehler = [0]
    alle = [(a, b) for a in range(q) for b in range(q) if (a, b) != (0, 0)]

    def teil_ok():
        m = len(P)
        for i, j in combinations(range(m), 2):
            w = K.vsub(P[i], P[j])
            kl = set()
            for k in range(m):
                if k == j:
                    continue
                v = K.det(P[k], w)
                if v == 0:
                    return False
                c = K.log[v] % n
                if c in kl:
                    return False
                kl.add(c)
        return True

    def rec(ab):
        if len(out) >= anzahl or zaehler[0] > knoten_max:
            return
        if len(P) == r:
            out.append(list(P))
            return
        for t in range(ab, len(alle)):
            P.append(alle[t])
            zaehler[0] += 1
            if teil_ok():
                rec(t + 1)
            P.pop()
            if len(out) >= anzahl:
                return
    rec(0)
    return K, out, zaehler[0]
