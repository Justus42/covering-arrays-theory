#!/usr/bin/env python3
r"""Grenzen der Faserreduktion (Opus, 29.12.2026).

(1) Simplexmodell. Gruppe Z^m (Kasten [-1, L]^m genuegt), Schritte e_1..e_m.
    D = {x >= 0, sum x < L}, E = {x >= 0, sum x = L} (Ausgaenge), S = Rest.
    D + e_i liegt in D u E (Vorwaertsabschluss bis auf E, wie (R1)),
    je Richtung |Gamma_i| = #{psi in S : psi + e_i in D} <= |E| (wie (R2)).
    Gerechnet: tau(Gamma) exakt, Verhaeltnis zu |E| und zu max_i |Gamma_i|.
    Ergebnis: tau(Gamma)/|E| -> m. (R1), (R2) allein geben nicht mehr als den Faktor
    der Richtungszahl.
(2) Allgemeine bipartite Graphen: Die beste Ueberdeckung ist nicht immer eine
    Gradschwelle (Gegenstueck zur Beobachtung U, die nur fuer die Klasse gilt).
"""
import itertools
import math
import sys

from klein import hopcroft_karp


def simplex(m, L):
    D = set(x for x in itertools.product(range(L), repeat=m) if sum(x) < L)
    E = set(x for x in itertools.product(range(L + 1), repeat=m) if sum(x) == L)
    # Vorwaertsabschluss
    for x in D:
        for i in range(m):
            y = list(x)
            y[i] += 1
            assert tuple(y) in D or tuple(y) in E
    # Gamma: psi = x - e_i mit x in D, x_i = 0 (psi hat genau eine Koordinate -1, liegt in S)
    left = {}
    right = {}
    adj = []
    per = [0] * m
    for x in D:
        for i in range(m):
            if x[i] == 0:
                psi = list(x)
                psi[i] = -1
                psi = tuple(psi)
                if psi not in left:
                    left[psi] = len(left)
                    adj.append([])
                if x not in right:
                    right[x] = len(right)
                adj[left[psi]].append(right[x])
                per[i] += 1
    tau = hopcroft_karp(adj, len(left), len(right))
    return len(D), len(E), max(per), tau


def gradschwelle_gegenbeispiel():
    r"""L = {a1..a5}, R = {r1..r5}; a1 hat die privaten Nachbarn r1, r2 (Grad 2),
    a2..a5 haben die gemeinsamen Nachbarn r3, r4, r5 (Grad 3).
    Kosten einer Ueberdeckung mit behaltener Menge K in L: |L \ K| + |N(K)|."""
    N = {0: {0, 1}, 1: {2, 3, 4}, 2: {2, 3, 4}, 3: {2, 3, 4}, 4: {2, 3, 4}}
    deg = {a: len(N[a]) for a in N}
    best = min(len(N) - len(K) + len(set().union(*[N[a] for a in K]))
               for r in range(len(N) + 1) for K in itertools.combinations(N, r))
    schwelle = min(len(N) - len(K) + len(set().union(*[N[a] for a in K]))
                   for K in [[a for a in N if deg[a] <= s] for s in range(0, 5)])
    return best, schwelle


def main():
    ok = True
    print("(1) Simplexmodell: tau(Gamma) gegen |E| (Ausgaenge) und max_i |Gamma_i|")
    for m in (2, 3, 4, 5):
        for L in (4, 8, 12):
            if m == 5 and L > 8:
                continue
            nD, nE, mx, tau = simplex(m, L)
            ok &= (mx <= nE)
            print(f"  m={m} L={L:>2}: |D|={nD:>6} |E|={nE:>5} max_i|Gamma_i|={mx:>5} tau(Gamma)={tau:>6} "
                  f"tau/|E|={tau/nE:6.3f} tau/max_i={tau/mx:6.3f}  (Formel binom(L+m-1,m)-binom(L-1,m) = "
                  f"{math.comb(L+m-1, m) - math.comb(L-1, m)})")
            ok &= (tau == math.comb(L + m - 1, m) - math.comb(L - 1, m))
    print("    Formel (Matching oben bestaetigt) fuer grosse L: tau(Gamma)/|E| -> m")
    for m in (2, 4, 8, 16):
        for L in (10 ** 3, 10 ** 6):
            r = (math.comb(L + m - 1, m) - math.comb(L - 1, m)) / math.comb(L + m - 1, m - 1)
            print(f"  m={m:>2} L={L:>7}: tau(Gamma)/|E| = {r:8.4f}")
    best, schwelle = gradschwelle_gegenbeispiel()
    print(f"(2) allgemeiner Graph: optimale Ueberdeckung {best}, beste Gradschwelle {schwelle}")
    ok &= (best < schwelle)
    print("modell:", "ok" if ok else "FEHLER")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
