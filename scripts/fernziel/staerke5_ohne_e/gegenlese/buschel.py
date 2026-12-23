#!/usr/bin/env python3
"""Gegenlese: Zahl der Punktpaare mit Bueschel (q-1 Boegen durch das Paar, ausserhalb des Paars paarweise disjunkt)."""
import sys, itertools
sys.dont_write_bytecode = True
import lagen
name = sys.argv[1]
geraden, q, line = lagen.lade(name)
gs = [frozenset(g) for g in geraden]
for arg in sys.argv[2:]:
    V, A, B = map(int, arg.split(','))
    sicht = [L for L in range(len(geraden)) if V in gs[L] and L not in (A, B)]
    sp = [[p for p in geraden[L] if p != V] for L in sicht]
    boegen = []
    def rek(i, gew, verboten):
        if i == q - 1:
            boegen.append(tuple(gew)); return
        for p in sp[i]:
            if p in verboten: continue
            neu = set(verboten)
            for r in gew: neu |= gs[line[(p, r)]]
            gew.append(p); rek(i + 1, gew, neu); gew.pop()
    rek(0, [], set())
    paare = {}
    for b in boegen:
        for p in itertools.combinations(b, 2): paare.setdefault(p, []).append(frozenset(b) - set(p))
    nb = 0
    for p, lst in paare.items():
        if len(lst) < q - 1: continue
        # Suche q-1 paarweise disjunkte Reste (Tiefensuche)
        def such(start, belegt, k):
            if k == q - 1: return True
            for i in range(start, len(lst)):
                if not (lst[i] & belegt) and such(i + 1, belegt | lst[i], k + 1): return True
            return False
        nb += such(0, frozenset(), 0)
    print(name, (V, A, B), len(boegen), 'Paare mit Bueschel:', nb, flush=True)
