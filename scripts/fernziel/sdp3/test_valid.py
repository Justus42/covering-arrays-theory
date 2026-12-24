#!/usr/bin/env python3
"""Gueltigkeit: echte Ueberdeckungen erfuellen alle Bedingungen, Ziele ergeben |C|^p.
Negativkontrolle: eine Menge, die eine 2-Flaeche verfehlt, verletzt etwas.

Arrays: aus [q]^n gierig ausgeduennt (feste Seeds), Ueberdeckung geprueft.
Lineare Bedingungen exakt (Fraction); PSD exakt ueber LDL^T in Fraction.
"""
import itertools
import random
import sys
from fractions import Fraction

from sdp3_core import (all_keys, covers, evalform, face_linear, family_blocks,
                       moments_of_set, objectives, sa_constraints)


def exact_psd(G):
    """Exakter PSD-Test (symmetrische Fraction-Matrix) per Hauptminoren-freiem LDL^T mit Pivotierung."""
    A = [row[:] for row in G]
    n = len(A)
    idx = list(range(n))
    while idx:
        # groesstes Diagonalelement
        p = max(idx, key=lambda i: A[i][i])
        d = A[p][p]
        if d < 0:
            return False
        if d == 0:
            if any(A[p][j] != 0 for j in idx):
                return False
            idx.remove(p)
            continue
        idx.remove(p)
        for i in idx:
            if A[i][p] == 0:
                continue
            fct = A[i][p] / d
            for j in idx:
                A[i][j] -= fct * A[p][j]
    return True


def greedy_cover(n, q, seed):
    rnd = random.Random(seed)
    rows = list(itertools.product(range(q), repeat=n))
    rnd.shuffle(rows)
    S = list(rows)
    for r in rows:
        S.remove(r)
        if not covers(n, q, S):
            S.append(r)
    return S


def check_set(n, q, rows, blocks, lin, objs):
    y = moments_of_set(n, q, rows)
    y[()] = Fraction(1)
    bad = []
    for lab, forms in blocks:
        G = [[evalform(f, y) for f in row] for row in forms]
        if not exact_psd(G):
            bad.append(lab)
    for f, lab in lin:
        if evalform(f, y) < 0:
            bad.append(lab)
    N = len(set(rows))
    objok = all(evalform(objs[nm], y) == N ** p for nm, p in (('lin', 1), ('sq', 2), ('cube', 3)))
    return bad, objok, N


if __name__ == '__main__':
    allok = True
    for q, n, seeds in ((2, 4, [1, 2]), (2, 5, [1]), (3, 4, [1]), (3, 5, [1]), (4, 4, [1])):
        keys = all_keys(n, q)
        blocks = []
        for fam in ('M', 'M1', 'M2', 'MF'):
            blocks += family_blocks(n, q, fam)
        lin = sa_constraints(n, q, keys) + face_linear(n, q)
        objs = objectives(n, q)
        for sd in seeds:
            S = greedy_cover(n, q, sd)
            assert covers(n, q, S)
            bad, objok, N = check_set(n, q, S, blocks, lin, objs)
            ok = (not bad) and objok
            print('  (q,n)=(%d,%d) Seed %d: Array N=%d, verletzt %d, Ziele %s -> %s' % (
                q, n, sd, N, len(bad), objok, 'OK' if ok else 'FEHLER %s' % bad[:5]))
            allok &= ok
            # Negativkontrolle (Information): alle Zeilen einer 2-Flaeche entfernt.
            # Gemittelte Bedingungen muessen ein einzelnes Loch nicht sehen.
            T = [r for r in S if not (all(r[c] == 0 for c in range(2, n)))]
            assert not covers(n, q, T)
            bad2, _, N2 = check_set(n, q, T, blocks, lin, objs)
            fam_bad = sorted(set(b.split()[0] for b in bad2))
            print('     Info: Flaeche geleert, N=%d: verletzt %d (%s)' % (N2, len(bad2), ','.join(fam_bad)))
        # Pflicht-Negativkontrolle: q^{n-2} - 1 Zeilen (zu klein fuer jede Ueberdeckung)
        rnd = random.Random(7)
        allw = list(itertools.product(range(q), repeat=n))
        T = rnd.sample(allw, q ** (n - 2) - 1)
        bad3, _, N3 = check_set(n, q, T, blocks, lin, objs)
        print('     Negativkontrolle N=q^(n-2)-1=%d: verletzt %d -> %s' % (N3, len(bad3), 'OK' if bad3 else 'FEHLER'))
        allok &= len(bad3) > 0
        # Information: Zufallsmenge gleicher Groesse wie das Array
        T = rnd.sample(allw, N)
        bad4, _, _ = check_set(n, q, T, blocks, lin, objs)
        print('     Info: Zufallsmenge N=%d (ueberdeckt: %s): verletzt %d' % (N, covers(n, q, T), len(bad4)))
    print('test_valid:', 'OK' if allok else 'FEHLER')
    sys.exit(0 if allok else 1)
