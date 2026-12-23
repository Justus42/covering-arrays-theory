#!/usr/bin/env python3
"""Pruefung der Blockzerlegung gegen volle Matrizen (kleine q, n).

(1) Jeder Blockeintrag ist exakt b_i^T X b_j mit explizit aufgebauten Vektoren b.
(2) Spektrum: Eigenwerte der vollen Matrix = Vereinigung der Eigenwerte der
    normierten Bloecke (D^{-1/2} G D^{-1/2}), und die Dimensionen addieren sich
    mit Vielfachheit (Spur von X^p, p = 1,2,3) zur vollen Matrix.
Zufaellige Bahnwerte y; ganzzahlige Rechnung fuer (1).
"""
import itertools
import sys
from math import comb

import numpy as np

from sdp3_core import (Coord, all_keys, evalform, family_blocks, key_of_words, FAMILIES)


def full_matrix(n, q, fam, y):
    words = list(itertools.product(range(q), repeat=n))
    N = len(words)
    zero = tuple([0] * n)
    F = [tuple([a, b] + [0] * (n - 2)) for a in range(q) for b in range(q)]
    X = np.zeros((N, N))
    for i, u in enumerate(words):
        for j, v in enumerate(words):
            if fam == 'M':
                X[i, j] = y[key_of_words([u, v])]
            elif fam == 'M1':
                X[i, j] = y[key_of_words([zero, u, v])]
            elif fam == 'M2':
                X[i, j] = y[key_of_words([u, v])] - y[key_of_words([zero, u, v])]
            else:
                X[i, j] = sum(y[key_of_words([u, v, w])] for w in F) - y[key_of_words([u, v])]
    border = np.zeros(N)
    corner = None
    for j, v in enumerate(words):
        if fam == 'M':
            border[j] = y[('1',)]
        elif fam == 'M2':
            border[j] = y[('1',)] - y[key_of_words([zero, v])]
        elif fam == 'MF':
            border[j] = sum(y[key_of_words([v, w])] for w in F) - y[('1',)]
    if fam == 'M':
        corner = 1.0
    elif fam == 'M2':
        corner = 1 - y[('1',)]
    elif fam == 'MF':
        corner = q * q * y[('1',)] - 1
    if corner is None:
        return X
    Y = np.zeros((N + 1, N + 1))
    Y[0, 0] = corner
    Y[0, 1:] = border
    Y[1:, 0] = border
    Y[1:, 1:] = X
    return Y


def kron_all(vs):
    out = np.ones(1)
    for v in vs:
        out = np.kron(out, v)
    return out


def basis_vectors(n, q, fam, a, k, blab):
    """Explizite Vektoren b_{k,i} (i = 0..m-2k) fuer Block (B, a, k)."""
    C = Coord(q)
    free = FAMILIES[fam][3]
    nfix = n - 2 if free else n
    m = nfix - a
    r = m - 2 * k
    fv = {'B0': (C.ones, C.ones), 'B1': (C.ones, C.w1), 'B2': (C.w1, C.w1), '': ()}[blab]
    e0, f = C.e0.astype(float), C.f.astype(float)
    out = []
    for i in range(r + 1):
        vec = 0
        for S in itertools.combinations(range(r), i):
            sym = [f if c in S else e0 for c in range(r)]
            # Singulett-Paare ausmultipliziert
            for signs in itertools.product([0, 1], repeat=k):
                parts = []
                sg = 1
                for s in signs:
                    if s == 0:
                        parts += [e0, f]
                    else:
                        parts += [f, e0]
                        sg = -sg
                vs = [v.astype(float) for v in fv] + parts + sym + ([C.w0.astype(float)] * a if a else [])
                vec = vec + sg * kron_all(vs)
        out.append(vec)
    return out


def check(n, q, rng):
    keys = all_keys(n, q)
    y = {kk: rng.uniform(-1, 1) for kk in keys}
    y[()] = 1.0
    ok = True
    for fam in ('M', 'M1', 'M2', 'MF'):
        if fam == 'MF' and n < 3:
            continue
        X = full_matrix(n, q, fam, y)
        bordered = X.shape[0] == q ** n + 1
        Xin = X[1:, 1:] if bordered else X
        blocks = family_blocks(n, q, fam)
        evs_blocks = []
        tr = np.zeros(3)
        for lab, forms in blocks:
            parts = lab.split()
            blab = parts[1] if fam == 'MF' else ''
            a = int([p for p in parts if p.startswith('a=')][0][2:])
            k = int([p for p in parts if p.startswith('k=')][0][2:])
            bv = basis_vectors(n, q, fam, a, k, blab)
            G = np.array([[evalform(f, y) for f in row] for row in forms])
            has_border = G.shape[0] == len(bv) + 1
            # (1) Eintraege
            off = 1 if has_border else 0
            for i, bi in enumerate(bv):
                for j, bj in enumerate(bv):
                    ref = bi @ Xin @ bj
                    if abs(ref - G[i + off, j + off]) > 1e-8 * max(1, abs(ref)):
                        print('  Eintrag falsch', fam, lab, i, j, ref, G[i + off, j + off])
                        ok = False
                if has_border:
                    ref = X[0, 1:] @ bi
                    if abs(ref - G[0, i + 1]) > 1e-8 * max(1, abs(ref)):
                        print('  Rand falsch', fam, lab, i, ref, G[0, i + 1])
                        ok = False
            # (2) normieren, Vielfachheit = Dimension der irreduziblen Darstellung
            norms = np.array([np.sqrt(b @ b) for b in bv])
            if has_border:
                norms = np.concatenate([[1.0], norms])
            if np.any(norms == 0):
                print('  Nullvektor', fam, lab)
                ok = False
                continue
            Gn = G / np.outer(norms, norms)
            ev = np.linalg.eigvalsh(Gn)
            # Dimension der Darstellung: Rang der Bahn von b_0 unter der Gruppe = dim irrep;
            # hier ueber Zaehlung: Gesamtdimension der Komponente / Blockgroesse.
            evs_blocks.append((lab, ev, Gn))
        # Vielfachheiten bestimmen: Spurvergleich mit unbekannten Vielfachheiten mult(block).
        # Dimension irrep fuer (B, a, k): dim(std_{S_q})^{|B|} * (q-2)^a * binom(a)-Faktor * dim S_m-irrep (m-k,k)
        Ctot = 0
        for lab, ev, Gn in evs_blocks:
            parts = lab.split()
            blab = parts[1] if fam == 'MF' else ''
            a = int([p for p in parts if p.startswith('a=')][0][2:])
            k = int([p for p in parts if p.startswith('k=')][0][2:])
            nfix = n - 2 if fam == 'MF' else n
            m = nfix - a
            dimS = comb(m, k) - (comb(m, k - 1) if k >= 1 else 0)
            dimW = (q - 2) ** a * comb(nfix, a)
            dimB = {'': 1, 'B0': 1, 'B1': 2 * (q - 1), 'B2': (q - 1) ** 2}[blab]
            mult = dimS * dimW * dimB
            for p in range(3):
                tr[p] += mult * np.sum(ev ** (p + 1))
            Ctot += mult * len(ev)
        evf = np.linalg.eigvalsh(X)
        trf = np.array([np.sum(evf ** (p + 1)) for p in range(3)])
        dims_ok = Ctot == X.shape[0]
        tr_ok = np.allclose(tr, trf, rtol=1e-9, atol=1e-8)
        allev = np.concatenate([ev for _, ev, _ in evs_blocks])
        cover = all(np.min(np.abs(allev - e)) < 1e-7 * max(1, abs(e)) for e in evf)
        print('  (q,n)=(%d,%d) %-3s Bloecke %2d  dim %d/%d  Spuren %s  Spektrum %s' % (
            q, n, fam, len(blocks), Ctot, X.shape[0], tr_ok, cover))
        ok = ok and dims_ok and tr_ok and cover
    return ok


if __name__ == '__main__':
    rng = np.random.default_rng(1)
    cases = [(2, 3), (2, 4), (2, 5), (3, 3), (3, 4), (3, 5), (4, 3), (4, 4), (5, 3)]
    allok = True
    for q, n in cases:
        allok &= check(n, q, rng)
    print('test_blocks:', 'OK' if allok else 'FEHLER')
    sys.exit(0 if allok else 1)
