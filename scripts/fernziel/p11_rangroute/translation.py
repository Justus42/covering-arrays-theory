#!/usr/bin/env python3
"""Zyklenfreie Netze vom Translationstyp, vollstaendig fuer p = 7 und p = 11.

Translationstyp: Punkte (x, y) in F_p^2, Klassen y - f(x) fuer f aus einer Menge F von Abbildungen, deren
paarweise Differenzen Permutationen sind (die Translation y -> y+1 erhaelt jede Klasse; die Klasse 'x' ist
NICHT dabei). Bis auf Isomorphie enthaelt F die Abbildungen 0 und id, der Rest ist eine Clique im Graphen der
normierten Orthomorphismen (f(0) = 0, f und f - id Permutationen; Kante: Differenz ist Permutation).
Ein Tripel {f, g, h} ist genau dann zyklisch, wenn h - f = a (g - f) + const (Lemma Q in P11_TRIPELZWANG_FABLE).

Ausgabe je Cliquengroesse r (k = r + 2 Klassen): Zahl der Cliquen, davon zyklenfrei (roh ueber Tripelraenge
und ueber das Kollinearitaetskriterium, beide muessen uebereinstimmen), Histogramm von v unter den zyklenfreien.
"""
import itertools, sys
from collections import Counter
import numpy as np
import netz as N


def orthomorphisms(p):
    out = []
    f = [0] * p
    usedv = [False] * p
    usedd = [False] * p
    usedv[0] = usedd[0] = True

    def rec(x):
        if x == p:
            out.append(tuple(f)); return
        for v in range(1, p):
            d = (v - x) % p
            if usedv[v] or usedd[d]:
                continue
            usedv[v] = usedd[d] = True
            f[x] = v
            rec(x + 1)
            usedv[v] = usedd[d] = False
    rec(1)
    return out


def is_linear(f, p):
    return all(f[x] == f[1] * x % p for x in range(p))


def collinear(f, g, h, p):
    """h - f = a (g - f) + const ?"""
    u = [(g[x] - f[x]) % p for x in range(p)]
    w = [(h[x] - f[x]) % p for x in range(p)]
    # u ist Permutation mit u(0) = g(0)-f(0); teste w = a u + c
    a = (w[1] - w[0]) * pow((u[1] - u[0]) % p, -1, p) % p
    c = (w[0] - a * u[0]) % p
    return all(w[x] == (a * u[x] + c) % p for x in range(p))


def net_from(F, p):
    pts = [(x, y) for x in range(p) for y in range(p)]
    return [[(y - f[x]) % p for x, y in pts] for f in F]


def main(p):
    orth = orthomorphisms(p)
    lin = [f for f in orth if is_linear(f, p)]
    print(f"p = {p}: normierte Orthomorphismen {len(orth)}, davon linear {len(lin)}")
    A = np.array(orth, dtype=np.int16)
    n = len(orth)
    adj = [set() for _ in range(n)]
    for i in range(n):
        D = (A[i + 1:] - A[i]) % p
        S = np.sort(D, axis=1)
        good = np.nonzero((S == np.arange(p)).all(axis=1))[0]
        for j in good:
            adj[i].add(i + 1 + int(j)); adj[i + 1 + int(j)].add(i)
    zero = tuple([0] * p); ident = tuple(range(p))
    # alle Cliquen nach Groesse
    cliques = {1: [(i,) for i in range(n)]}
    r = 1
    while cliques[r]:
        nxt = []
        for c in cliques[r]:
            cand = set.intersection(*(adj[i] for i in c))
            for j in cand:
                if j > c[-1]:
                    nxt.append(c + (j,))
        r += 1
        cliques[r] = nxt
    for r in sorted(cliques):
        cl = cliques[r]
        if not cl:
            continue
        nonlin = [c for c in cl if any(not is_linear(orth[i], p) for i in c)]
        free = []
        for c in cl:
            F = [zero, ident] + [orth[i] for i in c]
            if not any(collinear(F[a], F[b], F[d], p) for a, b, d in itertools.combinations(range(len(F)), 3)):
                free.append(F)
        hist = Counter()
        for F in free:
            cls = net_from(F, p)
            assert N.is_net(cls, p)
            assert not N.cyclic_triples(cls, p)          # roher Gegentest des Kriteriums
            hist[N.v0(cls, p)] += 1
        print(f"  r = {r} (k = {r+2}): Cliquen {len(cl)}, mit nichtlinearer Abbildung {len(nonlin)}, "
              f"zyklenfreie y-Netze {len(free)}, v-Histogramm {dict(sorted(hist.items()))}")
        # Stichprobe: nichtzyklenfreie Cliquen roh gegenpruefen (Kriterium <-> Rang)
        import random
        rnd = random.Random(1)
        bad = [c for c in cl if any(not is_linear(orth[i], p) for i in c)]
        for c in rnd.sample(bad, min(20, len(bad))):
            F = [zero, ident] + [orth[i] for i in c]
            crit = sum(collinear(F[a], F[b], F[d], p) for a, b, d in itertools.combinations(range(len(F)), 3))
            assert crit == len(N.cyclic_triples(net_from(F, p), p))


if __name__ == "__main__":
    for a in (sys.argv[1:] or ["7", "11"]):
        main(int(a))
