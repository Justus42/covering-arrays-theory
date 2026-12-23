#!/usr/bin/env python3
"""STAERKE5-DREIECK, Teile D und E: Momente eines Aussenworts in einer ergaenzten Ebene.

Teil D: miquelsche Ebene (Polynome a x^2 + b x + c, omega = a), W = (0, 0),
        Aussenwort F = kubisches Polynom durch W.  Geprueft werden die Gleichungen
        aus dem Bericht, Abschnitt 6, auch fuer beliebige Geradenmengen.
Teil E: exaktes LP (Simplex ueber Bruechen): Die Momentgleichungen sind auch ohne
        Konzentration der Tangenten auf der Buschelgeraden b erfuellbar.
Nur Standardbibliothek.
"""
from collections import Counter
from fractions import Fraction as Fr
from itertools import combinations
from math import comb


# ---------------------------------------------------------------- Teil D
def touch(q, C, E):
    """Beruehren sich die Kreise C = (a, b, 0) und E = (a', b', c'), c' != 0, in der Ebene?"""
    da, db, dc = (C[0] - E[0]) % q, (C[1] - E[1]) % q, (-E[2]) % q
    if da == 0:
        return db == 0
    return (db * db - 4 * da * dc) % q == 0


def stats(q, K, T):
    """K: Menge von Punkten (x, y), x != 0.  T: Liste von Geraden (a, b).
    Liefert die Summen ueber alle Kreise E ausserhalb von W."""
    Ks = set(K)
    res = Counter()
    par = True
    for a in range(q):
        for b in range(q):
            for c in range(1, q):
                k = sum(((a * x * x + b * x + c) % q) == y for x, y in Ks)
                t = sum(touch(q, C, (a, b, c)) for C in T)
                res['n'] += 1
                res['t'] += t
                res['t2'] += comb(t, 2)
                res['t3'] += comb(t, 3)
                res['k'] += k
                res['tk'] += t * k
                res['d2'] += (t - k) ** 2
                res[('k', k)] += 1
                par = par and (t - k) % 2 == 0
    return res, par


def schnitt(q, C, D):
    """Zweiter gemeinsamer Punkt zweier Geraden durch W: ('J', x), ('a', a) oder ('b', b)."""
    (a, b), (a2, b2) = C, D
    if a == a2:
        return ('a', a)
    if b == b2:
        return ('b', b)
    x = (-(b - b2) * pow(a - a2, -1, q)) % q
    return ('J', x, (a * x * x + b * x) % q)


def konfiguration(q, T):
    """Paare und Dreiecke einer Geradenmenge T in der affinen Ebene Pi ohne b."""
    mult = Counter()
    for C, D in combinations(T, 2):
        mult[schnitt(q, C, D)] += 1
    lam_a = sum(v for p, v in mult.items() if p[0] == 'a')
    lam_b = sum(v for p, v in mult.items() if p[0] == 'b')
    pi2 = comb(len(T), 2) - lam_b
    tri = 0
    for C, D, G in combinations(T, 3):
        p1, p2, p3 = schnitt(q, C, D), schnitt(q, C, G), schnitt(q, D, G)
        if 'b' in (p1[0], p2[0], p3[0]):
            continue
        if p1 == p2 == p3:
            continue
        tri += 1
    return lam_a, lam_b, pi2, tri, mult


def teil_d():
    print("== Teil D: Momente eines Aussenworts in der ergaenzten Ebene ==")
    for q, cubics in ((7, [(1, 0, 0), (3, 2, 5)]), (11, [(1, 0, 0), (2, 7, 3)]), (13, [(5, 1, 4)])):
        for g, al, be in cubics:
            F = [(x, (g * x ** 3 + al * x * x + be * x) % q) for x in range(1, q)]
            Fs = set(F)
            lines = [(a, b) for a in range(q) for b in range(q)]
            aC = {C: sum(((C[0] * x * x + C[1] * x) % q) == y for x, y in Fs) for C in lines}
            assert max(aC.values()) <= 2
            T = [C for C in lines if aC[C] == 1]
            assert len(T) == 2 * (q - 1)
            lam_a, lam_b, pi2, tri, mult = konfiguration(q, T)
            res, par = stats(q, F, T)
            n3, n2 = comb(q - 1, 3), (q - 1) * (q - 2)
            n1 = q * (q - 1) ** 2 - 2 * n2 - 3 * n3
            assert par
            assert (res[('k', 3)], res[('k', 2)], res[('k', 1)]) == (n3, n2, n1)
            assert res['n'] == q * q * (q - 1) and res['k'] == q * (q - 1) ** 2
            assert res['t'] == 2 * q * (q - 1) ** 2
            assert res['tk'] == 2 * (q - 1) ** 3
            assert res['t2'] == (q - 1) * pi2 and res['t3'] == tri
            assert res['d2'] == 4 * (q - 1) ** 3 - 2 * (q - 1) * lam_b
            # Formel fuer die Dreiecke
            cnt = Counter()
            for C in T:
                a, b = C
                cnt[('a', a)] += 1
                cnt[('b', b)] += 1
                for x in range(1, q):
                    cnt[('J', x, (a * x * x + b * x) % q)] += 1
            S3 = sum(comb(m, 3) for p, m in cnt.items() if p[0] != 'b')
            Tb = sum(comb(m, 3) for p, m in cnt.items() if p[0] == 'b')
            lb = sum(comb(m, 2) for p, m in cnt.items() if p[0] == 'b')
            la = sum(comb(m, 2) for p, m in cnt.items() if p[0] == 'a')
            assert (la, lb) == (lam_a, lam_b)
            assert tri == comb(2 * q - 2, 3) - S3 - (2 * q - 4) * lam_b + 2 * Tb
            assert lam_a + lam_b == (q * q - 1) // 2
            assert lam_b == comb(q - 1, 2) + (q - 1) // 2 and lam_a == q - 1
            emax_a = max(m for p, m in cnt.items() if p[0] == 'a')
            emax_b = max(m for p, m in cnt.items() if p[0] == 'b')
            print(f"q={q} F=({g},{al},{be}): Lambda_a={lam_a}, Lambda_b={lam_b}, max e auf a: {emax_a}, auf b: {emax_b}; "
                  f"sum t={res['t']}, sum tk={res['tk']}, sum (t-k)^2={res['d2']} = 4(q-1)^3 - 2(q-1) Lambda_b; "
                  f"Paritaet, Raender, Paare, Dreiecke stimmen")
    # beliebige Geradenmenge T, beliebige Punktmenge K: Lemma V allein
    for q in (7, 11):
        T = [(a, b) for a in range(q) for b in range(q) if (a * a + 3 * b + a * b) % q < 2]
        K = sorted(set([(x, (x * x * x + 2) % q) for x in range(1, q)] + [(2, 0), (3, 1)]))
        lam_a, lam_b, pi2, tri, mult = konfiguration(q, T)
        res, par = stats(q, K, T)
        assert res['t'] == len(T) * q * (q - 1)
        assert res['t2'] == (q - 1) * pi2 and res['t3'] == tri
        assert res['tk'] == len(T) * len(K) * (q - 1)
        print(f"q={q}: beliebige Menge T ({len(T)} Geraden), K ({len(K)} Punkte): "
              f"sum t, sum C(t,2) = (q-1) pi_2, sum C(t,3) = Dreiecke, sum tk = |T||K|(q-1) stimmen")


# ---------------------------------------------------------------- Teil E
def simplex_feasible(A, b):
    """Sucht x >= 0 mit A x = b (Brueche).  Phase 1 mit Blands Regel.  None, wenn unloesbar."""
    m, n = len(A), len(A[0])
    rows = []
    for i in range(m):
        s = 1 if b[i] >= 0 else -1
        rows.append([Fr(s * v) for v in A[i]] + [Fr(int(i == j)) for j in range(m)] + [Fr(s * b[i])])
    basis = [n + i for i in range(m)]
    cost = [Fr(0)] * (n + m + 1)
    for i in range(m):
        for j in range(n + m + 1):
            cost[j] -= rows[i][j]
    for j in range(n, n + m):
        cost[j] = Fr(0)
    while True:
        piv = next((j for j in range(n + m) if cost[j] < 0), None)
        if piv is None:
            break
        best, bi = None, None
        for i in range(m):
            if rows[i][piv] > 0:
                r = rows[i][-1] / rows[i][piv]
                if best is None or r < best or (r == best and basis[i] < basis[bi]):
                    best, bi = r, i
        assert bi is not None
        p = rows[bi][piv]
        rows[bi] = [v / p for v in rows[bi]]
        for i in range(m):
            if i != bi and rows[i][piv] != 0:
                f = rows[i][piv]
                rows[i] = [v - f * w for v, w in zip(rows[i], rows[bi])]
        f = cost[piv]
        cost = [v - f * w for v, w in zip(cost, rows[bi])]
        basis[bi] = piv
    if cost[-1] != 0:
        return None
    x = [Fr(0)] * n
    for i in range(m):
        if basis[i] < n:
            x[basis[i]] = rows[i][-1]
        else:
            assert rows[i][-1] == 0
    return x


def lp(q, lam_b, S3, Tb):
    """Gemeinsame Verteilung von (k, t), k <= 3, t <= 2q - 2, t = k mod 2, mit allen
    Gleichungen aus Abschnitt 6.  Rueckgabe: Verteilung oder None."""
    n3, n2 = Fr(comb(q - 1, 3)), Fr((q - 1) * (q - 2))
    n1 = q * (q - 1) ** 2 - 2 * n2 - 3 * n3
    n0 = q * q * (q - 1) - n1 - n2 - n3
    nk = [n0, n1, n2, n3]
    tau3 = comb(2 * q - 2, 3) - S3 - (2 * q - 4) * lam_b + 2 * Tb
    var = [(k, t) for k in range(4) for t in range(k % 2, 2 * q - 1, 2)]
    A, b = [], []
    for k0 in range(4):
        A.append([int(k == k0) for k, t in var]); b.append(nk[k0])
    A.append([t for k, t in var]); b.append(Fr(2 * q * (q - 1) ** 2))
    A.append([comb(t, 2) for k, t in var]); b.append((q - 1) * (comb(2 * q - 2, 2) - lam_b))
    A.append([comb(t, 3) for k, t in var]); b.append(tau3)
    A.append([t * k for k, t in var]); b.append(Fr(2 * (q - 1) ** 3))
    x = simplex_feasible(A, b)
    if x is None:
        return None
    for row, rhs in zip(A, b):
        assert sum(r * v for r, v in zip(row, x)) == rhs
    assert all(v >= 0 for v in x)
    return {kt: v for kt, v in zip(var, x) if v}


def szenario(q, j):
    """Tangenten auf b: ein Punkt mit 2j Tangenten, sonst je 2.  Auf a je 2.
    J-Punkte mit 1, 3 oder 5 Tangenten.  Rueckgabe (Lambda_b, S3, T_b) oder None."""
    lam_b = comb(2 * j, 2) + (q - 1 - j)
    Tb = comb(2 * j, 3)
    lam_a = q - 1
    PJ = 2 * (q - 1) * (q - 2) - lam_a - lam_b
    n5 = Fr(PJ, 4) - Fr(3 * (q - 1) * (q - 3), 8)
    n3 = Fr((q - 1) * (q - 3), 2) - 2 * n5
    if n5 < 0 or n3 < 0:
        return None
    return lam_b, n3 + 10 * n5, Tb


def teil_e():
    print("== Teil E: Momentgleichungen ohne Konzentration auf b (exaktes LP) ==")
    for q in (11, 13, 15, 17, 19, 25):
        ok, bad, skipped = [], [], []
        for j in range(1, (q - 1) // 2 + 1):
            sz = szenario(q, j)
            if sz is None:
                skipped.append(j)
                continue
            sol = lp(q, *sz)
            (ok if sol is not None else bad).append(j)
        print(f"q={q}: groesster Punkt auf b traegt 2j Tangenten; zulaessig fuer j in {ok}; "
              f"unzulaessig fuer j in {bad}; Parameter nicht darstellbar: {skipped}")
        sol = lp(q, *szenario(q, 1))
        print(f"  Zeuge j=1 (keine Konzentration, Lambda_b = {q-1}): "
              + ", ".join(f"({k},{t}):{v}" for (k, t), v in sorted(sol.items())))
