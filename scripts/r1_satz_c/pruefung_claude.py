#!/usr/bin/env python3
"""Dritte, unabhaengige Pruefung R1-SATZ-C-SCHWELLE (Abnahme Claude, 07.12.2026).

Eigene Formulierung (Cramer-Regel, Fraction), nicht aus zeuge_a/zeuge_b abgeleitet.
1) Jede Zeile der CSV (q <= 10001): m, Laengen, Gewichte (exakt gleich), Positivitaet,
   Kopplung, Mittelbudgets S, R, P_b, h_b fuer b in {2q/3, m, m/2, 2m}.
2) Standardlaengen fuer jedes ungerade q von 10003 bis 1000001.
3) Kleinste Kopplungsreserve; Wortzahl des ersten Typs > N (Bemerkung "Scope").
Aufruf: python3 scripts/r1_satz_c/pruefung_claude.py data/r1_satz_c_zeugen.csv
Laufzeit ca. 2 min. Ausgabe am 07.12.: bad [] / 0, Reserve 66339/65600 bei q = 81.
"""
import csv, hashlib, sys
from fractions import Fraction as F
from math import comb, isqrt, perm


def ff(x, j):
    r = 1
    for i in range(j):
        r *= x - i
    return r


def mval(q):
    m = isqrt(16 * q)
    return m if m * m >= 16 * q else m + 1


def det(X):
    return (X[0][0] * (X[1][1] * X[2][2] - X[1][2] * X[2][1])
            - X[0][1] * (X[1][0] * X[2][2] - X[1][2] * X[2][0])
            + X[0][2] * (X[1][0] * X[2][1] - X[1][1] * X[2][0]))


def check(q, Ls, w=None):
    k = q + 2; m = mval(q); d = q * m; N = q ** 3 + d
    A = F((q - 1) * (q * q - 1), 4 * q)
    L0, L1, L2 = Ls
    ok = 3 <= L0 < L1 < L2 <= k and all(k - L <= q - 1 for L in Ls)
    rhs = [F(1), F(ff(k, 2) * (q + m), q * q + m), F(ff(k, 3) * (1 + m), q * q + m)]
    M = [[1, 1, 1], [ff(L, 2) for L in Ls], [ff(L, 3) for L in Ls]]
    D = det(M)
    ws = []
    for c in range(3):
        X = [row[:] for row in M]
        for r in range(3):
            X[r][c] = rhs[r]
        ws.append(F(det(X), D))
    ok &= all(x > 0 for x in ws)
    ok &= all(m * comb(L, 3) + F(k * m, 2) >= A for L in Ls)
    if w is not None:
        ok &= ws == w
    ER = sum(x * comb(L, 3) for x, L in zip(ws, Ls))
    ok &= k * m <= F(k * d * (q * q + d), N) and ER <= F(2 * comb(k, 3) * d, N)
    E2 = sum(x * comb(L, 2) for x, L in zip(ws, Ls))
    for b in (F(2 * q, 3), F(m), F(m, 2), F(2 * m)):
        ok &= E2 * min(F(m), b) <= (q + b) * comb(k, 2) * F(d, N)
        ok &= E2 * (1 if m > b else 0) <= (1 + F(q) / b) * comb(k, 2) * F(d, N)
    return ok


def main(path):
    print('sha256', hashlib.sha256(open(path, 'rb').read()).hexdigest())
    bad, qs, res, words = [], set(), None, []
    for r in csv.DictReader(open(path)):
        q = int(r['q']); qs.add(q); m = int(r['m']); k = q + 2
        Ls = (int(r['L0']), int(r['L1']), int(r['L2']))
        if m != mval(q) or not check(q, Ls, [F(r['w0']), F(r['w1']), F(r['w2'])]):
            bad.append(q)
        x = (F(m * comb(Ls[0], 3)) + F(k * m, 2)) / F((q - 1) * (q * q - 1), 4 * q)
        if res is None or x < res[0]:
            res = (x, q)
        if not q * comb(k, Ls[0]) * perm(q - 1, k - Ls[0]) > q ** 3 + q * m:
            words.append(q)
    print('rows', len(qs), 'odd 3..10001:', qs == set(range(3, 10002, 2)), 'bad', bad)
    std = lambda q: (isqrt(9 * q) // 4, 2 * isqrt(q), 12 * isqrt(q))
    bad2 = [q for q in range(10003, 1000002, 2) if not check(q, std(q))]
    print('standard 10003..1000001 bad', len(bad2), bad2[:5])
    print('min reserve q<=10001', res[0], 'at q =', res[1])
    print('word count <= N at', words)
    return 0 if not bad and not bad2 and not words else 1


if __name__ == '__main__':
    sys.exit(main(sys.argv[1]))
