#!/usr/bin/env python3
"""Unabhaengige Pruefung eines Zeugen (nur Standardbibliothek, kein CP-SAT,
keine Verwendung von huelle.py).

1. Jeder Punkt liegt in L: Summe 0 in (F_q, +).  F_q additiv: Z_q fuer q prim,
   Ziffernweise mod p fuer q = p^h (4, 8, 9).
2. Ueberdeckung: fuer jedes Paar {i, j} ist die Projektion von S auf die
   uebrigen r-2 Koordinaten surjektiv auf F_q^(r-2) (jede 2-Flaeche ist
   genau eine Faser dieser Projektion).
3. e = |S| - q^(r-2).
4. Konfliktgraph: x ~ y genau bei Hamming-Abstand 2 (Abstand 1 gibt es in L
   nicht).  vc exakt durch Verzweigen (Komponentenweise, Grad-1-Regel,
   Paarungs-Schranke).  Ausgabe vc und eine Packung der Groesse |S| - vc
   (paarweise Abstand >= 3, nachgeprueft).

Aufruf: pruefe_vc.py zeuge [behauptetes_vc]
"""
import sys
from itertools import combinations, product


def addierer(q):
    for p in (2, 3, 5, 7, 11, 13):
        h, t = 0, 1
        while t < q:
            t *= p
            h += 1
        if t == q:
            break

    def add(a, b):
        s, m = 0, 1
        for _ in range(h):
            s += ((a % p + b % p) % p) * m
            a //= p
            b //= p
            m *= p
        return s
    return add


def lies(pfad):
    q = r = None
    pts = []
    for z in open(pfad):
        if z.startswith("#"):
            for w in z.split():
                if w.startswith("q="):
                    q = int(w[2:])
                elif w.startswith("r="):
                    r = int(w[2:])
        elif z.strip():
            pts.append(tuple(int(c) for c in z.split()))
    return q, r, pts


def vc_exakt(adj, knoten):
    """Kleinste Knotenueberdeckung (Groesse, Menge); adj: dict v -> set.
    Komponentenweise Verzweigung: v in der Ueberdeckung oder N(v) ganz darin;
    Grad-1-Regel (Nachbar nehmen); Schranke: gierige Paarung."""

    def matching_lb(g):
        used, m = set(), 0
        for v in sorted(g, key=lambda v: len(g[v])):
            if v in used:
                continue
            for w in g[v]:
                if w not in used:
                    used.add(v); used.add(w); m += 1
                    break
        return m

    def entferne(g, vs):
        g2 = {v: n - vs for v, n in g.items() if v not in vs}
        return {v: n for v, n in g2.items() if n}

    def rek(g, grenze):
        # (k, C): kleinste Ueberdeckung C von g mit k = |C| < grenze, sonst None
        if not g:
            return (0, frozenset()) if grenze > 0 else None
        for v, n in g.items():
            if len(n) == 1:
                w = next(iter(n))
                t = rek(entferne(g, {w}), grenze - 1)
                return None if t is None else (t[0] + 1, t[1] | {w})
        if matching_lb(g) >= grenze:
            return None
        v = max(g, key=lambda v: len(g[v]))
        best = None
        t = rek(entferne(g, {v}), grenze - 1)
        if t is not None:
            best = (t[0] + 1, t[1] | {v})
            grenze = best[0]
        nb = frozenset(g[v])
        t = rek(entferne(g, nb | {v}), grenze - len(nb))
        if t is not None:
            best = (t[0] + len(nb), t[1] | nb)
        return best

    gesehen, cover = set(), set()
    for s in knoten:
        if s in gesehen or not adj[s]:
            continue
        comp, stack = set(), [s]
        while stack:
            v = stack.pop()
            if v in comp:
                continue
            comp.add(v)
            stack.extend(adj[v] - comp)
        gesehen |= comp
        g = {v: set(adj[v]) for v in comp}
        k, C = rek(g, len(comp) + 1)
        cover |= C
    # Probe: C ist Knotenueberdeckung
    for v in adj:
        for w in adj[v]:
            assert v in cover or w in cover
    return len(cover), cover


def gierige_packung(adj, knoten, rng_seed=0):
    import random
    rnd = random.Random(rng_seed)
    best = []
    for _ in range(200):
        reihen = sorted(knoten, key=lambda v: (len(adj[v]), rnd.random()))
        P, gesperrt = [], set()
        for v in reihen:
            if v not in gesperrt:
                P.append(v)
                gesperrt |= adj[v] | {v}
        if len(P) > len(best):
            best = P
    return best


def main():
    pfad = sys.argv[1]
    q, r, pts = lies(pfad)
    add = addierer(q)
    S = sorted(set(pts))
    assert len(S) == len(pts), "doppelte Punkte"
    for x in S:
        t = 0
        for c in x:
            assert 0 <= c < q
            t = add(t, c)
        assert t == 0, ("nicht in L", x)
    b = q ** (r - 2)
    for i, j in combinations(range(r), 2):
        proj = {tuple(c for k, c in enumerate(x) if k not in (i, j)) for x in S}
        assert len(proj) == b, ("Flaeche unbedeckt", i, j)
    e = len(S) - b
    adj = {n: set() for n in range(len(S))}
    for a, c in combinations(range(len(S)), 2):
        d = sum(1 for u, v in zip(S[a], S[c]) if u != v)
        assert d >= 2
        if d == 2:
            adj[a].add(c)
            adj[c].add(a)
    vc, C = vc_exakt(adj, range(len(S)))
    P = [n for n in range(len(S)) if n not in C]
    for a, c in combinations(P, 2):
        assert sum(1 for u, v in zip(S[a], S[c]) if u != v) >= 3
    print(f"{pfad}: q={q} r={r} |S|={len(S)} e={e} Ueberdeckung=ja "
          f"Konfliktkanten={sum(map(len, adj.values()))//2} vc={vc} vc/e={vc/e:.4f}; "
          f"Packung der Groesse {len(P)} = |S|-vc nachgeprueft (Abstand >= 3)")
    if len(sys.argv) > 2:
        assert vc == int(sys.argv[2]), "vc weicht ab"
        print("  behauptetes vc bestaetigt")


if __name__ == "__main__":
    main()
