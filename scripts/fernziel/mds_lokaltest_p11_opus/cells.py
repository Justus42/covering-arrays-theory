#!/usr/bin/env python3
"""Zellen bei p = 11 (Dokument §2): Fuer jeden Leave-Typ L (2-regulaerer Graph auf
den nicht vollen Ecken) zaehlt das Programm die Dreieckszerlegungen von K_11 - L
bei fest gewaehlter Lage von L (exakte Ueberdeckung, Algorithmus X), ohne Limit.
Ausgabe je Typ: Zellgroesse, Anzahl beschrifteter Zerlegungen.
"""
import itertools


def cycles_graph(parts):
    E, v = set(), 0
    for k in parts:
        for j in range(k):
            a, b = v + j, v + (j + 1) % k
            E.add((min(a, b), max(a, b)))
        v += k
    return E


def count(L):
    edges = [e for e in itertools.combinations(range(11), 2) if e not in L]
    es = set(edges)
    tris = [T for T in itertools.combinations(range(11), 3)
            if all(p in es for p in itertools.combinations(T, 2))]
    cover = {e: [] for e in edges}
    for T in tris:
        for p in itertools.combinations(T, 2):
            cover[p].append(T)
    used = set()

    def rec():
        # Kante mit wenigsten freien Dreiecken
        best, bc = None, None
        for e in edges:
            if e in used:
                continue
            c = [T for T in cover[e] if not any(p in used for p in itertools.combinations(T, 2))]
            if best is None or len(c) < len(bc):
                best, bc = e, c
                if not c:
                    return 0
        if best is None:
            return 1
        n = 0
        for T in bc:
            ps = list(itertools.combinations(T, 2))
            used.update(ps)
            n += rec()
            used.difference_update(ps)
        return n
    return (len(edges)) // 3, rec()


TYPES = [('C4', [4]), ('C7', [7]), ('C3+C4', [3, 4]), ('C10', [10]), ('C3+C7', [3, 7]),
         ('C4+C6', [4, 6]), ('C5+C5', [5, 5]), ('C3+C3+C4', [3, 3, 4])]
for name, parts in TYPES:
    n, c = count(cycles_graph(parts))
    print(f"{name:10s} Zellgroesse {n}  beschriftete Zerlegungen {c}", flush=True)
