"""Abnahme G (M3P, Projektionsmengen), Claude 08.12.2026. Eigene Neuimplementierung.

1. Alternative OOO-Bauart (G §2.2): x_i = 3 b_i + c_i, c = aeusseres Tripel (Permutationen von
   (0,1,1), (0,2,2)) mit Residuenverschiebung, b in T (innere Menge mod r). Pruefe fuer jedes s:
   lochfrei, |S| = q(q+1), jede Ebene (q+1, 2r, 2r) mit Projektionen genau Q(s+u) auf beiden Achsen.
   Eigene Formulierung: Punkt (x,y,z) mit Residuen a_i = x_i mod 3; verlangt a_i + a_j + s != 0
   fuer die Projektionen; wir bauen ueber c_i = a_i + 2s und pruefen nur das Ergebnis.
2. G1: transitive Leerrelation in P (C §2) fuer q = 9, 15, 21; Packungsungleichung 1+2h <= 9.
3. Leergeraden-Gegenbeispiel aus G §2.2 (s = 0, Tripel mit genau zwei leeren Geraden).
"""
from itertools import product, permutations
from collections import Counter


def dense_alt(q, s):
    r = q // 3
    D = set(range((r + 1) // 2))
    T = {(x, y, (-x - y) % r) for x in range(r) for y in range(r)}
    T |= {(x, y, (1 - x - y) % r) for x in range(r) for y in range(r) if (x - y) % r in D}
    outer = set(permutations((0, 1, 1))) | set(permutations((0, 2, 2)))
    S = set()
    for c in outer:
        a = [(ci - 2 * s) % 3 for ci in c]           # c_i = a_i + 2s  =>  a_i = c_i - 2s
        for b in T:
            S.add(tuple(3 * b[i] + a[i] for i in range(3)))
    return S


def faces(S, q):
    for i in range(3):
        j, k = [t for t in range(3) if t != i]
        for u in range(q):
            H = [(p[j], p[k]) for p in S if p[i] == u]
            yield i, u, H


def check_alt(q):
    r = q // 3
    bad = 0
    for s in range(q):
        S = dense_alt(q, s)
        if len(S) != q * (q + 1):
            bad += 1
        for i, u, H in faces(S, q):
            Q = {x for x in range(q) if (s + u + x) % 3 != 0}
            A = {p[0] for p in H}; B = {p[1] for p in H}
            deg = Counter(p[0] for p in H)
            ok = (len(H) == q + 1 and A == Q and B == Q and len(Q) == 2 * r and
                  Counter(deg[x] for x in range(q)) == Counter({2: r + 1, 1: r - 1, 0: r}))
            bad += not ok
    return bad


def P_C(q):
    D = [u for u in range(q) if u % 3]
    U = [u for u in D if u % 3 == 1] + [2]
    L = {(u, 2 * u % q) for u in D} | {(u, (2 * u + 3) % q) for u in U}
    return {(x, (x + u) % q, (x + v) % q) for x in range(q) for u, v in L}


def empties(S, q):
    pr = [{tuple(p[j] for j in range(3) if j != i) for p in S} for i in range(3)]
    cnt = Counter()
    for p in product(range(q), repeat=3):
        e = sum(tuple(p[j] for j in range(3) if j != i) not in pr[i] for i in range(3))
        cnt[e] += 1
    return cnt


if __name__ == "__main__":
    for q in (9, 15, 21):
        print(f"q={q}: alt. OOO-Bauart, Abweichungen ueber alle s und 3q Ebenen: {check_alt(q)}")
        print(f"  P aus C: Leergeradenzahlen je Wuerfelpunkt {dict(sorted(empties(P_C(q), q).items()))} (2 darf nicht vorkommen)")
        print(f"  alt. Bauart s=0: {dict(sorted(empties(dense_alt(q, 0), q).items()))} (2 kommt vor: G1 umgangen)")
        h = q - 1
        print(f"  G1: h={h}, 1+2h={1 + 2 * h} > 9: {1 + 2 * h > 9}")
    # G1-Packung exakt: 3^(h-2) Bloecke * (1+2h) r^h <= q^h  <=>  1+2h <= 9
    for h in range(2, 12):
        r = 3
        lhs = 3 ** (h - 2) * (1 + 2 * h) * r ** h; rhs = (3 * r) ** h
        assert (lhs <= rhs) == (1 + 2 * h <= 9)
    print("G1-Packungsungleichung fuer h = 2..11 (r = 3) gleichwertig mit 1+2h <= 9: ok")
