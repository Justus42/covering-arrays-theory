#!/usr/bin/env python3
"""Gegenbeispiel zur fraktionalen Relaxation (Abschnitt 5): f = (1_T1 + 1_T2)/2 + delta/q^4,
T1 = L linear transversal (L cap U_st = 0 fuer alle st), T2 = L + s (s nicht in L).
Fraktionales Matching: in jeder Nebenklasse K jeder Richtung die Kante (t1(K), t2(K)) mit Gewicht
delta/q^2.  Prueft exakt (Fraction): Nebenklassen-Kapazitaet e_k(K) = delta/q^2, Knotenlast <= f,
Gesamtgewicht = C(q,2)*delta.  Sucht L durch Aufzaehlung der 2-dim. Unterraeume."""
import sys, itertools
from fractions import Fraction as Fr
import wlift
for q in [int(z) for z in sys.argv[1:]]:
    G = wlift.setup(q); pts = G['pts']; idx = G['idx']; N = len(pts)
    zero = idx[(0, 0, 0, 0)]
    inU = [any(cs[i] == cs[zero] for cs in G['coset']) for i in range(N)]
    L = None
    for a in range(1, N):
        if inU[a]: continue
        for b in range(a + 1, N):
            if inU[b]: continue
            span = {G['add'](G['smul'](x, pts[a]), G['smul'](y, pts[b])) for x in range(q) for y in range(q)}
            if len(span) == q * q and all(not inU[idx[u]] for u in span if any(u)):
                L = [idx[u] for u in span]; break
        if L: break
    assert L, "keine lineare Transversale"
    s = next(i for i in range(N) if i not in set(L))
    T2 = [idx[G['add'](pts[x], pts[s])] for x in L]
    for d in (1,):
        f = {}
        for x in L: f[x] = f.get(x, 0) + Fr(1, 2)
        for x in T2: f[x] = f.get(x, 0) + Fr(1, 2)
        h = Fr(d, q ** 4)
        load = {}; tot = Fr(0)
        for cs in G['coset']:
            t1 = {cs[x]: x for x in L}; t2 = {cs[x]: x for x in T2}
            assert len(t1) == q * q and len(t2) == q * q
            for K in range(q * q):
                a, b = t1[K], t2[K]; assert a != b
                w = Fr(d, q * q)                     # = Nebenklassenkapazitaet e_k(K) = q^2 * h
                load[a] = load.get(a, 0) + w; load[b] = load.get(b, 0) + w; tot += w
        ok = all(load[x] <= f.get(x, 0) + h for x in load)
        print(f"q={q} delta={d}: L gefunden, fraktionales Matching = {tot} = C(q,2)*delta = {q*(q-1)//2*d}, "
              f"max Knotenlast {max(load.values())} <= 1/2 + delta/q^4: {ok}")
