"""Pruefung von Satz G (Zwei-Blatt-Modell, Kneser) an Zufallsbeispielen, nur Standardbibliothek.

C = ker H, H = (2 x q) mit paarweise unabhaengigen Spalten (1, t): lineares exaktes OA(Q; q-2, q, q).
T = A1 u A2 mit A1 = C \\ B, A2 subset y0 + C. Y0 = Vektoren vom Gewicht <= 2 in y0 + C.
Geprueft (q = 5 vollstaendig gegen alle 2-Flaechen, q = 7 ueber die Aequivalenz aus Lemma G1):
  (G1) T blockierend  <=>  A2 enthaelt B + Y0
  (G2) c_T >= |B + Y0| - |B|
  (G3) Kneser: |B + Y0| >= |B + H| + |Y0 + H| - |H|, H = Stabilisator von B + Y0
  (G4) falls c_T < min(p q, |Y0| - q): T' = (C \\ (B + H)) u (B + Y0) ist exakt und blockierend, M(T) <= c_T
"""
import itertools
import random
import sys

from gf import GF
from graphs import matching_size


def code(F):
    q = F.q
    H = [(1, t) for t in range(q)]
    C = []
    for x in itertools.product(range(q), repeat=q):
        s0 = s1 = 0
        for xi, (a, b) in zip(x, H):
            s0 = F.add[s0][F.mul[xi][a]]
            s1 = F.add[s1][F.mul[xi][b]]
        if s0 == 0 and s1 == 0:
            C.append(x)
    assert len(C) == q ** (q - 2)
    return C


def vadd(F, x, y):
    return tuple(F.add[a][b] for a, b in zip(x, y))


def vneg(F, x):
    return tuple(F.neg[a] for a in x)


def gewicht(x):
    return sum(1 for a in x if a)


def stabilisator(F, C, S):
    S = set(S)
    s0 = next(iter(S))
    kand = {vadd(F, s, vneg(F, s0)) for s in S}
    return [h for h in kand if h in set(C) and all(vadd(F, s, h) in S for s in S)]


def blockiert_alle(F, T):
    q = F.q
    Tset = set(T)
    for i, j in itertools.combinations(range(q), 2):
        rest = [k for k in range(q) if k not in (i, j)]
        for r in itertools.product(range(q), repeat=q - 2):
            x = [0] * q
            for k, v in zip(rest, r):
                x[k] = v
            gef = False
            for a in range(q):
                for b in range(q):
                    x[i], x[j] = a, b
                    if tuple(x) in Tset:
                        gef = True
                        break
                if gef:
                    break
            if not gef:
                return False
    return True


def matching_T(F, T):
    q = F.q
    idx = {x: n for n, x in enumerate(T)}
    adj = [[] for _ in T]
    for n, x in enumerate(T):
        for i, j in itertools.combinations(range(q), 2):
            for a in range(1, q):
                for b in range(1, q):
                    y = list(x)
                    y[i] = F.add[y[i]][a]
                    y[j] = F.add[y[j]][b]
                    m = idx.get(tuple(y))
                    if m is not None and m > n:
                        adj[n].append(m)
                        adj[m].append(n)
    return matching_size(len(T), adj)[0]


def lauf(q, faelle, seed, voll):
    F = GF(q)
    rng = random.Random(seed)
    C = code(F)
    Cset = set(C)
    Q = len(C)
    zaehl = {"faelle": 0, "nah": 0, "nahB": 0}
    for _ in range(faelle):
        y0 = tuple(rng.randrange(q) for _ in range(q))
        if y0 in Cset:
            continue
        Y0 = sorted({vadd(F, y0, c) for c in C if gewicht(vadd(F, y0, c)) <= 2})
        art = rng.randrange(3)
        if art == 0:
            B = rng.sample(C, rng.randrange(0, 4))
        elif art == 1:   # B = Nebenklasse einer Untergruppe der Ordnung q (Gerade im Code)
            g = rng.choice(C[1:])
            b0 = rng.choice(C)
            B = [vadd(F, b0, tuple(F.mul[t][a] for a in g)) for t in range(q)]
        else:
            B = []
        Bset = set(B)
        BY = {vadd(F, b, y) for b in B for y in Y0}
        extra = rng.sample([vadd(F, y0, c) for c in C], rng.randrange(0, 3))
        A2 = BY | set(extra)
        T = [c for c in C if c not in Bset] + sorted(A2)
        c_T = len(T) - Q
        # (G1)
        if voll:
            assert blockiert_alle(F, T)
            if BY:
                weg = next(iter(BY - set(extra))) if BY - set(extra) else None
                if weg is not None:
                    assert not blockiert_alle(F, [t for t in T if t != weg])
        # (G2)
        assert c_T >= len(BY) - len(B)
        # (G3)
        if B:
            Hs = stabilisator(F, C, BY)
            Hset = set(Hs)
            BH = {vadd(F, b, h) for b in B for h in Hs}
            YH = {vadd(F, y, h) for y in Y0 for h in Hs}
            assert len(BY) >= len(BH) + len(YH) - len(Hs)
        else:
            Hs, BH = [tuple([0] * q)], set()
        # (G4)
        if c_T < min(F.p * q, len(Y0) - q):
            Tp = [c for c in C if c not in BH] + sorted(BY)
            assert len(Tp) == Q and set(Tp) <= set(T)
            if voll:
                assert blockiert_alle(F, Tp)
                assert matching_T(F, T) <= c_T
            zaehl["nah"] += 1
            zaehl["nahB"] += bool(B)
        zaehl["faelle"] += 1
    return zaehl


if __name__ == "__main__":
    seed = int(sys.argv[1]) if len(sys.argv) > 1 else 1
    z = lauf(5, 60, seed, True)
    print("q=5 (alle 2-Flaechen geprueft): %d Faelle, davon %d im Bereich von (G4) (%d mit B nicht leer); G1-G4 ok" % (z["faelle"], z["nah"], z["nahB"]))
    z = lauf(7, 40, seed, False)
    print("q=7 (G2, G3, G4-Exaktheit): %d Faelle, davon %d im Bereich von (G4) (%d mit B nicht leer); ok" % (z["faelle"], z["nah"], z["nahB"]))
    print("kneser.py ok")
