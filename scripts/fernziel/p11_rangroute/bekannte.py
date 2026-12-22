#!/usr/bin/env python3
"""Relationenraum bekannter nichtdesarguesscher Netze der Ordnungen 7, 11, 13.

A  Evans/Pott-Netze (Nr. 347): alle inklusionsmaximalen Cliquen quadratischer Orthomorphismen
   theta_{a,b} (a x auf Quadraten, b x auf Nichtquadraten) mit nichtlinearer Abbildung.
B  Zeugen aus Nr. 339 / 343 (scripts/fernziel/mds_prim_unbedingt/output.txt), p = 7, 11, 13.
C  Zweierschnitte des Fuenfeck-Codes und seiner Erweiterung (Nr. 351/352), p = 11.

Je Netz: Klassenzahl k, Rang d, v, Zahl der zyklischen Tripel; fuer A und B zusaetzlich das y-Netz
(ohne die Klasse x), dessen groesste zyklenfreie Teilnetze und deren v. Alle Identitaeten aus
netz.invariants (Isotropie, rang(M M^T) = 2d - kp, Diskriminante) werden an jedem Netz geprueft.
"""
import itertools, os, sys
from collections import Counter, defaultdict
import netz as N

HERE = os.path.dirname(os.path.abspath(__file__))


def squares(p):
    return {x * x % p for x in range(1, p)}


def theta(a, b, p, Q):
    return [0] + [(a if x in Q else b) * x % p for x in range(1, p)]


def max_cliques(p):
    Q = squares(p)
    V = [(a, b) for a in range(1, p) for b in range(1, p) if a * b % p in Q]
    adj = {v: set() for v in V}
    for u, v in itertools.combinations(V, 2):
        if (u[0] - v[0]) * (u[1] - v[1]) % p in Q:
            adj[u].add(v); adj[v].add(u)
    out = []

    def bk(R, P, X):
        if not P and not X:
            out.append(R); return
        piv = max(P | X, key=lambda u: len(adj[u] & P))
        for v in list(P - adj[piv]):
            bk(R + [v], P & adj[v], X & adj[v]); P = P - {v}; X = X | {v}
    bk([], set(V), set())
    return out, Q


def nets_from_maps(maps, p):
    pts = [(x, y) for x in range(p) for y in range(p)]
    ynet = [[(y - f[x]) % p for x, y in pts] for f in maps]
    xcls = [x for x, y in pts]
    return [xcls] + ynet, ynet


def check_inv(cls, p):
    inv = N.invariants(cls, p)
    if (len(cls) - 1) % p == 0:            # k = 1 mod p (volle Ebene): Identitaeten gelten in anderer Form, nur Satz R
        assert inv['d'] <= N.bound_R(p, len(cls)), inv
        return inv
    ok = inv['iso'] and inv['rank_MMt'] == inv['rank_MMt_soll'] and inv['dimq'] == inv['dimq_soll'] and inv['disc_ok']
    assert ok and inv['d'] <= N.bound_Rplus(p, len(cls)), inv
    return inv


def largest_cyclefree(ynet, p):
    k = len(ynet)
    cyc = set(N.cyclic_triples(ynet, p))
    best = []
    for s in range(k, 2, -1):
        for T in itertools.combinations(range(k), s):
            if not any(t in cyc for t in itertools.combinations(T, 3)):
                best.append(T)
        if best:
            return s, best, len(cyc)
    return 0, [], len(cyc)


def profile(maps, p):
    full, ynet = nets_from_maps(maps, p)
    assert N.is_net(full, p)
    inv = check_inv(full, p)
    cyc_full = len(N.cyclic_triples(full, p))
    invy = check_inv(ynet, p)
    s, best, cyc_y = largest_cyclefree(ynet, p)
    vs = Counter()
    for T in best:
        sub = N.sub(ynet, T)
        check_inv(sub, p)
        vs[N.v0(sub, p)] += 1
    return (inv['k'], inv['d'], inv['v'], cyc_full, invy['k'], invy['d'], invy['v'], cyc_y, s, tuple(sorted(vs.items())))


def teil_a():
    print("== A: Evans/Pott-Netze (maximale Cliquen mit nichtlinearer Abbildung) ==")
    print("p | Anzahl | volles Netz: k, d, v, zykl. Tripel | y-Netz: k, d, v, zykl. Tripel | groesstes zyklenfreies Teilnetz: Klassen, (v: Anzahl)")
    for p in (7, 11, 13):
        cl, Q = max_cliques(p)
        tally = Counter()
        for S in cl:
            if all(a == b for a, b in S):
                continue
            maps = [[0] * p] + [theta(a, b, p, Q) for a, b in S]
            tally[profile(maps, p)] += 1
        for key, n in sorted(tally.items()):
            k, d, v, c, ky, dy, vy, cy, s, vs = key
            print(f"{p} | {n} | {k}, {d}, {v}, {c} | {ky}, {dy}, {vy}, {cy} | {s}, {dict(vs)}")


def teil_b():
    print("== B: Zeugen aus Nr. 339 (y-symmetrische Netze, K-1 Klassen) ==")
    wit = {7: ["0 2 5 1 6 4 3"],
           11: ["0 4 8 1 5 9 2 6 10 3 7", "0 3 6 9 1 4 7 10 2 5 8", "0 2 10 7 6 1 9 5 3 8 4"],
           13: ["0 6 1 9 2 12 7 10 4 11 5 8 3", "0 5 12 6 11 7 1 3 9 2 8 10 4", "0 4 9 1 5 11 3 12 10 8 6 2 7",
                "0 3 7 11 1 6 10 5 2 12 9 4 8", "0 2 5 8 10 1 4 11 7 3 12 6 9"]}
    src = open(os.path.join(HERE, "..", "mds_prim_unbedingt", "output.txt")).read()
    for p, rows in wit.items():
        for r in rows:
            assert r in src, "Zeuge nicht in mds_prim_unbedingt/output.txt"
        maps = [[0] * p, list(range(p))] + [[int(t) for t in r.split()] for r in rows]
        k, d, v, c, ky, dy, vy, cy, s, vs = profile(maps, p)
        print(f"{p} | volles Netz: k = {k}, d = {d}, v = {v}, zykl. Tripel {c} | y-Netz: k = {ky}, d = {dy}, v = {vy}, "
              f"zykl. Tripel {cy} | groesstes zyklenfreies Teilnetz: {s} Klassen, v-Histogramm {dict(vs)}")


def slices(words, p, nfix):
    n = len(words[0])
    for I in itertools.combinations(range(n), nfix):
        groups = defaultdict(list)
        for w in words:
            groups[tuple(w[i] for i in I)].append(w)
        J = [j for j in range(n) if j not in I]
        for key, ws in sorted(groups.items()):
            assert len(ws) == p * p
            yield I, key, [[w[j] for w in ws] for j in J]


def teil_c():
    print("== C: Zweierschnitte des Fuenfeck-Codes (5 Spalten) und seiner Erweiterung (6 Spalten), p = 11 ==")
    p = 11
    for name in ("fuenfeck_11.txt", "fuenfeck_plus_11.txt"):
        words = [tuple(int(t) for t in line.split()) for line in open(os.path.join(HERE, "..", "p11_tripelzwang", name))]
        tally = Counter()
        for I, key, cls in slices(words, p, 1):
            assert N.is_net(cls, p)
            inv = check_inv(cls, p)
            tally[(inv['k'], inv['d'], inv['v'], len(N.cyclic_triples(cls, p)))] += 1
        for (k, d, v, c), n in sorted(tally.items()):
            print(f"{name}: {n} Schnitte mit k = {k}, d = {d}, v = {v}, zyklische Tripel {c}")


if __name__ == "__main__":
    teil_a(); teil_b(); teil_c()
