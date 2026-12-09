"""Abnahme KORANG4-SUCHE, erster Durchgang (PR #315): eigene Nachrechnung.

Unabhaengig vom Liefercode geschrieben (Prüfer: Claude, Orchestrator R3/R4).
Aufruf: python3 -I abnahme_korang4_check.py <CA_4250_5_7_5.txt>
Prueft fuer q = 5:
  1. F0-Modell: Zahl L der verschiedenen Ebenen <l_i,l_j>, Bedingungen, Variablen.
  2. Nebenklassen-Kriterium fuer das bekannte W (34) und die Loesung (35),
     Ueberdeckungszahlen je Bedingung.
  3. Ausrollen S = Lambda^{-1}(W): Groesse, Gleichheit mit dem ca-tools-Array,
     direkte Pruefung als CA der Staerke 5 (beide W).
  4. LP-Relaxation des F0-Modells (untere Schranke, falls scipy vorhanden).
  5. Explizite Matrix aus GL(4,5), die FA auf F0 abbildet (bis auf Skalierung
     und Reihenfolge der Spalten).
  6. K4-Ungleichung q^2(q-1) <= (q+1)d + J d(d+1) mit J = C(7,2): kleinstes d.
"""
import itertools
import sys
from collections import Counter

Q = 5
F0 = [(4, 2, 0, 0), (3, 3, 0, 0), (2, 4, 0, 0), (1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
FA = [(1, 0, 0, 0), (1, 1, 0, 0), (1, 2, 0, 0), (1, 3, 0, 0), (1, 4, 0, 0), (0, 0, 1, 0), (0, 0, 0, 1)]
W34 = ("0000 0023 0042 0113 0201 0344 0430 1010 1043 1111 1204 1334 1420 1442 2041 2104 2231 "
       "2322 2340 2413 3014 3133 3202 3221 3240 3313 3401 4032 4120 4142 4203 4212 4301 4424")
W35 = ("0000 4100 3200 2110 1020 4220 4430 4340 3440 3101 0411 4021 3321 2231 1341 2102 4412 "
       "0122 3032 1232 0332 1142 2303 1403 4113 0023 3233 0243 4404 3014 1214 0314 2424 2134 2044")


def parse(s):
    return [tuple(int(c) for c in t) for t in s.split()]


def add(a, b):
    return tuple((x + y) % Q for x, y in zip(a, b))


def smul(c, a):
    return tuple((c * x) % Q for x in a)


def span2(a, b):
    return frozenset(add(smul(s, a), smul(t, b)) for s in range(Q) for t in range(Q))


def planes(lams):
    return sorted({span2(a, b) for a, b in itertools.combinations(lams, 2)}, key=lambda u: sorted(u))


def coset_key(w, U):
    return min(add(w, u) for u in U)


def cover_profile(W, Us):
    missing, hist = 0, Counter()
    for U in Us:
        cnt = Counter(coset_key(w, U) for w in W)
        missing += Q * Q - len(cnt)
        for c in {coset_key(v, U) for v in itertools.product(range(Q), repeat=4)}:
            hist[cnt.get(c, 0)] += 1
    return missing, dict(sorted(hist.items()))


def unroll(W, lams):
    Wset = set(W)
    S = []
    for x in itertools.product(range(Q), repeat=len(lams)):
        img = (0, 0, 0, 0)
        for xi, l in zip(x, lams):
            if xi:
                img = add(img, smul(xi, l))
        if img in Wset:
            S.append(x)
    return S


def is_ca(S, t, k):
    bad = 0
    for cols in itertools.combinations(range(k), t):
        seen = {tuple(r[c] for c in cols) for r in S}
        bad += Q ** t - len(seen)
    return bad


def norm(v):
    for x in v:
        if x:
            inv = pow(x, Q - 2, Q)
            return smul(inv, v)
    return v


def matvec(M, v):
    return tuple(sum(M[i][j] * v[j] for j in range(4)) % Q for i in range(4))


def main():
    print("== Abnahme KORANG4-SUCHE (q = 5), eigene Rechnung")
    W0, W1 = parse(W34), parse(W35)
    print("|W34| =", len(W0), "distinct", len(set(W0)), "| |W35| =", len(W1), "distinct", len(set(W1)))
    Us = planes(F0)
    print("1. F0: L =", len(Us), "Bedingungen =", len(Us) * Q * Q, "Variablen =", Q ** 4,
          "Nichtnull =", len(Us) * Q ** 4)
    for name, W in (("W34", W0), ("W35", W1)):
        miss, hist = cover_profile(W, Us)
        print(f"2. {name}: 0 in W: {(0,0,0,0) in W}; fehlende Nebenklassen = {miss}; Ueberdeckung je Bedingung = {hist}")
    ref = [tuple(int(c) for c in line.split()) for line in open(sys.argv[1]) if line.strip()]
    for name, W in (("W34", W0), ("W35", W1)):
        S = unroll(W, F0)
        line = f"3. {name}: |S| = {len(S)} (= 125*|W|: {len(S) == 125 * len(W)}); CA-Defizit t=5 = {is_ca(S, 5, 7)}"
        if name == "W34":
            line += f"; gleich ca-tools-Array: {set(S) == set(ref)} (|ref| = {len(ref)}, distinct {len(set(ref))})"
        print(line)
    print("   ca-tools-Array selbst: CA-Defizit t=5 =", is_ca(ref, 5, 7))
    try:
        import numpy as np
        from scipy.optimize import linprog
        pts = list(itertools.product(range(Q), repeat=4))
        idx = {p: i for i, p in enumerate(pts)}
        rows = []
        for U in Us:
            for c in sorted({coset_key(v, U) for v in pts}):
                r = np.zeros(len(pts))
                for u in U:
                    r[idx[add(c, u)]] = 1
                rows.append(r)
        A = -np.array(rows)
        b = -np.ones(len(rows))
        bounds = [(0, 1)] * len(pts)
        bounds[idx[(0, 0, 0, 0)]] = (1, 1)
        res = linprog(np.ones(len(pts)), A_ub=A, b_ub=b, bounds=bounds, method="highs")
        print(f"4. LP-Relaxation F0 (x_0 = 1): {res.status} Wert = {res.fun:.6f}")
    except ImportError as e:
        print("4. LP-Relaxation entfaellt:", e)
    F0n = {norm(l) for l in F0}
    found = None
    for a, b, c, d in itertools.product(range(Q), repeat=4):
        if (a * d - b * c) % Q == 0:
            continue
        M = [[a, b, 0, 0], [c, d, 0, 0], [0, 0, 1, 0], [0, 0, 0, 1]]
        if {norm(matvec(M, l)) for l in FA} == F0n:
            found = M
            break
    print("5. M in GL(4,5) mit M*FA = F0 (projektiv):", found,
          "| L(FA) =", len(planes(FA)))
    if found:
        print("   Bilder:", [(l, matvec(found, l)) for l in FA])
    J = 21
    dmin = next(d for d in range(1, 100) if Q * Q * (Q - 1) <= (Q + 1) * d + J * d * (d + 1))
    print("6. K4 (J = 21): kleinstes d mit q^2(q-1) <= (q+1)d + J d(d+1):", dmin,
          "| delta(W34) =", len(W0) - Q * Q, "delta(W35) =", len(W1) - Q * Q)


if __name__ == "__main__":
    main()
