#!/usr/bin/env python3
"""Gegenlese MR-Koerperblock (Opus): maximale K-Bloecke im Hermite-Modell.

Eigene Konstruktion nach STAERKE5_MR_KOERPERBLOCK_DOT.md §4.2/§4.3:
Polynome f in F_p[X], Grad < n; Koordinaten: je nichtreelle Konjugatklasse
{a, a^p} der Wert f(a) in K, je t in F_p das Paar (f(t), f'(t)), bei oo die
beiden hoechsten Koeffizienten.  Jede Koordinate liefert eine 2D-Zeilenmenge
W_i im (F_p^n)^*.

Fuer n = 6 bilden die W_i einen Pseudo-Bogen in F_p^6 (je drei direkt).
Ein K-Block ist die Menge der W_i, die unter einer eingebetteten
Koerperstruktur J (Rechtsmultiplikation) invariant sind.  Exakte Zaehlung:
Jeder Block mit >= 3 Elementen enthaelt ein Ankertripel (W1,W2,W3); in deren
Koordinaten hat jede Struktur die Form diag(J1,J2,J3), und J1 durchlaeuft
einen festen Erzeuger jedes der p(p-1)/2 Teilkoerper von M_2(F_p).  Fuer jede
weitere Komponente {(x, xA, xB)} ist sie genau dann invariant, wenn
(J2, J3) = (A^-1 J1 A, B^-1 J1 B); Gruppierung nach diesem Schluessel liefert
die exakten Bloecke.  Dies ist nicht Dots Viererrahmen-Verfahren
(Kommutatoren nichtskalarer Graphen), sondern Dreieranker plus Konjugation.
"""
import random
import sys
from itertools import combinations
from math import comb
from gfq import Fq2, rank_mod, inv_mod


def nonreal_reps(F):
    seen, reps = set(), []
    for a in F.elems:
        if F.is_real(a) or a in seen:
            continue
        seen.add(a)
        seen.add(F.frob(a))
        reps.append(a)
    return reps


def hermite_components(p, n):
    """Liste (Name, 2 x n Matrix ueber F_p)."""
    F = Fq2(p)
    comps = []
    for a in nonreal_reps(F):
        powers = [F.pw(a, i) for i in range(n)]
        re = [x[0] for x in powers]
        im = [x[1] for x in powers]
        comps.append((("c", a), [re, im]))
    for t in range(p):
        val = [pow(t, i, p) if i else 1 for i in range(n)]
        der = [(i * pow(t, i - 1, p)) % p if i else 0 for i in range(n)]
        comps.append((("r", t), [val, der]))
    top = [[1 if i == n - 1 else 0 for i in range(n)],
           [1 if i == n - 2 else 0 for i in range(n)]]
    comps.append((("oo",), top))
    return comps


def check_dd(p, comps, k):
    """je k Komponenten direkt (Rang 2k)."""
    n = len(comps[0][1][0])
    bad = 0
    tot = 0
    for idx in combinations(range(len(comps)), k):
        rows = [r for i in idx for r in comps[i][1]]
        tot += 1
        if rank_mod(rows, p) != 2 * k:
            bad += 1
    return tot, bad


def field_generators(p):
    gens = {}
    inv2 = pow(2, p - 2, p)
    for a in range(p):
        for b in range(p):
            for c in range(p):
                d = (-a) % p  # spurfrei
                det = (a * d - b * c) % p
                if any((x * x + det) % p == 0 for x in range(p)):
                    continue
                M = (a, b, c, d)
                k = next(v for v in M if v)
                ki = pow(k, p - 2, p)
                key = tuple(v * ki % p for v in M)
                gens.setdefault(key, M)
    return list(gens.values())


def m2mul(A, B, p):
    return ((A[0] * B[0] + A[1] * B[2]) % p, (A[0] * B[1] + A[1] * B[3]) % p,
            (A[2] * B[0] + A[3] * B[2]) % p, (A[2] * B[1] + A[3] * B[3]) % p)


def m2inv(A, p):
    det = (A[0] * A[3] - A[1] * A[2]) % p
    if det == 0:
        return None
    di = pow(det, p - 2, p)
    return (A[3] * di % p, (-A[1]) * di % p, (-A[2]) * di % p, A[0] * di % p)


def all_blocks(p, mats):
    """mats: Liste von 2 x 6 Matrizen. Liefert Menge aller Bloecke (>= 4)."""
    gens = field_generators(p)
    N = len(mats)
    blocks = set()
    best = 3
    for tri in combinations(range(N), 3):
        P = [r for i in tri for r in mats[i]]
        Pinv = inv_mod(P, p)
        if Pinv is None:
            raise RuntimeError("Anker nicht direkt")
        graphs = []
        for j in range(N):
            if j in tri:
                continue
            Wc = [[sum(a * b for a, b in zip(row, col)) % p for col in zip(*Pinv)]
                  for row in mats[j]]
            M1 = (Wc[0][0], Wc[0][1], Wc[1][0], Wc[1][1])
            M2 = (Wc[0][2], Wc[0][3], Wc[1][2], Wc[1][3])
            M3 = (Wc[0][4], Wc[0][5], Wc[1][4], Wc[1][5])
            M1i = m2inv(M1, p)
            A = m2mul(M1i, M2, p)
            B = m2mul(M1i, M3, p)
            Ai, Bi = m2inv(A, p), m2inv(B, p)
            if Ai is None or Bi is None:
                raise RuntimeError("Graph nicht invertierbar")
            graphs.append((j, A, Ai, B, Bi))
        for J in gens:
            groups = {}
            for (j, A, Ai, B, Bi) in graphs:
                key = (m2mul(m2mul(Ai, J, p), A, p), m2mul(m2mul(Bi, J, p), B, p))
                groups.setdefault(key, []).append(j)
            for g in groups.values():
                if len(g) >= 1:
                    blk = frozenset(tri) | frozenset(g)
                    blocks.add(blk)
                    best = max(best, len(blk))
    return best, blocks


def conic_components(p, count, seed):
    """K-Geraden K(1,t,t^2) als 2D-Unterraeume von F_p^6: positive Kontrolle."""
    F = Fq2(p)
    rng = random.Random(seed)
    ts = F.elems[:]
    rng.shuffle(ts)
    ts = ts[:count]
    mats = []
    for t in ts:
        v = (F.one, t, F.mul(t, t))
        rows = []
        for lam in (F.one, (0, 1)):
            w = [F.mul(lam, c) for c in v]
            rows.append([x for c in w for x in c])
        mats.append(rows)
    return mats


def main():
    for p in (5, 7):
        q = p * p
        comps10 = hermite_components(p, 10)
        n10 = len(comps10)
        if p == 7 or "--voll" in sys.argv:
            tot, bad = check_dd(p, comps10, 5)
            print(f"p={p}: Grad<10, {n10} Spalten, Fuenfertupel {tot}, nicht direkt {bad}")
        comps = hermite_components(p, 6)
        mats = [c[1] for c in comps]
        tot, bad = check_dd(p, comps, 3)
        print(f"p={p}: Grad<6, {len(comps)} Komponenten, Dreiertupel {tot}, "
              f"nicht direkt {bad}")
        best, blocks = all_blocks(p, mats)
        big = [b for b in blocks if len(b) >= 4]
        hist = {}
        for b in big:
            hist[len(b)] = hist.get(len(b), 0) + 1
        print(f"p={p}: maximaler K-Block in der vollen Liste ({len(comps)}) = {best}; "
              f"Bloecke >= 4 nach Groesse {dict(sorted(hist.items()))}")
        print(f"  analytische Schranke max(6,(p+5)/2) = {max(6, (p + 5) // 2)}")
        names = [c[0] for c in comps]
        nonreal = [i for i, nm in enumerate(names) if nm[0] == "c"]
        res = {}
        for a, b in combinations(nonreal, 2):
            keep = set(range(len(comps))) - {a, b}
            mx = max(len(B & keep) for B in big)
            res[mx] = res.get(mx, 0) + 1
        print(f"  alle {comb(len(nonreal), 2)} Fastebenen (zwei nichtreelle Klassen "
              f"gestrichen, {len(comps) - 2} Komponenten): Maximalblock -> Anzahl {res}")
        # Dots Wahl: erste drei nichtreelle Vertreter, T = {7,8,9} bei p = 7
        T = nonreal[:3]
        for a, b in combinations(T, 2):
            keep = set(range(len(comps))) - {a, b}
            mx = max(len(B & keep) for B in big)
            print(f"  Fastebene ohne {names[a]}, {names[b]}: Maximalblock {mx}")
        # Lage der maximalen Bloecke
        tops = [B for B in big if len(B) == best]
        kinds = {}
        for B in tops:
            k = (sum(names[i][0] == "c" for i in B), sum(names[i][0] == "r" for i in B),
                 sum(names[i][0] == "oo" for i in B))
            kinds[k] = kinds.get(k, 0) + 1
        print(f"  Maximalbloecke {len(tops)}, Typ (nichtreell, reell, oo) -> Anzahl "
              f"{dict(sorted(kinds.items()))}")
    # Positive Kontrollen
    for p, cnt in ((5, 25), (7, 14)):
        mats = conic_components(p, cnt, 3)
        best, _ = all_blocks(p, mats)
        print(f"Kontrolle Kegelschnitt p={p}: {len(mats)} K-lineare Komponenten, gefunden {best}")
    # gepflanzte Kontrolle: 8 Kegelschnittkomponenten + 4 zufaellige
    # Nicht-K-Geraden (Pseudo-Bogen-Eigenschaft fuer alle Tripel geprueft)
    p = 7
    rng = random.Random(11)
    mats = conic_components(p, 8, 5)
    Jstd = [[0] * 6 for _ in range(6)]  # Rechtsmultiplikation mit w
    F = Fq2(p)
    for k in range(3):
        Jstd[2 * k][2 * k + 1] = 1
        Jstd[2 * k + 1][2 * k] = F.r
    def invariant(W):
        WJ = [[sum(W[i][l] * Jstd[l][c] for l in range(6)) % p for c in range(6)]
              for i in range(2)]
        return rank_mod(W + WJ, p) == 2
    planted = 0
    while planted < 4:
        W = [[rng.randrange(p) for _ in range(6)] for _ in range(2)]
        if rank_mod(W, p) < 2 or invariant(W):
            continue
        if all(rank_mod(W + mats[i] + mats[j], p) == 6
               for i, j in combinations(range(len(mats)), 2)):
            mats.append(W)
            planted += 1
    std = frozenset(i for i, W in enumerate(mats) if invariant(W))
    best, blocks = all_blocks(p, mats)
    print(f"Kontrolle gepflanzt p=7: {len(mats)} Komponenten, J_std-invariant {len(std)}, "
          f"J_std-Block unter den gefundenen: {std in blocks}, Maximum {best}")

if __name__ == "__main__":
    main()
