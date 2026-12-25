#!/usr/bin/env python3
"""Sind alle Transversalen (delta = 0) affine Ebenen?  Aufzaehlung der Transversalen durch 0 mit SAT:
jede gefundene Transversale T wird geprueft (Untervektorraum?) und mit einer Klausel ausgeschlossen
(nicht alle Punkte von T zugleich).  Zusaetzlich Zaehlung der linearen Transversalen (2-dim
Untervektorraeume L mit L cap U_st = 0 fuer alle st) direkt.
Aufruf: timeout T transversalen.py q [max_anzahl] [--liste datei]   (Exit 124 = abgebrochen)
--liste: alle gefundenen Transversalen durch 0 (je Zeile Punktindizes), Eingabe fuer fern.py."""
import sys, time, itertools, threading
from pysat.card import CardEnc, EncType
from pysat.formula import IDPool
from pysat.solvers import Solver
import wlift

liste = None
if '--liste' in sys.argv:
    i = sys.argv.index('--liste'); liste = sys.argv[i + 1]; del sys.argv[i:i + 2]
q = int(sys.argv[1]); lim = int(sys.argv[2]) if len(sys.argv) > 2 else 10**6
G = wlift.setup(q); N = len(G['pts']); A = G['A']; M = G['M']
pts, idx = G['pts'], G['idx']


def is_additive(T):
    S = set(T)
    return all(idx[tuple(A[x][y] for x, y in zip(pts[a], pts[b]))] in S for a in T for b in T)


def is_subspace(T):
    S = set(T)
    if 0 not in S: return False
    for a in T:
        for b in T:
            if idx[tuple(A[x][y] for x, y in zip(pts[a], pts[b]))] not in S: return False
    for l in range(q):
        for a in T:
            if idx[tuple(M[l][x] for x in pts[a])] not in S: return False
    return True


# lineare Transversalen direkt zaehlen (ebenen.py)
import ebenen
lin = len(ebenen.linear_transversals(q)[0])
print(f"q={q}: lineare Transversalen (Unterraeume) = {lin}")

pool = IDPool(start_from=N + 1); cl = [[1]]  # 0 in T
for cs in G['coset']:
    groups = [[] for _ in range(q * q)]
    for w in range(N): groups[cs[w]].append(w + 1)
    for g in groups: cl.extend(CardEnc.equals(lits=g, bound=1, vpool=pool, encoding=EncType.seqcounter).clauses)
if liste: open(liste, 'w').close()
t0 = time.time(); cnt = 0; nonlin = 0; nonadd = 0
with Solver(name='cadical195', bootstrap_with=cl) as s:
    while cnt < lim:
        r = s.solve()
        if r is not True: break
        T = [v - 1 for v in s.get_model() if 0 < v <= N]
        cnt += 1
        if not is_subspace(T):
            if not is_additive(T): nonadd += 1
            nonlin += 1
            if nonlin == 1 and liste:   # erster nichtlinearer Zeuge nur im Suchmodus (--liste) ablegen
                open(f"witness/transversale_nichtlinear_q{q}.txt", "w").write(' '.join(map(str, T)) + '\n')
        if liste: open(liste, 'a').write(' '.join(map(str, sorted(T))) + '\n')
        s.add_clause([-(w + 1) for w in T])
    status = 'vollstaendig' if r is False else 'abgebrochen'
print(f"q={q}: Transversalen durch 0 gefunden: {cnt} ({status}), davon nicht linear: {nonlin}, nicht additiv: {nonadd} [{time.time()-t0:.0f}s]")
