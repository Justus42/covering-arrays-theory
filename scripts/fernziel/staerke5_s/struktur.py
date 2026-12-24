#!/usr/bin/env python3
"""struktur.py -- Nachpruefung der Strukturaussagen aus STAERKE5_S_OPUS.md an Zufallsbeispielen (STAERKE5-S).

Fuer einen kommutativen Praesemikoerper B (Koerper 2xy, Albert x^p y + x y^p, Dickson) und additive M prueft es:
 (O)  Q + M hoechstens 2-zu-1  <=>  Graph(Q + M) ist q-Bogen der Halbkoerperebene (Geraden y = B(x,m) + b).
 (K)  Die Kerne U_z = ker(T - B(z,.)), T = -2M, zerlegen W \\ {0}; Paare von Q + M mit Differenz in U_z
      haben die Mitte z/2; dim U_z = dim K_z mit K_z = Kern der transponierten Abbildung (duale Zerlegung).
 (D)  Kollisionen psi(x) = psi(y) (psi(d) = d + sigma(d)) kommen in Dreiern {x,y} -> {y-x,-x} -> {x-y,-y}.
 (S)  Fuer M in S = {B(.,c)} gilt alles mit genau einer Nebenklasse; fuer zufaellige M nicht in S ist Q + M
      nicht 2-zu-1 (Satz W, Stichprobe).
Deterministisch (Seed 1).  Ausgabe: je Fall Zaehler und "Fehler 0".
"""
import random, sys
from collections import Counter

def baue(art, p, n):
    q = p ** n
    dig = lambda x: [(x // p ** i) % p for i in range(n)]
    num = lambda v: sum((c % p) * p ** i for i, c in enumerate(v))
    ADD = [[num([u + v for u, v in zip(dig(a), dig(b))]) for b in range(q)] for a in range(q)]
    NEG = [num([-u for u in dig(a)]) for a in range(q)]
    def kmake(pp, m):  # GF(pp^m) mit Log-Tafeln ueber erstem primitivem Polynom (wie wsuche.c)
        k = pp ** m
        kd = lambda x: [(x // pp ** i) % pp for i in range(m)]
        kn = lambda v: sum((c % pp) * pp ** i for i, c in enumerate(v))
        kadd = lambda a, b: kn([u + v for u, v in zip(kd(a), kd(b))])
        for c in range(1, k):
            lg, ex, x, ok = {}, [], 1, True
            for e in range(k - 1):
                if x in lg: ok = False; break
                lg[x] = e; ex.append(x)
                top, rest = x // pp ** (m - 1), x % pp ** (m - 1)
                t = 0
                for _ in range(top): t = kadd(t, c)
                x = kadd(rest * pp, t)
            if ok and x == 1: break
        def kmul(a, b): return 0 if a == 0 or b == 0 else ex[(lg[a] + lg[b]) % (k - 1)]
        def kpow(a, e): return (1 if e == 0 else 0) if a == 0 else ex[lg[a] * e % (k - 1)]
        return k, kadd, kmul, kpow, lg
    if art in ('koerper', 'albert'):
        k, kadd, kmul, kpow, lg = kmake(p, n)
        if n == 1:  # Primkoerper direkt
            kmul = lambda a, b: a * b % p; kpow = lambda a, e: pow(a, e, p); kadd = lambda a, b: (a + b) % p
        e = 1 if art == 'koerper' else p
        B = [[kadd(kmul(kpow(x, e), y), kmul(x, kpow(y, e))) for y in range(q)] for x in range(q)]
    else:  # dickson ueber GF(p^m)^2, m = n/2
        m = n // 2
        k, kadd, kmul, kpow, lg = kmake(p, m)
        j = next(a for a in range(1, k) if lg[a] % 2)
        B = [[0] * q for _ in range(q)]
        for x in range(q):
            a, b = x % k, x // k
            for y in range(q):
                c, d = y % k, y // k
                B[x][y] = kadd(kmul(a, c), kmul(j, kpow(kmul(b, d), p))) + k * kadd(kmul(a, d), kmul(b, c))
    return q, ADD, NEG, B, dig, num

def pruefe(art, p, n, proben):
    q, ADD, NEG, B, dig, num = baue(art, p, n)
    rnd = random.Random(1)
    half = (p + 1) // 2
    def smul(c, a): return num([c * u for u in dig(a)])
    Q = [smul(half, B[x][x]) for x in range(q)]
    basis = [p ** i for i in range(n)]
    def linear(bilder):
        return [num([sum(c * v for c, v in zip(dig(x), [dig(b)[t] for b in bilder])) for t in range(n)]) for x in range(q)]
    inv = {}
    for d in range(1, q):
        inv[d] = {B[x][d]: x for x in range(q)}
    fehler, n_in_S, n_ausser, kolsum = 0, 0, 0, 0
    for r in range(proben):
        inS = r % 2 == 0
        if inS:
            c = rnd.randrange(q); M = [B[x][c] for x in range(q)]
        else:
            M = linear([rnd.randrange(q) for _ in range(n)])
        g = [ADD[Q[x]][M[x]] for x in range(q)]
        cnt = {}
        for v in g: cnt[v] = cnt.get(v, 0) + 1
        zwei = max(cnt.values()) <= 2
        # (O) Bogen: jede Gerade y = B(x,m) + b trifft hoechstens 2 Punkte
        bogen = all(max(Counter(ADD[g[x]][NEG[B[x][m]]] for x in range(q)).values()) <= 2 for m in range(q))
        if zwei != bogen: fehler += 1
        # (K) Kernzerlegung, T = -2M
        T = [smul(-2, M[x]) for x in range(q)]
        sigma = {d: inv[d][T[d]] for d in range(1, q)}            # B(sigma(d), d) = T d
        teile = {}
        for d in range(1, q): teile.setdefault(sigma[d], set()).add(d)
        for z, U in teile.items():
            Ufull = U | {0}
            if any(ADD[a][b] not in Ufull for a in Ufull for b in Ufull): fehler += 1      # Teilraum
            if any(ADD[T[u]][NEG[B[z][u]]] != 0 for u in U): fehler += 1                    # U_z = ker(T - L_z)
        # Paare und Mitten: g(x) = g(y), x != y  <=>  x + y = sigma(x - y)
        for x in range(q):
            for y in range(q):
                if x != y and (g[x] == g[y]) != (ADD[x][y] == sigma[ADD[x][NEG[y]]]): fehler += 1
        # duale Zerlegung: dim K_z = dim U_z (Rang von T - L_z)
        for z, U in teile.items():
            bild = {ADD[T[x]][NEG[B[z][x]]] for x in range(q)}
            if len(bild) * (len(U) + 1) != q: fehler += 1
        # (D) Kollisionen in Dreiern
        psi = {d: ADD[d][sigma[d]] for d in range(1, q)}
        kol = set()
        for x in range(1, q):
            for y in range(1, q):
                if x < y and psi[x] == psi[y]: kol.add((x, y))
        for (x, y) in kol:
            a, b = ADD[y][NEG[x]], NEG[x]
            if (min(a, b), max(a, b)) not in kol: fehler += 1
        if len(kol) % 3: fehler += 1
        if not inS: kolsum += len(kol)
        if zwei != (len(kol) == 0): fehler += 1
        # (F) dritte Momente: R = sum_{b,b',b+b' != 0} S_b S_b' conj(S_{b+b'}) = q^2 sum_v m_v (m_v - 1)(m_v - 2)
        if q <= 27:
            import cmath
            om = cmath.exp(2j * cmath.pi / p)
            dg = [dig(v) for v in range(q)]
            S = [sum(om ** (sum(a * c for a, c in zip(dg[b], dg[g[x]])) % p) for x in range(q)) for b in range(q)]
            R = sum(S[b] * S[c] * S[ADD[b][c]].conjugate() for b in range(1, q) for c in range(1, q) if ADD[b][c] != 0)
            soll = q * q * sum(m * (m - 1) * (m - 2) for m in cnt.values())
            if abs(R - soll) > 1e-6 * max(1, abs(soll)): fehler += 1
        if inS:
            n_in_S += 1
            if not zwei or len(teile) != 1: fehler += 1
        else:
            n_ausser += 1
            konst = len(teile) == 1
            if zwei and not konst: print("  GEGENBEISPIEL zu Satz W?", M); fehler += 1
    print(f"{art} p={p} n={n} q={q}: {proben} Proben ({n_in_S} in S, {n_ausser} zufaellig, dort {kolsum} Kollisionspaare), Fehler {fehler}")
    return fehler

if __name__ == '__main__':
    f = 0
    for art, p, n, k in [('koerper', 3, 2, 40), ('koerper', 3, 3, 40), ('albert', 3, 3, 40), ('koerper', 5, 2, 40),
                         ('dickson', 3, 4, 10), ('albert', 5, 3, 6)]:
        f += pruefe(art, p, n, k)
    print("Gesamt: Fehler", f)
