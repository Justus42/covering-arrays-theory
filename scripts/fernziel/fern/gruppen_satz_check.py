#!/usr/bin/env python3
"""Zeugenfilter zu Satz G (Auftrag IDEEN-FERN, 08.12.2026). Exakt, nur Standardbibliothek (+ gruppen_sonde.py fuer die Tafeln).

G1 (jede Teilmenge S jeder Gruppe): |S S| <= (q^2 + q + delta_2(S)) / 2,
     delta_2 = #{(x,y) in S^2 : y^-1 x y nicht in S und x y x^-1 nicht in S}.
G2 (S b S = G fuer alle b): 2|G| <= Summe_{a,b in S} sq(a^-1 b) + #{g : (a g)^2 = 1 fuer ein a in S}.
G3 (S b S = G fuer alle b, N abelsch vom Index 2): |G| <= 2 |S n N| |S \\ N| <= q^2/2.
Teil 1: G1 auf Zufallsmengen (fester Seed) in zehn Gruppen. Teil 2: alle Loesungen S (1 in S) kleiner Gruppen, vollstaendig;
G2 an jeder Loesung, G3 an jeder Loesung in Gruppen mit abelscher Untergruppe vom Index 2 (alle solchen Untergruppen).
Teil 3: SL(2,3), q = 7: alle Loesungen, kleinster Schlupf von G1 und G2.
Aufruf (Repo-Wurzel): python3 scripts/fernziel/fern/gruppen_satz_check.py > docs/fernziel/fern/gruppen_satz_check.txt
"""
import itertools
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gruppen_sonde import affine2, matgroup, metacyclic, times2, check_group  # noqa: E402


def prep(T):
    M = len(T)
    inv = [next(b for b in range(M) if T[a][b] == 0) for a in range(M)]
    sq = [0] * M
    for h in range(M):
        sq[T[h][h]] += 1
    invol = [i for i in range(M) if T[i][i] == 0]
    return inv, sq, invol


def g1(T, inv, S):
    q, Sset = len(S), set(S)
    SS = {T[x][y] for x in S for y in S}
    d12 = sum(1 for x in S for y in S if T[T[inv[y]][x]][y] not in Sset and T[T[x][y]][inv[x]] not in Sset)
    return len(SS), (q * q + q + d12) / 2


def g2(T, inv, sq, invol, S):
    wsum = sum(sq[T[inv[a]][b]] for a in S for b in S)
    diag = len({T[inv[a]][i] for a in S for i in invol})
    return wsum + diag


def solutions(T, q):
    M = len(T)
    bit = [1 << g for g in range(M)]
    full = (1 << M) - 1
    for rest in itertools.combinations(range(1, M), q - 1):
        S = (0,) + rest
        ok = True
        for b in range(M):
            m = 0
            for x in S:
                row = T[T[x][b]]
                for y in S:
                    m |= bit[row[y]]
            if m != full:
                ok = False
                break
        if ok:
            yield S


def abelian_index2(T):
    """Alle abelschen Untergruppen vom Index 2 (als Kerne von Homomorphismen auf Z_2, ueber Erzeugte Untergruppen gesucht)."""
    M = len(T)
    res = []
    seen = set()
    for a in range(M):
        for b in range(M):
            H = {0}
            frontier = [0]
            while frontier:
                x = frontier.pop()
                for g in (a, b):
                    y = T[x][g]
                    if y not in H:
                        H.add(y)
                        frontier.append(y)
            key = frozenset(H)
            if len(H) * 2 == M and key not in seen:
                seen.add(key)
                if all(T[x][y] == T[y][x] for x in H for y in H):
                    res.append(H)
    return res


def main():
    rng = random.Random(20261208)
    groups = [("S3=D3", metacyclic(3, 2, 2)), ("D4", metacyclic(4, 2, 3)), ("Q8=Z4.Z2", None), ("D5", metacyclic(5, 2, 4)),
              ("D6", metacyclic(6, 2, 5)), ("A4", affine2(2, 3)), ("D7", metacyclic(7, 2, 6)), ("Z7:Z3", metacyclic(7, 3, 2)),
              ("D8", metacyclic(8, 2, 7)), ("Z8:Z2 (k=3)", metacyclic(8, 2, 3)), ("Z8:Z2 (k=5)", metacyclic(8, 2, 5)),
              ("Z4:Z4", metacyclic(4, 4, 3)), ("Z5:Z4", metacyclic(5, 4, 2)), ("Dic5=Z5:Z4 (k=4)", metacyclic(5, 4, 4)),
              ("D9", metacyclic(9, 2, 8)), ("D10", metacyclic(10, 2, 9)), ("SL(2,3)", matgroup(3, True)), ("S4~GL(2,3)/Z", None),
              ("AGL(1,7)", metacyclic(7, 6, 3)), ("GL(2,3)", matgroup(3, False)), ("F8:C7", affine2(3, 7)), ("F16:C3", affine2(4, 3))]
    # Q8 als Matrizen in SL(2,3): Untergruppe der Elemente der Ordnung 1, 2, 4
    Tsl = matgroup(3, True)

    def order(T, g):
        x, n = g, 1
        while x != 0:
            x, n = T[x][g], n + 1
        return n
    q8 = [g for g in range(24) if order(Tsl, g) in (1, 2, 4)]
    idx = {g: i for i, g in enumerate(q8)}
    Tq8 = [[idx[Tsl[a][b]] for b in q8] for a in q8]
    groups = [(n, T) for n, T in groups if T is not None or n.startswith("Q8")]
    groups = [(n, T if T is not None else Tq8) for n, T in groups]
    print("# Teil 1: G1 auf Zufallsmengen (je Gruppe und q = 2..min(|G|,12): 300 Mengen); Verstoesse muessen 0 sein")
    for name, T in groups:
        check_group(T)
        M = len(T)
        inv, sq, invol = prep(T)
        viol, tight, tot = 0, 0, 0
        for q in range(2, min(M, 12) + 1):
            for _ in range(300):
                S = rng.sample(range(M), q)
                a, b = g1(T, inv, S)
                tot += 1
                viol += a > b
                tight += a == int(b)
        print("G=%s |G|=%d: %d Mengen, Verstoesse G1: %d, Gleichheit: %d" % (name, M, tot, viol, tight))
    print("# Teil 2: alle Loesungen S (1 in S, S b S = G fuer alle b), vollstaendig; G2 und G3")
    for name, T in groups:
        M = len(T)
        if M > 20:
            continue
        inv, sq, invol = prep(T)
        ab2 = abelian_index2(T)
        for q in range(2, M + 1):
            if q * q - q + 1 < M:
                continue
            from math import comb
            if comb(M - 1, q - 1) > 200000:
                break
            nsol, v2, v3, slack2, best3 = 0, 0, 0, None, None
            for S in solutions(T, q):
                nsol += 1
                r = g2(T, inv, sq, invol, S)
                v2 += 2 * M > r
                slack2 = r - 2 * M if slack2 is None else min(slack2, r - 2 * M)
                for N in ab2:
                    al = sum(1 for x in S if x in N)
                    v3 += M > 2 * al * (q - al)
                    best3 = 2 * al * (q - al) - M if best3 is None else min(best3, 2 * al * (q - al) - M)
            if nsol or q * (q + 1) // 2 < M or (ab2 and q * q < 2 * M):
                print("G=%s |G|=%d q=%d (q(q+1)/2=%d, q^2/2=%.1f): Loesungen=%d | G2-Verstoesse=%d kleinster Schlupf=%s | abelsche Index-2-Untergruppen=%d G3-Verstoesse=%d kleinster Schlupf=%s" % (
                    name, M, q, q * (q + 1) // 2, q * q / 2, nsol, v2, slack2, len(ab2), v3, best3))
            if nsol and q * q >= 2 * M + 8:
                break
    print("# Teil 3: SL(2,3), q = 7, alle Loesungen")
    T = matgroup(3, True)
    inv, sq, invol = prep(T)
    nsol, s1, s2 = 0, None, None
    for S in solutions(T, 7):
        nsol += 1
        a, b = g1(T, inv, S)
        r = g2(T, inv, sq, invol, S)
        s1 = b - a if s1 is None else min(s1, b - a)
        s2 = r - 48 if s2 is None else min(s2, r - 48)
    print("SL(2,3) q=7: Loesungen=%d | kleinster Schlupf G1 (Schranke - |SS|)=%s | kleinster Schlupf G2 (rechte Seite - 2|G|)=%s" % (nsol, s1, s2))


if __name__ == "__main__":
    main()
