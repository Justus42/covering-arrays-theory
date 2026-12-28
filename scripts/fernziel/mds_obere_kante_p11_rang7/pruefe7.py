#!/usr/bin/env python3
"""Unabhaengige Nachpruefung (nur Standardbibliothek) einiger Aussagen von quot7.c.

1. Paarbahnen (Erzeuger i->i+1, i->2i, Inversion) und Bahnnummer der Anker 3, 5.
2. U_odd(3): 384 Permutationen; Quotient W/U_odd: 1464 Klassen, Fasergroessen.
3. Deckung der 550 Ankerforderungen des Ankers 3 (bzw. 5) allein in U_odd(3).
4. Lemma Q (b): Stichprobe von Paaren, deren G-Ziel in U_odd liegt -> gleiche Klasse.
5. Die beiden Rang-7-Raeume U = {h1, h2}^perp aus der Dichte-Stichprobe: L in U, |P(U)|,
   U_odd(3) nicht in U, alle 550 Ankerforderungen gedeckt.
Aufruf: python3 -I pruefe7.py h1 h2 [h1 h2 ...]   (h als 11 Ziffern 0..A)
"""
import itertools
import random
import sys

P = 11
INV = [0] + [pow(i, P - 2, P) for i in range(1, P)]


def normal(z):
    c = z[0]
    z = [(v - c) % P for v in z]
    s = INV[z[1]]
    return tuple(v * s % P for v in z)


def main():
    perms = [(0, 1) + q for q in itertools.permutations(range(2, P))]
    index = {p: i for i, p in enumerate(perms)}
    n = len(perms)
    par = list(range(n))

    def find(x):
        while par[x] != x:
            par[x] = par[par[x]]
            x = par[x]
        return x

    for c, y in enumerate(perms):
        for g in range(3):
            if g == 0:
                z = [y[(i + 1) % P] for i in range(P)]
            elif g == 1:
                z = [y[2 * i % P] for i in range(P)]
            else:
                z = [0] * P
                for i in range(P):
                    z[y[i]] = i
            a, b = find(c), find(index[normal(z)])
            if a != b:
                if a < b:
                    par[b] = a
                else:
                    par[a] = b
    orb = [0] * n
    reps = []
    for c in range(n):
        if find(c) == c:
            orb[c] = len(reps)
            reps.append(c)
    for c in range(n):
        orb[c] = orb[find(c)]
    X = perms[0]

    def dot(u, v):
        return sum(a * b for a, b in zip(u, v)) % P

    nonorth = sum(1 for k in range(1, len(reps)) if dot(X, perms[reps[k]]))
    print(f"1. Paarbahnen {len(reps) - 1}, nichtorthogonal {nonorth}; Anker 3 = {perms[reps[3]]}, Anker 5 = {perms[reps[5]]}")

    def rel(u, v):
        w = [0] * P
        for i in range(P):
            w[u[i]] = v[i]
        return orb[index[tuple(w)]]

    # 2. Quotient
    def sig(z):
        return tuple((z[(3 + t) % P] + z[(3 - t) % P] - 2 * z[3]) % P for t in range(1, 6))

    def pnorm(s):
        f = next(i for i, v in enumerate(s) if v)
        l = INV[s[f]]
        return tuple(v * l % P for v in s), s[f]

    cls = {}
    odd = []
    fib = {}
    for c, z in enumerate(perms):
        s = sig(z)
        if not any(s):
            odd.append(c)
            cls[c] = None
        else:
            k, a = pnorm(s)
            cls[c] = (k, a)
            fib.setdefault(k, []).append(c)
    sizes = sorted(len(v) for v in fib.values())
    print(f"2. U_odd(3): {len(odd)} Permutationen; Klassen mit Permutationen {len(fib)}, Fasergroesse min {sizes[0]} max {sizes[-1]}")

    D = [(a, b) for a in range(P) for b in range(a + 1, P)]

    def nz(z, d):
        a, b = d
        e = (z[b] - z[a]) % P
        ie = INV[e]
        return tuple((v - z[a]) * ie % P for v in z)

    def comb(x, y, t):
        if t == 1:
            return tuple((u - v) % P for u, v in zip(x, y))
        return tuple(((1 - t) * u + t * v) % P for u, v in zip(x, y))

    def ok_vertex(c, k, Y):
        if c == 0 or c == reps[k]:
            return True
        z = perms[c]
        return (dot(X, z) == 0 or orb[c] >= k) and (dot(Y, z) == 0 or rel(Y, z) >= k)

    def pair_ok(i, j, k):
        return dot(perms[i], perms[j]) == 0 or rel(perms[i], perms[j]) >= k

    # 3. Deckung in U_odd
    for k in (3, 5):
        Y = perms[reps[k]]
        vx = [c for c in odd if ok_vertex(c, k, Y)]
        cov = 0
        mind = 10 ** 9
        for d in D:
            Z = {c: nz(perms[c], d) for c in vx}
            x0, y0 = nz(X, d), nz(Y, d)
            look = {Z[c]: c for c in vx}
            for t in range(1, P):
                w = comb(x0, y0, t)
                cnt = 0
                for c in vx:
                    if t == 1:
                        y = tuple((u - v) % P for u, v in zip(Z[c], w))
                    else:
                        y = tuple((v - (1 - t) * u) * INV[t] % P for u, v in zip(Z[c], w))
                    j = look.get(y)
                    if j is not None and j != c and pair_ok(c, j, k):
                        cnt += 1
                need = 2 if t == 1 else (3 if 2 * t % P == 1 else 2)
                cov += cnt >= need
                mind = min(mind, cnt - need)
        print(f"3. Anker {k}: Ankerforderungen in U_odd(3) gedeckt {cov} von 550, kleinster Ueberschuss {mind}")

    # 4. Lemma Q (b), Stichprobe
    rng = random.Random(20261228)
    nonodd = [c for c in range(n) if cls[c] is not None]
    hits = 0
    for _ in range(200000):
        i, j = rng.choice(nonodd), rng.choice(nonodd)
        if i == j:
            continue
        d = D[rng.randrange(55)]
        t = rng.randrange(2, P)
        w = comb(nz(perms[i], d), nz(perms[j], d), t)
        if not any(sig(w)):
            hits += 1
            if cls[i][0] != cls[j][0]:
                print("   Lemma Q verletzt", i, j, d, t)
                sys.exit(1)
    # gezielt: Paare derselben Klasse mit dem einen passenden t
    good = 0
    for _ in range(2000):
        k = rng.choice(list(fib))
        i, j = rng.sample(fib[k], 2)
        d = D[rng.randrange(55)]
        ei, ej = (perms[i][d[1]] - perms[i][d[0]]) % P, (perms[j][d[1]] - perms[j][d[0]]) % P
        ri, rj = cls[i][1] * INV[ei] % P, cls[j][1] * INV[ej] % P
        ts = [t for t in range(2, P) if not any(sig(comb(nz(perms[i], d), nz(perms[j], d), t)))]
        expect = [] if ri == rj else [ri * INV[(ri - rj) % P] % P]
        good += ts == expect
    print(f"4. Lemma Q: {hits} zufaellige Paare mit Ziel in U_odd, alle aus derselben Klasse; eindeutiges t (Lemma Q c) in {good} von 2000 Faserpaaren")

    # 5. Rang-7-Raeume
    args = sys.argv[1:]
    k = 3
    Y = perms[reps[k]]
    for a in range(0, len(args) - 1, 2):
        hs = [[10 if ch == 'A' else int(ch) for ch in s] for s in args[a:a + 2]]
        assert all(len(h) == P and sum(h) % P == 0 for h in hs)
        inU = [c for c in range(n) if all(dot(perms[c], h) == 0 for h in hs)]
        anc = all(dot(X, h) == 0 and dot(Y, h) == 0 for h in hs)
        oddin = all(all(dot(perms[c], h) == 0 for h in hs) for c in odd)
        vx = [c for c in inU if ok_vertex(c, k, Y)]
        cov = 0
        for d in D:
            Z = {c: nz(perms[c], d) for c in vx}
            look = {Z[c]: c for c in vx}
            x0, y0 = nz(X, d), nz(Y, d)
            for t in range(1, P):
                w = comb(x0, y0, t)
                cnt = 0
                for c in vx:
                    if t == 1:
                        y = tuple((u - v) % P for u, v in zip(Z[c], w))
                    else:
                        y = tuple((v - (1 - t) * u) * INV[t] % P for u, v in zip(Z[c], w))
                    j = look.get(y)
                    if j is None or j == c or {c, j} == {0, reps[k]}:
                        continue
                    if pair_ok(c, j, k):
                        cnt += 1
                cov += cnt >= 1
        print(f"5. Raum {''.join(args[a])} {''.join(args[a + 1])}: Anker in U {anc}, |P| {len(inU)}, U_odd(3) in U {oddin}, Ankerforderungen gedeckt {cov} von 550")


if __name__ == "__main__":
    main()
