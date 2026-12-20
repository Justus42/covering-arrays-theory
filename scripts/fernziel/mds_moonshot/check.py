#!/usr/bin/env python3
"""Kontrollen zu docs/fernziel/R4_MDS_MOONSHOT_FABLE.md (nur Standardbibliothek).

Teil 1: Tangentenlemma (Lemma T) an den Codes E = [q+1, q-2, 4]_q (Dual des
        doppelt erweiterten RS-Codes), q = 4, 5, 7, 8, 9: Verteilung der Zahl u(y)
        der ungepaarten Koordinaten und die Momente E[u], E[u(u-2)].
        q = 5 zusaetzlich ohne Syndrome (alle 5^6 Woerter, direkte Abstaende).
Teil 2: Gleichheitsfall der Segre-Abzaehlung (Satz A') am RS-Code [q+1, 4]_q,
        q = 5, 7: jede Zeile, die in genau einer der zwei festgehaltenen Spalten
        abweicht, liefert einen Bogen; die Einschraenkungen auf P sind paarweise
        verschieden; Anzahl = 2 q^2 (q-1).
Teil 3: Momente der Restgraphen fuer einen hypothetischen (q+2, q^(q-2), 5)-Code
        (exakte Bruchrechnung der Formeln aus Abschnitt 3.4).
"""
from fractions import Fraction
from itertools import product, combinations
from math import comb
from collections import Counter

def gf(q):
    """Additions- und Multiplikationstabelle von F_q fuer q in {4,5,7,8,9}."""
    if q in (5, 7):
        add = [[(a + b) % q for b in range(q)] for a in range(q)]
        mul = [[(a * b) % q for b in range(q)] for a in range(q)]
        return add, mul
    p, m, mod = {4: (2, 2, [1, 1, 1]), 8: (2, 3, [1, 1, 0, 1]), 9: (3, 2, [1, 0, 1])}[q]
    # mod: Koeffizienten (niedrig -> hoch) eines irreduziblen normierten Polynoms
    def to(v):
        return [(v // p**i) % p for i in range(m)]
    def fr(c):
        return sum(c[i] * p**i for i in range(m))
    add = [[fr([(x + y) % p for x, y in zip(to(a), to(b))]) for b in range(q)] for a in range(q)]
    def mulp(a, b):
        A, B = to(a), to(b)
        r = [0] * (2 * m - 1)
        for i in range(m):
            for j in range(m):
                r[i + j] = (r[i + j] + A[i] * B[j]) % p
        for d in range(2 * m - 2, m - 1, -1):
            c = r[d]
            if c:
                for i in range(m + 1):
                    r[d - m + i] = (r[d - m + i] - c * mod[i]) % p
        return fr(r[:m])
    mul = [[mulp(a, b) for b in range(q)] for a in range(q)]
    return add, mul

def lemma_T(q):
    add, mul = gf(q)
    neg = [next(b for b in range(q) if add[a][b] == 0) for a in range(q)]
    cols = [(1, x, mul[x][x]) for x in range(q)] + [(0, 0, 1)]
    n = q + 1
    def sm(c, v):
        return tuple(mul[c][t] for t in v)
    def ad(v, w):
        return tuple(add[a][b] for a, b in zip(v, w))
    zero = (0, 0, 0)
    mult1 = {sm(c, h) for h in cols for c in range(1, q)}           # Abstand 1
    pairs = {}
    for i, j in combinations(range(n), 2):
        for c in range(1, q):
            for d in range(1, q):
                pairs.setdefault(ad(sm(c, cols[i]), sm(d, cols[j])), set()).add((i, j))
    dist = Counter()
    for s in product(range(q), repeat=3):
        if s == zero or s in mult1:
            continue
        M = pairs.get(s, set())
        used = [x for pr in M for x in pr]
        assert len(used) == len(set(used)), "Paare nicht disjunkt"
        dist[n - 2 * len(M)] += 1
    tot = sum(dist.values())
    assert tot == q * q * (q - 1)
    Eu = Fraction(sum(u * c for u, c in dist.items()), tot)
    Euu = Fraction(sum(u * (u - 2) * c for u, c in dist.items()), tot)
    return dict(sorted(dist.items())), Eu, Euu

def lemma_T_direct(q=5):
    """q prim: alle Woerter, Abstaende direkt gezaehlt (ohne Syndrome)."""
    n = q + 1
    H = [[1] * q + [0], list(range(q)) + [0], [x * x % q for x in range(q)] + [1]]
    code = [v for v in product(range(q), repeat=n)
            if all(sum(h[i] * v[i] for i in range(n)) % q == 0 for h in H)]
    assert len(code) == q ** (q - 2)
    cs = set(code)
    # Woerter im Abstand <= 1
    near = set(cs)
    for c in code:
        for i in range(n):
            for s in range(q):
                if s != c[i]:
                    near.add(c[:i] + (s,) + c[i + 1:])
    # Paare (y, c) im Abstand 2
    M = {}
    for c in code:
        for i, j in combinations(range(n), 2):
            for s in range(q):
                if s == c[i]:
                    continue
                for t in range(q):
                    if t == c[j]:
                        continue
                    y = c[:i] + (s,) + c[i + 1:j] + (t,) + c[j + 1:]
                    M.setdefault(y, []).append((i, j))
    dist = Counter()
    cnt = 0
    for y in product(range(q), repeat=n):
        if y in near:
            continue
        cnt += 1
        prs = M.get(y, [])
        used = [x for pr in prs for x in pr]
        assert len(used) == len(set(used))
        dist[n - 2 * len(prs)] += 1
    assert cnt == len(code) * q * q * (q - 1)
    return dict(sorted(dist.items()))

def segre_gleichheit(q):
    """RS-Code [q+1,4]_q: Spalten x in F_q und unendlich (Leitkoeffizient)."""
    pts = list(range(q))
    rows = []
    for co in product(range(q), repeat=4):                # a0 + a1 x + a2 x^2 + a3 x^3
        rows.append(tuple(sum(co[k] * pow(x, k, q) for k in range(4)) % q for x in pts) + (co[3],))
    # Spalten 0 und 1 festhalten (Werte 0, 0); P = uebrige q-1 Spalten
    P = list(range(2, q + 1))
    N = [r for r in rows if r[0] == 0 and r[1] == 0]
    assert len(N) == q * q
    for a, b in combinations(N, 2):
        assert sum(a[p] == b[p] for p in P) <= 1
    typ = [r for r in rows if (r[0] == 0) != (r[1] == 0)]
    assert len(typ) == 2 * q * q * (q - 1)
    for r in typ:
        assert max(sum(r[p] == w[p] for p in P) for w in N) <= 2     # kein kollineares Tripel
    assert len({tuple(r[p] for p in P) for r in typ}) == len(typ)    # injektiv
    return len(N), len(typ)

def momente(q):
    q = Fraction(q)
    n = q + 2
    def C(a, k):
        r = Fraction(1)
        for i in range(k):
            r = r * (a - i) / (i + 1)
        return r
    X2 = C(n, 2) * (q - 1) ** 2
    Xd = q * (q - 1) * (q * q + 1) / 2
    S2 = 10 * C(n, 5) * (q - 1)
    Sd = C(n, 3) * (q - 1) ** 3 - S2
    SC2 = 15 * C(n, 5) * (q - 1) * (q - 2) + 10 * C(n, 6) * (q - 1) * (q - 5)
    K2, Kd = C(q, 2), C(n, 2)
    L2, Ld = X2 * K2 - 3 * S2, Xd * Kd - 3 * Sd
    ST2 = 2 * SC2 + S2 + Sd
    AB = 9 * ST2 - X2 * K2 ** 2 + 2 * K2 * L2 - Xd * Kd ** 2 + 2 * Kd * Ld
    return L2 / X2, Ld / Xd, AB / (X2 + Xd), (L2 ** 2 / X2 + Ld ** 2 / Xd) / (X2 + Xd)

def bereich_q7():
    """Zulaessiger Bereich von E[l^2] fuer q = 7 bei den Traegern {0,3,6} (X_2) und {0,3,6,9} (X_3)."""
    q = 7
    m2, md, zweites, _ = momente(q)
    X2 = comb(q + 2, 2) * (q - 1) ** 2
    Xd = q * (q - 1) * (q * q + 1) // 2
    w2 = Fraction(X2, X2 + Xd)
    def extrem(traeger, mittel):
        werte = []
        for i in traeger:
            for j in traeger:
                if i < j and i <= mittel <= j:
                    p = Fraction(j - mittel, j - i)
                    werte.append(p * i * i + (1 - p) * j * j)
        return min(werte), max(werte)
    lo2, hi2 = extrem([0, 3, 6], m2)
    lod, hid = extrem([0, 3, 6, 9], md)
    lo, hi = w2 * lo2 + (1 - w2) * lod, w2 * hi2 + (1 - w2) * hid
    assert lo <= zweites <= hi
    return float(lo), float(zweites), float(hi)

if __name__ == "__main__":
    print("Teil 1: Lemma T, Verteilung von u(y) ueber Y, E[u], E[u(u-2)]")
    for q in (4, 5, 7, 8, 9):
        d, Eu, Euu = lemma_T(q)
        assert Eu == Fraction(q + 1, q) and Euu == 0
        assert set(d) <= ({0, 2} if q % 2 else {1, q + 1})
        print(f"  q={q}: {d}  E[u]={Eu}  E[u(u-2)]={Euu}")
    print("  q=5 direkt (ohne Syndrome):", lemma_T_direct(5))
    print("Teil 2: Gleichheitsfall der Segre-Abzaehlung, RS [q+1,4]")
    for q in (5, 7):
        print(f"  q={q}: |N|, Zahl der Typ-Zeilen = {segre_gleichheit(q)}  (2q^2(q-1) = {2*q*q*(q-1)})")
    print("Teil 3: Mittel der Restgroesse auf X_2 und X_tief, zweites Moment, Cauchy-Schwarz-Minimum")
    for q in (5, 7, 9, 11, 13, 25):
        a, b, c, d = momente(q)
        print(f"  q={q}: {a}  {b} ~ {float(b):.4f}  E[l^2]={float(c):.4f}  CS={float(d):.4f}")
    lo, mid, hi = bereich_q7()
    print(f"  q=7: zulaessiger Bereich von E[l^2]: [{lo:.4f}, {hi:.4f}], Wert {mid:.4f}")
