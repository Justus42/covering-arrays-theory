#!/usr/bin/env python3
"""Zeugenfilter RS-RATIONAL (Ansatz ChatGPT, 08.12.2026; Pruefer: Claude). Exakt, nur Standardbibliothek, Primkoerper F_s.

Bau: q = s+1, t = 2k-1, n = 2k+1 <= s, Auswertungspunkte a_i = 0..n-1. Kerncode C = {(f(a_i), g(a_i))_i : deg f, deg g < k}.
A = Vereinigung der Zylinder der projektiven Codewoerter. Kandidat: |A| = Summe_{e=0}^{k-1} C(n,e) s^e (s^(t-2e)+1).
Geprueft wird: (1) |A| gegen die Formel; (2) Zylindersumme S gegen S_min; (3) Staerke t durch direkte Zaehlung;
(4) A gegen die Rangdefinition mit T_i(x,y) = (x h_i, y h_i), h_i = Spalte der RS-Pruefmatrix (alle Woerter oder Stichprobe);
(5) Vielfachheiten (Zahl der projektiven Codewoerter je Wort).
Aufruf: python3 scripts/fernziel/ideen/r3r4_rs_rational.py > docs/fernziel/ideen/r3r4_rs_rational.txt
"""
import itertools
import random
from fractions import Fraction as F
from math import comb


def formula(s, k):
    n, t = 2 * k + 1, 2 * k - 1
    return sum(comb(n, e) * s**e * (s ** (t - 2 * e) + 1) for e in range(k))


def s_min(s, n, r=2):
    e = n - r + 1
    return sum(comb(n, j) * s**j * (s ** (e - 2 * j) - 1) // (s - 1) for j in range(n + 1) if e - 2 * j >= 1)


def rank(rows, p):
    M = [list(r) for r in rows]
    n, D, rk = len(M), len(M[0]), 0
    for c in range(D):
        piv = next((i for i in range(rk, n) if M[i][c]), None)
        if piv is None:
            continue
        M[rk], M[piv] = M[piv], M[rk]
        inv = pow(M[rk][c], p - 2, p)
        pr = [(x * inv) % p for x in M[rk]]
        M[rk] = pr
        for i in range(rk + 1, n):
            f = M[i][c]
            if f:
                M[i] = [(x - f * y) % p for x, y in zip(M[i], pr)]
        rk += 1
        if rk == n:
            break
    return rk


def build(s, k):
    n, q = 2 * k + 1, s + 1
    pts = list(range(n))
    polys = list(itertools.product(range(s), repeat=k))
    ev = {c: tuple(sum(c[j] * pow(a, j, s) for j in range(k)) % s for a in pts) for c in polys}
    sym = {}  # (x, y) != 0 -> Symbol: [1:a] -> a, [0:1] -> s
    for x in range(s):
        for y in range(s):
            if x or y:
                sym[(x, y)] = (y * pow(x, s - 2, s)) % s if x else s
    lead1 = lambda c: next((v for v in c if v), 0) == 1
    mult, S = {}, 0
    for f in polys:
        f0 = not any(f)
        if not f0 and not lead1(f):
            continue
        ef = ev[f]
        for g in polys:
            if f0 and not lead1(g):
                continue
            eg = ev[g]
            pat = [sym.get((ef[i], eg[i]), -1) for i in range(n)]
            free = [i for i in range(n) if pat[i] < 0]
            S += q ** len(free)
            if not free:
                w = tuple(pat)
                mult[w] = mult.get(w, 0) + 1
            else:
                for fill in itertools.product(range(q), repeat=len(free)):
                    for i, v in zip(free, fill):
                        pat[i] = v
                    w = tuple(pat)
                    mult[w] = mult.get(w, 0) + 1
    return n, q, pts, mult, S


def main():
    print("# r3r4_rs_rational: Zeugenfilter RS-RATIONAL, exakt")
    print("# s k | q t n | |A| Formel | Delta/q^(t-1) | S S_min | Staerke t | Rangdefinition (geprueft, Abweichungen) | Vielfachheit: Anzahl")
    for s, k in [(5, 2), (7, 2), (11, 2), (7, 3), (11, 3), (13, 3)]:
        n, q, pts, mult, S = build(s, k)
        t = n - 2
        A = len(mult)
        # Staerke t
        ok = True
        if q**t <= 400000:
            for I in itertools.combinations(range(n), t):
                if len({tuple(w[i] for i in I) for w in mult}) != q**t:
                    ok = False
        cover = ("ok" if ok else "FEHLT") if q**t <= 400000 else "nicht gerechnet"
        # Rangdefinition: h_i = v_i (1, a_i, ..., a_i^k), v_i = 1/prod_{j != i}(a_i - a_j)
        P = [(1, a) for a in range(s)] + [(0, 1)]
        H = []
        for i, a in enumerate(pts):
            d = 1
            for j, b in enumerate(pts):
                if j != i:
                    d = d * (a - b) % s
            v = pow(d, s - 2, s)
            H.append([v * pow(a, j, s) % s for j in range(k + 1)])
        rng = random.Random(100 * s + k)
        words = list(itertools.product(range(q), repeat=n)) if q**n <= 40000 else [tuple(rng.randrange(q) for _ in range(n)) for _ in range(30000)]
        # Stichprobe enthaelt kaum Woerter aus A: zusaetzlich 5000 Woerter aus A
        if q**n > 40000:
            keys = sorted(mult)
            words += [keys[rng.randrange(A)] for _ in range(5000)]
        bad = 0
        for w in words:
            rows = [[P[w[i]][0] * h for h in H[i]] + [P[w[i]][1] * h for h in H[i]] for i in range(n)]
            bad += (rank(rows, s) < n) != (w in mult)
        hist = {}
        for m in mult.values():
            hist[m] = hist.get(m, 0) + 1
        print(s, k, "|", q, t, n, "|", A, formula(s, k), "|", "%.4f" % float(F(A - q**t, q ** (t - 1))), "|", S, s_min(s, n), "|", cover,
              "|", len(words), bad, "|", " ".join("%d:%d" % kv for kv in sorted(hist.items())))
    print("\n# Formel allein: max ueber k (n = 2k+1 <= s+1) von (F - q^t)/q^(t-1), und Wert bei groesstem k")
    for s in (7, 13, 31, 127, 1021):
        vals = [(F(formula(s, k) - (s + 1) ** (2 * k - 1), (s + 1) ** (2 * k - 2)), k) for k in range(2, s // 2 + 1)]
        mx = max(vals)
        print(s, "| max %.5f bei k=%d | k=%d: %.5f | 2 + 1/s = %.5f" % (float(mx[0]), mx[1], vals[-1][1], float(vals[-1][0]), 2 + 1 / s))


if __name__ == "__main__":
    main()
