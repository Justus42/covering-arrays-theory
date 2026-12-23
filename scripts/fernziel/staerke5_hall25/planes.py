#!/usr/bin/env python3
"""Projektive Ebenen fuer die Hall(25)-Rechnung (nur Standardbibliothek).

 - PG(2,q) fuer q = 5, 7, 25 ueber homogene Koordinaten.
 - Translationsebenen der Ordnung 25 aus einer Faserung von GF(5)^4 = GF(25)^2:
   desarguessche Faserung (Kontrolle, muss PG(2,25) geben) und Hall-Faserung
   (Regulus {y = m x : m in GF(5)} u {x = 0} durch den Gegenregulus
   {(a t, b t) : a, b in GF(5)}, t in GF(25)*/GF(5)*, ersetzt).
 - Axiomtest (jedes Punktpaar auf genau einer Geraden, jedes Geradenpaar in genau
   einem Punkt), Desargues-Test.
 - Kollineationen der Translationsebenen: Translationen und lineare Abbildungen (GF(5)-Matrizen
   koordinatenweise, Skalar aus GF(25)*, Frobenius); jede wird als Kollineation
   geprueft.

Nummerierung der Translationsebenen: affiner Punkt (x, y) -> x + 25 y (x, y in GF(25),
Element a + 5 b = a + b w, w^2 + w + 2 = 0), Fernpunkt der Faser i -> 625 + i.
Fasern 0..5 = die sechs Fasern des (Gegen-)Regulus D, 6..25 = y = m x, m nicht in GF(5).
Geraden: Nebenklassen der Fasern in Faserreihenfolge, zuletzt die Ferngerade (650).
"""
import random

# ------------------------------------------------------------------ Koerper

class GF:
    def __init__(self, q):
        self.q = q
        if q in (5, 7):
            p = q
            self.add = [[(a + b) % p for b in range(q)] for a in range(q)]
            self.mul = [[(a * b) % p for b in range(q)] for a in range(q)]
        elif q == 25:
            def ad(a, b):
                return (a % 5 + b % 5) % 5 + 5 * ((a // 5 + b // 5) % 5)

            def mu(a, b):
                a0, a1, b0, b1 = a % 5, a // 5, b % 5, b // 5
                # w^2 = -w - 2 = 4 w + 3
                c0 = a0 * b0 + 3 * a1 * b1
                c1 = a0 * b1 + a1 * b0 + 4 * a1 * b1
                return c0 % 5 + 5 * (c1 % 5)
            self.add = [[ad(a, b) for b in range(q)] for a in range(q)]
            self.mul = [[mu(a, b) for b in range(q)] for a in range(q)]
        else:
            raise ValueError(q)
        self.neg = [next(b for b in range(q) if self.add[a][b] == 0) for a in range(q)]
        self.inv = [None] + [next(b for b in range(q) if self.mul[a][b] == 1) for a in range(1, q)]
        # Koerperaxiome (endlich, vollstaendig geprueft)
        R = range(q)
        assert all(self.add[a][b] == self.add[b][a] and self.mul[a][b] == self.mul[b][a] for a in R for b in R)
        assert all(self.mul[a][self.add[b][c]] == self.add[self.mul[a][b]][self.mul[a][c]]
                   for a in R for b in R for c in R)
        assert all(self.add[self.add[a][b]][c] == self.add[a][self.add[b][c]] for a in R for b in R for c in R)
        assert all(self.mul[self.mul[a][b]][c] == self.mul[a][self.mul[b][c]] for a in R for b in R for c in R)
        assert all(self.inv[a] is not None for a in range(1, q))

    def frob(self, a):  # a -> a^5 (nur q = 25 benutzt)
        r = 1
        for _ in range(5):
            r = self.mul[r][a]
        return r


# ------------------------------------------------------------------ PG(2,q)

def pg2(q):
    F = GF(q)
    vecs = []
    for x in range(q):
        for y in range(q):
            vecs.append((1, x, y))
    for y in range(q):
        vecs.append((0, 1, y))
    vecs.append((0, 0, 1))
    n = len(vecs)

    def dot(u, v):
        s = 0
        for a, b in zip(u, v):
            s = F.add[s][F.mul[a][b]]
        return s
    lines = [[i for i, p in enumerate(vecs) if dot(p, L) == 0] for L in vecs]
    return n, lines, vecs


# ------------------------------------------------------------------ Translationsebenen

F25 = None


def f25():
    global F25
    if F25 is None:
        F25 = GF(25)
    return F25


def vadd(u, v):
    F = f25()
    return F.add[u % 25][v % 25] + 25 * F.add[u // 25][v // 25]


def spread(kind):
    """Liste von 26 Fasern (je Menge von 25 Vektoren, Kodierung x + 25 y)."""
    F = f25()
    base = list(range(5))                     # GF(5) in GF(25)
    nonbase = [m for m in range(25) if m not in base]
    comps = []
    if kind == "desarg":
        for m in base:
            comps.append(frozenset(x + 25 * F.mul[m][x] for x in range(25)))
        comps.append(frozenset(25 * y for y in range(25)))
    elif kind == "hall":
        reps, seen = [], set()
        for t in range(1, 25):
            if t in seen:
                continue
            reps.append(t)
            for a in range(1, 5):
                seen.add(F.mul[a][t])
        assert len(reps) == 6
        for t in reps:
            comps.append(frozenset(F.mul[a][t] + 25 * F.mul[b][t] for a in base for b in base))
    else:
        raise ValueError(kind)
    for m in nonbase:
        comps.append(frozenset(x + 25 * F.mul[m][x] for x in range(25)))
    assert len(comps) == 26 and all(len(c) == 25 for c in comps)
    # Faserung: paarweise nur 0 gemeinsam, Vereinigung alle Vektoren, jede Faser Untergruppe
    allv = set()
    for i, c in enumerate(comps):
        assert 0 in c and all(vadd(u, v) in c for u in c for v in c)
        for d in comps[i + 1:]:
            assert c & d == {0}
        allv |= c
    assert len(allv) == 625
    return comps


def translation_plane(comps):
    lines = []
    for i, W in enumerate(comps):
        seen = set()
        for v in range(625):
            if v in seen:
                continue
            coset = sorted(vadd(v, w) for w in W)
            seen.update(coset)
            lines.append(coset + [625 + i])
    lines.append(list(range(625, 651)))
    return 651, lines


# ------------------------------------------------------------------ Axiome, Desargues

def check_plane(n, lines, q):
    """Projektive Ebene der Ordnung q: n = q^2+q+1 Punkte und Geraden, jede Gerade q+1
    Punkte, jedes Punktpaar auf genau einer Geraden, je zwei Geraden genau ein Punkt."""
    assert n == q * q + q + 1 and len(lines) == n
    assert all(len(set(L)) == q + 1 for L in lines)
    pair = {}
    for li, L in enumerate(lines):
        for i in range(len(L)):
            for j in range(i + 1, len(L)):
                key = (L[i], L[j]) if L[i] < L[j] else (L[j], L[i])
                assert key not in pair, "Punktpaar doppelt"
                pair[key] = li
    assert len(pair) == n * (n - 1) // 2, "Punktpaar fehlt"
    sets = [set(L) for L in lines]
    for a in range(n):
        for b in range(a + 1, n):
            assert len(sets[a] & sets[b]) == 1
    return pair


class Geo:
    def __init__(self, n, lines, pair):
        self.n, self.lines, self.pair = n, lines, pair
        self.sets = [set(L) for L in lines]
        self.thr = [[] for _ in range(n)]
        for li, L in enumerate(lines):
            for p in L:
                self.thr[p].append(li)

    def join(self, a, b):
        return self.pair[(a, b) if a < b else (b, a)]

    def meet(self, L, M):
        (p,) = self.sets[L] & self.sets[M]
        return p


def desargues_search(G, trials, seed, stop_at_first):
    """Zufaellige Desargues-Konfigurationen (Zentrum O, Dreiecke ABC, A'B'C' perspektiv
    von O). Rueckgabe: (Zahl der Versuche, Zahl der Verletzungen, erster Zeuge)."""
    rnd = random.Random(seed)
    bad, wit, tried = 0, None, 0
    while tried < trials:
        O = rnd.randrange(G.n)
        l1, l2, l3 = rnd.sample(G.thr[O], 3)
        A, A2 = rnd.sample([p for p in G.lines[l1] if p != O], 2)
        B, B2 = rnd.sample([p for p in G.lines[l2] if p != O], 2)
        C, C2 = rnd.sample([p for p in G.lines[l3] if p != O], 2)
        # Dreiecke nicht entartet
        if C in G.sets[G.join(A, B)] or C2 in G.sets[G.join(A2, B2)]:
            continue
        tried += 1
        X = G.meet(G.join(A, B), G.join(A2, B2))
        Y = G.meet(G.join(B, C), G.join(B2, C2))
        Z = G.meet(G.join(C, A), G.join(C2, A2))
        if not (X == Y or Z in G.sets[G.join(X, Y)]):
            bad += 1
            if wit is None:
                wit = (O, A, B, C, A2, B2, C2, X, Y, Z)
            if stop_at_first:
                break
    return tried, bad, wit


# ------------------------------------------------------------------ Kollineationen

def lin_map(fun):
    """Permutation der 651 Punkte aus einer additiven Abbildung der Vektoren;
    Fernpunkte ueber die Bildfaser.  fun: (x, y) -> (x', y')."""
    perm = [None] * 651
    for v in range(625):
        x, y = fun(v % 25, v // 25)
        perm[v] = x + 25 * y
    return perm


def complete_perm(perm, comps):
    """Fernpunkte ergaenzen: Faser i -> Faser, die das Bild von W_i ist."""
    idx = {c: i for i, c in enumerate(comps)}
    for i, W in enumerate(comps):
        img = frozenset(perm[w] for w in W)
        perm[625 + i] = 625 + idx[img]
    return perm


def spread_generators(comps):
    F = f25()
    gens = {}
    # Translationen um die vier GF(5)-Basisvektoren
    for name, t in (("T1", 1), ("Tw", 5), ("T1y", 25), ("Twy", 125)):
        gens[name] = [vadd(v, t) for v in range(625)] + list(range(625, 651))
    # GF(5)-Matrizen koordinatenweise
    def mat(a, b, c, d):
        return lambda x, y: (F.add[F.mul[a][x]][F.mul[b][y]], F.add[F.mul[c][x]][F.mul[d][y]])
    gens["M_diag"] = complete_perm(lin_map(mat(2, 0, 0, 1)), comps)
    gens["M_swap"] = complete_perm(lin_map(mat(0, 1, 1, 0)), comps)
    gens["M_shear"] = complete_perm(lin_map(mat(1, 1, 0, 1)), comps)
    # Skalar w (erzeugt GF(25)*? geprueft unten) und Frobenius
    w = 5
    gens["S_w"] = complete_perm(lin_map(lambda x, y: (F.mul[w][x], F.mul[w][y])), comps)
    gens["Frob"] = complete_perm(lin_map(lambda x, y: (F.frob(x), F.frob(y))), comps)
    return gens


def is_collineation(perm, G):
    if sorted(perm) != list(range(G.n)):
        return False
    lineset = {frozenset(L) for L in G.lines}
    return all(frozenset(perm[p] for p in L) in lineset for L in G.lines)


def line_perm(perm, G):
    index = {frozenset(L): i for i, L in enumerate(G.lines)}
    return [index[frozenset(perm[p] for p in L)] for L in G.lines]
