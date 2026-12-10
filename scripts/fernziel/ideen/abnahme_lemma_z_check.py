"""Abnahme LEMMA-Z (Fable, Gegenlese ChatGPT 10.12.2026): eigene Nachprüfung (Prüfer: Claude).

A) Dreibein (Fable §2.2), eigene Umsetzung: q = 4..12, 2 <= m <= q/2: lochfrei, q+m-1 Punkte,
   je Orientierung genau eine Fläche mit m Punkten (Teilpermutation), sonst Singletons,
   keine Gerade doppelt, jede leere Gitterzelle der drei schweren Flächen hat im Würfel Typ 2.
B) Kopplungsidentität (★) am Paritätszeugen ohne Ursprung, q = 3: beide Seiten direkt gezählt.
Aufruf: python3 -I abnahme_lemma_z_check.py
"""
from itertools import product, combinations
from collections import defaultdict


def dreibein(q, m):
    A = list(range(1, m + 1))
    rest_x = [x for x in range(q) if x not in A]
    a = rest_x[:m]
    b = [y for y in range(q) if y not in A and y != 0][:m - 1]
    T = {(k, k, 0) for k in A} | {(a[s - 1], 0, s) for s in range(1, m + 1)}
    T |= {(a[0], b[r - 1], m + r) for r in range(1, m)}
    xs = [x for x in rest_x if x not in a]
    ys = [y for y in range(q) if y not in A and y != 0 and y not in b]
    T |= set(zip(xs, ys, range(2 * m, q)))
    return T


def pruefe_dreibein(q, m):
    T = dreibein(q, m)
    assert len(T) == q + m - 1
    lines = [defaultdict(int) for _ in range(3)]
    for p in T:
        for c in range(3):
            lines[c][tuple(p[k] for k in range(3) if k != c)] += 1
    assert all(v == 1 for L in lines for v in L.values())  # keine Gerade doppelt
    for c in range(3):  # Fläche c = Koordinate c fest
        groessen = sorted(sum(1 for p in T if p[c] == v) for v in range(q))
        assert groessen == [1] * (q - 1) + [m], (q, m, c, groessen)
        v = next(v for v in range(q) if sum(1 for p in T if p[c] == v) == m)
        F = [p for p in T if p[c] == v]
        i, j = [k for k in range(3) if k != c]
        for x in {p[i] for p in F}:
            for y in {p[j] for p in F}:
                z = [0, 0, 0]; z[i], z[j], z[c] = x, y, v
                z = tuple(z)
                if z in T:
                    continue
                typ = sum(1 for e in range(3) if tuple(z[k] for k in range(3) if k != e) in lines[e])
                assert typ == 2, (q, m, z, typ)
    return True


def stern_identitaet(q=3):
    n = q + 2
    S = {p for p in product(range(q), repeat=n) if sum(p) % q == 0} - {(0,) * n}
    faces = defaultdict(list)
    for p in S:
        for ij in combinations(range(n), 2):
            faces[ij, tuple(p[k] for k in range(n) if k not in ij)].append(p)
    assert len(faces) == (n * (n - 1) // 2) * q ** q
    voll = {key for key, G in faces.items() if len(G) == q and all(len({p[i] for p in G}) == q for i in key[0])}
    links = 0
    for (ij, fix) in voll:
        p0 = faces[ij, fix][0]
        for c in range(n):
            if c in ij:
                continue
            for a, b in [(ij[0], ij[1]), (ij[1], ij[0])]:
                kl = tuple(sorted((a, c)))
                for y in range(q):
                    key = kl, tuple(y if k == b else p0[k] for k in range(n) if k not in kl)
                    if key not in voll:
                        links += len(faces[key]) - 1
    rechts = 0
    for p in S:
        for i in range(n):
            D = lam = 0
            for j in range(n):
                if j == i:
                    continue
                key = tuple(sorted((i, j))), tuple(p[k] for k in range(n) if k not in (i, j))
                if key in voll:
                    D += 1
                else:
                    lam += len(faces[key]) - 1
            rechts += D * lam
    return len(S), len(voll), links, rechts


if __name__ == "__main__":
    faelle = [(q, m) for q in range(4, 13) for m in range(2, q // 2 + 1)]
    print("Dreibein:", sum(pruefe_dreibein(q, m) for q, m in faelle), "von", len(faelle), "Fällen bestanden (q = 4..12)")
    print("(★) q=3 Parität ohne Ursprung: #S, #voll, links, rechts =", stern_identitaet(3))
