#!/usr/bin/env python3
"""R1-VIER-SPALTEN, Stufe 0, Beleg zu Bedingung (2).

Prueft exakt (Fraction), dass das Gleichmass U_c (jedes Wort aus V^k mit
Gewicht c*q^(3-k), k = q+2) die Klasse K(1) erfuellt, sobald c >= 1 + 3/(5q):
  g(r,s) = 1 - (1/c)*[a(r,s) >= 3],  rho_r = g(r,.)*w
  (B) 0 <= g <= 1, g symmetrisch, Traeger von rho_r im Traeger von w
  (F) rho_r(F_J(r)) = n_J(r|J) - 1 fuer alle Tripel J
  (L) T >= C_q - D/2 + (q+1)/(2q)*E fuer alle j, sigma != r_j   (LP+)
Kein Test des Zeugen aus R1_EXPONENT_32 Abschnitt 2.1, keine echten Arrays
(beides Stufe 1). Nur Standardbibliothek.
"""
from fractions import Fraction as F
from itertools import combinations, product
from math import comb
import sys


def check(q, c, rows):
    k = q + 2
    words = list(product(range(q), repeat=k))
    wt = c * F(1, q ** (k - 3))
    N = wt * len(words)
    # Projektionen aus der Aufzaehlung, nicht aus der Formel
    n2, n3 = {}, {}
    for J in combinations(range(k), 2):
        t = {}
        for s in words:
            u = (s[J[0]], s[J[1]])
            t[u] = t.get(u, 0) + wt
        n2[J] = t
    for J in combinations(range(k), 3):
        t = {}
        for s in words:
            u = (s[J[0]], s[J[1]], s[J[2]])
            t[u] = t.get(u, 0) + wt
        n3[J] = t
    cover = min(min(t.values()) for t in n3.values())
    cells3 = all(len(t) == q ** 3 for t in n3.values())
    Cq = F(q * q - 1, 4 * q)
    okB = okF = okL = True
    slack_min = None
    for r in rows:
        agree = [tuple(i for i in range(k) if s[i] == r[i]) for s in words]
        g = [1 - (F(1) / c if len(A) >= 3 else 0) for A in agree]
        okB &= all(0 <= x <= 1 for x in g)
        # Symmetrie: g haengt nur von a(r,s) = a(s,r) ab; hier fuer r
        # gegen das Bild von r unter s nachgezaehlt
        for s, A, x in zip(words, agree, g):
            back = sum(1 for i in range(k) if r[i] == s[i])
            okB &= (x == 1 - (F(1) / c if back >= 3 else 0))
        # (F)
        fib = {J: F(0) for J in combinations(range(k), 3)}
        for A, x in zip(agree, g):
            if len(A) >= 3 and x:
                for J in combinations(A, 3):
                    fib[J] += x * wt
        for J in fib:
            okF &= (fib[J] == n3[J][(r[J[0]], r[J[1]], r[J[2]])] - 1)
        # (L)
        for j in range(k):
            T = {sg: F(0) for sg in range(q) if sg != r[j]}
            for s, A, x in zip(words, agree, g):
                if s[j] != r[j]:
                    T[s[j]] += x * wt * comb(len(A), 3)
            for sg in T:
                D = sum(n2[tuple(sorted((j, i)))][
                        (sg, r[i]) if j < i else (r[i], sg)] - q
                        for i in range(k) if i != j)
                E = F(0)
                for i, i2 in combinations([i for i in range(k) if i != j], 2):
                    J = tuple(sorted((j, i, i2)))
                    u = tuple(sg if x_ == j else r[x_] for x_ in J)
                    E += n3[J][u] - 1
                rhs = Cq - D / 2 + F(q + 1, 2 * q) * E
                sl = T[sg] - rhs
                slack_min = sl if slack_min is None else min(slack_min, sl)
                okL &= (sl >= 0)
    pred = F(q * q - 1, 4) * (F(5, 3) * (c - 1) - F(1, q))
    print(f"q={q} k={k} c={c} N={N} d={N - q**3} Gewicht={wt} "
          f"Zeilen={len(rows)} Zellen3={cells3} minTripel={cover} "
          f"(B)={okB} (F)={okF} (L)={okL} minReserve={slack_min} "
          f"Formel={pred} gleich={slack_min == pred}")
    return okB and okF and okL


def main():
    res = []
    for q, allrows in [(3, True), (5, False)]:
        k = q + 2
        words = list(product(range(q), repeat=k))
        rows = words if allrows else [tuple([0] * k),
                                      tuple(i % q for i in range(k)),
                                      tuple((i * i + 1) % q for i in range(k))]
        cs = [("Grenze", 1 + F(3, 5 * q)), ("ganzzahlig", F(2)),
              ("NEG", 1 + F(1, 2 * q))]
        for name, c in cs:
            print(name, end=": ")
            res.append((name, check(q, c, rows)))
    ok = all(v for n, v in res if n != "NEG") and \
        not any(v for n, v in res if n == "NEG")
    print("GESAMT", "PASS" if ok else "FAIL")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
