#!/usr/bin/env python3
"""Abnahmerechnung 08.12.2026 (Claude) zu R3_KLASSENKONSTANTE.md, R3_UNENTBEHRLICH.md, R3_RS_RATIONAL.md (Entwickler ChatGPT).

Exakt; Standardbibliothek; feste Seeds. Teile:
  K  Klassensatz K4:  |A_T| - q^t >= (q-1) * Summe_{j in J} |pi_F(B_j)|  und  |pi_F(B_j)| >= q^(t-2),  r = 2 und r = 3,
     zufaellige und entartete T (Nullspalten, Rang-1-Bloecke, Nullbloecke)
  E  K1b: exakter relativer Fehler eps* = (a + s b - delta)/(1 - delta) und Schranke 2 P(X >= h)/(1 - delta)
  U1 Erwartungswert entbehrlicher Zeilen: Formel F = A + B (R3_UNENTBEHRLICH (2.1)-(2.3)) gegen Monte-Carlo-Mittel
     der direkten Zaehlung (Definition, nicht Kriterium)
  U2 Leere Fasern nach Streichen aller Zeilen mit d >= 2: direkte Zaehlung gegen die Rangbedingungen aus §3.2
  R  RS-RATIONAL ueber F_4, F_8, F_9 und mit dem Punkt Unendlich: |A|, Staerke; Kandidat fuer gerades t (D1)
  T  Tabellenabgleich (nur mit Argument: Pfad zu ca_frame.csv aus chrispbsmolen/ca-tools)
Aufruf: python3 scripts/fernziel/ideen/r3r4_abnahme_1208.py [ca_frame.csv] > docs/fernziel/ideen/r3r4_abnahme_1208.txt
"""
import csv
import importlib.util
import itertools
import os
import random
import sys
from fractions import Fraction as F
from math import comb, prod, sqrt

_spec = importlib.util.spec_from_file_location("zeugen", os.path.join(os.path.dirname(os.path.abspath(__file__)), "r3r4_zeugen.py"))
Z = importlib.util.module_from_spec(_spec)
_spec.loader.exec_module(Z)


def degenerate_T(rng, s, n, D):
    T = []
    for _ in range(n):
        c0 = tuple(rng.randrange(s) for _ in range(D))
        c1 = tuple(rng.randrange(s) for _ in range(D))
        u = rng.random()
        if u < 0.2:
            c0, c1 = (0,) * D, (0,) * D
        elif u < 0.45:
            lam = rng.randrange(s)
            c1 = tuple(lam * x % s for x in c0)
        elif u < 0.6:
            c0 = (0,) * D
        T.append((c0, c1))
    return T


def dep_words(V, cols, s, D, q):
    m = len(cols)
    return {w for w in itertools.product(range(q), repeat=m) if Z.rank([V[c][w[i]] for i, c in enumerate(cols)], s, D) < m}


def part_K():
    print("## K  Klassensatz: Schlupf = |A_T| - q^t - (q-1) Summe_j |pi_F(B_j)| >= 0 fuer jede r-Menge freier Spalten")
    print("# s n r | T gleichverteilt/entartet | Arrays, gepruefte r-Mengen | kleinster Schlupf | Gleichheit | min |pi_F(B_j)|/q^(t-2) | kleinstes (|A|-q^t)/((q-1)q^(t-2))")
    for s, n, r in [(2, 4, 2), (2, 5, 2), (2, 6, 2), (3, 4, 2), (3, 5, 2), (5, 4, 2), (2, 5, 3), (2, 6, 3), (3, 5, 3)]:
        D, q, t = n + r - 1, s + 1, n - r
        for kind in ("gleichverteilt", "entartet"):
            arrays = checks = eq = 0
            minslack, minP, minc = None, None, None
            for seed in range(6):
                rng = random.Random(9000 + 100 * s + 10 * n + r + 1000 * seed + (7 if kind == "entartet" else 0))
                T = Z.random_T(rng, s, n, D) if kind == "gleichverteilt" else degenerate_T(rng, s, n, D)
                V, _ = Z.vectors(T, s)
                A = len(dep_words(V, tuple(range(n)), s, D, q))
                Bj = {}
                for j in range(n):
                    cols = tuple(c for c in range(n) if c != j)
                    Bj[j] = (cols, dep_words(V, cols, s, D, q))
                arrays += 1
                c = F(A - q**t, (q - 1) * q ** (t - 2)) if t >= 2 else None
                minc = c if minc is None or (c is not None and c < minc) else minc
                for J in itertools.combinations(range(n), r):
                    tot = 0
                    for j in J:
                        cols, B = Bj[j]
                        keep = [i for i, cc in enumerate(cols) if cc not in J]
                        P = len({tuple(w[i] for i in keep) for w in B})
                        tot += P
                        if t >= 2:
                            ratio = F(P, q ** (t - 2))
                            minP = ratio if minP is None or ratio < minP else minP
                    slack = A - q**t - (q - 1) * tot
                    checks += 1
                    eq += slack == 0
                    minslack = slack if minslack is None or slack < minslack else minslack
            print(s, n, r, "|", kind, "|", arrays, checks, "|", minslack, "|", eq, "|", "%.3f" % float(minP), "|", "%.3f" % float(minc))


def part_E():
    print("\n## E  K1b: eps* = 1 - S_min/E[S] gegen (a + s b - delta)/(1 - delta), exakt; Schranke 2 P(X >= h)/(1 - delta)")
    print("# s n | eps* | Identitaet | Schranke | eps* <= Schranke")
    for s, n in [(2, 5), (2, 6), (2, 20), (3, 5), (4, 4), (4, 6), (4, 7), (9, 4), (9, 5), (9, 11), (9, 12)]:
        q = s + 1
        m, h = (n - 2) // 2, n // 2
        p = [F(comb(n, k) * s ** (n - k), q**n) for k in range(n + 1)]
        a, b, de = sum(p[m + 1:]), sum(p[n - m:]), F(1, s**n)
        eps = 1 - Z.s_min(s, n, 2) / Z.exp_S(s, n, 2)
        rhs = (a + s * b - de) / (1 - de)
        bound = 2 * sum(p[h:]) / (1 - de)
        print(s, n, "|", "%.6g" % float(eps), "|", "ok" if eps == rhs else "FALSCH", "|", "%.6g" % float(bound), "|", "ok" if eps <= bound else "FALSCH")


def chatgpt_values(s, n, r):
    q, D = s + 1, n + r - 1
    p = prod(1 - F(s**i, s**D) for i in range(n - 1))
    g1 = (s**n - 1) // (s - 1)
    A = q**n * (1 - p * (1 - F(s ** (n - 1), s**D)) - g1 * F(1, s**D) * p)
    fail = lambda w: 1 if w < r else 1 - prod(1 - F(s**i, s**w) for i in range(r))
    B = q**n * F(1, s**D) * p * sum(comb(n, w) * (s - 1) ** (w - 1) * fail(w) for w in range(1, n + 1))
    return A, B


def disp_split(T, s, n, r):
    D, q, t = n + r - 1, s + 1, n - r
    V, _ = Z.vectors(T, s)
    A = {}
    for b in itertools.product(range(q), repeat=n):
        rk = Z.rank([V[i][b[i]] for i in range(n)], s, D)
        if rk < n:
            A[b] = n - rk
    subsets = list(itertools.combinations(range(n), t))
    cnt = [dict() for _ in subsets]
    for b in A:
        for k, I in enumerate(subsets):
            key = tuple(b[i] for i in I)
            cnt[k][key] = cnt[k].get(key, 0) + 1
    a2 = b1 = viol = 0
    for b, d in A.items():
        disp = not any(cnt[k][tuple(b[i] for i in I)] == 1 for k, I in enumerate(subsets))
        if d >= 2:
            a2 += 1
            viol += not disp
        else:
            b1 += disp
    return a2, b1, viol, V, A, subsets


def part_U1():
    print("\n## U1  E[entbehrliche Zeilen]: Formel A (d >= 2), B (d = 1) gegen Monte-Carlo-Mittel der direkten Zaehlung")
    print("# s n r | N | A Formel, Mittel +- Standardfehler | B Formel, Mittel +- Standardfehler | z(A) z(B) | Zeilen mit d >= 2, die nicht entbehrlich sind")
    for (s, n, r), N in [((2, 5, 2), 1500), ((2, 6, 2), 500), ((3, 5, 2), 500), ((3, 6, 2), 120), ((2, 6, 3), 500)]:
        rng = random.Random(4242 + 100 * s + 10 * n + r)
        xa, xb, viol = [], [], 0
        for _ in range(N):
            a2, b1, v, *_ = disp_split(Z.random_T(rng, s, n, n + r - 1), s, n, r)
            xa.append(a2)
            xb.append(b1)
            viol += v
        fa, fb = chatgpt_values(s, n, r)
        st = lambda x: (sum(x) / N, sqrt(sum((y - sum(x) / N) ** 2 for y in x) / (N - 1) / N))
        (ma, sa), (mb, sb) = st(xa), st(xb)
        print(s, n, r, "|", N, "|", "%.3f" % float(fa), "%.3f +- %.3f" % (ma, sa), "|", "%.3f" % float(fb), "%.3f +- %.3f" % (mb, sb),
              "|", "%+.2f %+.2f" % ((ma - float(fa)) / sa, (mb - float(fb)) / sb), "|", viol)


def part_U2():
    print("\n## U2  Leere Fasern nach Streichen aller d >= 2: direkt gegen Rangbedingung (delta >= 2; delta = 1: Teilmenge L mit Rang <= |L|-1; delta = 0: |L| >= 2, Rang <= |L|-2)")
    print("# s n r | T | Fasern | leer (direkt) | Abweichungen | H = Zeilen d >= 2 | E = entbehrlich")
    for (s, n, r), seeds in [((2, 5, 2), 4), ((3, 5, 2), 3), ((2, 6, 3), 3), ((3, 6, 2), 1), ((2, 6, 2), 3)]:
        D, q, t = n + r - 1, s + 1, n - r
        for kind in ("gleichverteilt", "entartet"):
            fib = empty = mism = H = E = 0
            for seed in range(seeds):
                rng = random.Random(555 + 100 * s + 10 * n + r + 1000 * seed + (3 if kind == "entartet" else 0))
                T = Z.random_T(rng, s, n, D) if kind == "gleichverteilt" else degenerate_T(rng, s, n, D)
                a2, b1, _, V, A, subsets = disp_split(T, s, n, r)
                H += a2
                E += a2 + b1
                has1 = [set() for _ in subsets]
                for b, d in A.items():
                    if d == 1:
                        for k, I in enumerate(subsets):
                            has1[k].add(tuple(b[i] for i in I))
                for k, I in enumerate(subsets):
                    J = [j for j in range(n) if j not in I]
                    for tau in itertools.product(range(q), repeat=t):
                        fib += 1
                        direct = tau not in has1[k]
                        W = [V[i][tau[a]] for a, i in enumerate(I)]
                        dW = Z.rank(W, s, D) if any(any(w) for w in W) else 0
                        delta = t - dW
                        if delta >= 2:
                            pred = True
                        else:
                            pred = False
                            for m in range(1, r + 1):
                                for L in itertools.combinations(J, m):
                                    rows = W + [c for j in L for c in T[j]]
                                    rkq = (Z.rank(rows, s, D) if any(any(x) for x in rows) else 0) - dW
                                    if (delta == 1 and rkq <= m - 1) or (delta == 0 and m >= 2 and rkq <= m - 2):
                                        pred = True
                        empty += direct
                        mism += direct != pred
            print(s, n, r, "|", kind, "|", fib, "|", empty, "|", mism, "|", H, "|", E)


class GF:
    def __init__(self, s):
        self.s = s
        if s in (4, 8, 9):
            p, m, mod = {4: (2, 2, (1, 1, 1)), 8: (2, 3, (1, 1, 0, 1)), 9: (3, 2, (1, 0, 1))}[s]  # x^2+x+1, x^3+x+1, x^2+1
            els = list(itertools.product(range(p), repeat=m))
            idx = {e: i for i, e in enumerate(els)}

            def mul(a, b):
                c = [0] * (2 * m - 1)
                for i, x in enumerate(a):
                    for j, y in enumerate(b):
                        c[i + j] = (c[i + j] + x * y) % p
                for d in range(2 * m - 2, m - 1, -1):
                    f = c[d]
                    if f:
                        for i in range(m + 1):
                            c[d - m + i] = (c[d - m + i] - f * mod[i]) % p
                return tuple(c[:m])
            self.add = [[idx[tuple((x + y) % p for x, y in zip(a, b))] for b in els] for a in els]
            self.mul = [[idx[mul(a, b)] for b in els] for a in els]
            self.one = idx[(1,) + (0,) * (m - 1)]
        else:
            self.add = [[(a + b) % s for b in range(s)] for a in range(s)]
            self.mul = [[(a * b) % s for b in range(s)] for a in range(s)]
            self.one = 1
        self.inv = [None] + [next(b for b in range(s) if self.mul[a][b] == self.one) for a in range(1, s)]

    def ev(self, c, a):
        if a == "inf":
            return c[-1]
        v = 0
        for x in reversed(c):
            v = self.add[self.mul[v][a]][x]
        return v


def rs_set(s, kf, kg, pts):
    """Vereinigung der Zylinder der projektiven Paare (f, g), f mit kf, g mit kg Koeffizienten."""
    K, q, n = GF(s), s + 1, len(pts)
    sym = lambda x, y: -1 if not (x or y) else (K.mul[y][K.inv[x]] if x else s)
    ef = {c: [K.ev(c, a) for a in pts] for c in itertools.product(range(s), repeat=kf)}
    eg = {c: [K.ev(c, a) for a in pts] for c in itertools.product(range(s), repeat=kg)}
    out = set()
    for f, vf in ef.items():
        for g, vg in eg.items():
            lead = next((v for v in f + g if v), 0)
            if lead != K.one:
                continue
            pat = [sym(vf[i], vg[i]) for i in range(n)]
            free = [i for i in range(n) if pat[i] < 0]
            if not free:
                out.add(tuple(pat))
            else:
                for fill in itertools.product(range(q), repeat=len(free)):
                    for i, v in zip(free, fill):
                        pat[i] = v
                    out.add(tuple(pat))
    return out


def strength_ok(A, n, t, q):
    return all(len({tuple(w[i] for i in I) for w in A}) == q**t for I in itertools.combinations(range(n), t))


def f_odd(s, k):
    n, t = 2 * k + 1, 2 * k - 1
    return sum(comb(n, e) * s**e * (s ** (t - 2 * e) + 1) for e in range(k))


def f_even(s, k):
    n = 2 * k + 2
    return sum(comb(n, j) * s**j * (s ** (2 * k - 2 * j) + 1) for j in range(k)) + comb(n, k) * s**k


def part_R():
    print("\n## R  RS-RATIONAL mit Erweiterungskoerpern und Punkt Unendlich")
    print("# Fall s k | t n q | Punkte | |A| Formel | Staerke t | (|A|-q^t)/q^(t-1) | Klassenschranke 2(q-1)q^(t-2) erfuellt, Gleichheit")
    odd = [(4, 2, ["inf", 0, 1, 2, 3]), (5, 2, ["inf", 0, 1, 2, 3]), (7, 3, ["inf", 0, 1, 2, 3, 4, 5]), (8, 2, [0, 1, 2, 3, 4]),
           (8, 3, ["inf", 0, 1, 2, 3, 4, 5]), (9, 2, [0, 1, 2, 3, 4]), (9, 3, ["inf", 0, 1, 2, 3, 4, 5])]
    even = [(3, 1, ["inf", 0, 1, 2]), (4, 1, ["inf", 0, 1, 2]), (5, 2, ["inf", 0, 1, 2, 3, 4]), (7, 2, [0, 1, 2, 3, 4, 5]),
            (8, 2, ["inf", 0, 1, 2, 3, 4]), (9, 2, [0, 1, 2, 3, 4, 5])]
    for name, cells in (("ungerade", odd), ("gerade (Kandidat D1)", even)):
        for s, k, pts in cells:
            q, n = s + 1, len(pts)
            t = n - 2
            A = rs_set(s, k, k if name == "ungerade" else k + 1, pts)
            form = f_odd(s, k) if name == "ungerade" else f_even(s, k)
            lb = 2 * (q - 1) * q ** (t - 2)
            print(name, s, k, "|", t, n, q, "|", "mit Unendlich" if "inf" in pts else "affin", "|", len(A), form, "|",
                  "ok" if strength_ok(A, n, t, q) else "FEHLT", "|", "%.4f" % float(F(len(A) - q**t, q ** (t - 1))), "|",
                  "ja" if len(A) - q**t >= lb else "NEIN", "=" if len(A) - q**t == lb else ">")


def is_pp(m):
    for p in range(2, m + 1):
        if m % p == 0:
            while m % p == 0:
                m //= p
            return m == 1
    return False


def part_T(path):
    print("\n## T  Tabellenabgleich (ca_frame.csv): Zellen k = t+2, 3 <= t <= v-2, v-1 Primzahlpotenz, v keine Primzahlpotenz")
    print("# t k v | Tabelle N (Familie) | RS-RATIONAL (ungerade t: Satz; gerade t: Kandidat D1) | Differenz RS - Tabelle")
    for r in csv.DictReader(open(path)):
        t, v, k, N = int(r["t"]), int(r["v"]), int(r["k"]), int(r["N"])
        if k == t + 2 and 3 <= t <= v - 2 and is_pp(v - 1) and not is_pp(v):
            val = f_odd(v - 1, (t + 1) // 2) if t % 2 else f_even(v - 1, t // 2)
            print(t, k, v, "|", N, "(%s)" % r["family"], "|", val, "|", "%+d" % (val - N), "<-- unter der Tabelle" if val < N else "")


if __name__ == "__main__":
    print("# r3r4_abnahme_1208: Abnahmerechnung zu R3_KLASSENKONSTANTE, R3_UNENTBEHRLICH, R3_RS_RATIONAL")
    part_K()
    part_E()
    part_R()
    if len(sys.argv) > 1:
        part_T(sys.argv[1])
    part_U2()
    part_U1()
