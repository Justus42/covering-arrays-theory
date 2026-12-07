#!/usr/bin/env python3
"""R1-SATZ-C-SCHWELLE, Implementierung A (fractions, Gauss-Elimination).

Prueft fuer jedes ungerade q in [QMIN, QMAX] den Einblock-Zeugen aus
Theorem C (docs/manuskript/r1_manuskript.tex, Sec. 6) exakt rational:
  k = q + 2, m = ceil(4 sqrt q), d = q m, A = (q-1)(q^2-1)/(4q);
  Standardlaengen L0 = floor(3 sqrt(q)/4), L1 = 2 floor(sqrt q), L2 = 12 floor(sqrt q);
  Gewichte w aus  sum w = 1, sum w (L)_2 = (k)_2 (q+m)/(q^2+m),
                  sum w (L)_3 = (k)_3 (1+m)/(q^2+m);
  Bedingungen: w_i > 0, 3 <= L0 < L1 < L2 <= k, k - L_i <= q - 1,
               m C(L_i,3) + k m / 2 >= A fuer jedes i.
Scheitern die Standardlaengen, wird das lexikographisch kleinste Tripel
(L0, L1, L2) mit denselben Bedingungen gesucht (Modus 'frei'); gibt es
keines, Modus 'keiner'.
Ausgabe (stdout): CSV  q,m,L0,L1,L2,modus,w0,w1,w2,standard_grund
(Gewichte als reduzierte Brueche; standard_grund = verletzte Bedingungen der
Standardlaengen, durch ';' getrennt, in der Reihenfolge L0<3, L2>k, ordnung,
kopplung, gewicht; leer bei Modus 'standard').
Nur Standardbibliothek.
"""
import sys
from fractions import Fraction
from math import isqrt, comb


def ff(x, j):
    r = 1
    for i in range(j):
        r *= x - i
    return r


def solve3(M, b):
    """Gauss-Elimination mit Fractions; None bei singulaerer Matrix."""
    a = [[Fraction(v) for v in row] + [Fraction(bb)] for row, bb in zip(M, b)]
    n = 3
    for c in range(n):
        p = next((r for r in range(c, n) if a[r][c] != 0), None)
        if p is None:
            return None
        a[c], a[p] = a[p], a[c]
        for r in range(n):
            if r != c and a[r][c] != 0:
                f = a[r][c] / a[c][c]
                a[r] = [x - f * y for x, y in zip(a[r], a[c])]
    return [a[i][n] / a[i][i] for i in range(n)]


def parameter(q):
    k = q + 2
    m = isqrt(16 * q - 1) + 1          # = ceil(sqrt(16 q)) = ceil(4 sqrt q), q >= 1
    A = Fraction((q - 1) * (q * q - 1), 4 * q)
    U = Fraction(ff(k, 2) * (q + m), q * q + m)
    V = Fraction(ff(k, 3) * (1 + m), q * q + m)
    return k, m, A, U, V


def pruefe(q, L, k, m, A, U, V):
    L0, L1, L2 = L
    if not (3 <= L0 < L1 < L2 <= k):
        return None
    for Li in L:
        if k - Li > q - 1:
            return None
        if m * comb(Li, 3) + Fraction(k * m, 2) < A:
            return None
    w = solve3([[1, 1, 1], [ff(x, 2) for x in L], [ff(x, 3) for x in L]], [1, U, V])
    if w is None or any(x <= 0 for x in w):
        return None
    return w


def grund(q, L, k, m, A, U, V):
    """Liste der verletzten Bedingungen (gleiche Reihenfolge wie Kopfzeile)."""
    L0, L1, L2 = L
    g = []
    if L0 < 3:
        g.append("L0<3")
    if L2 > k:
        g.append("L2>k")
    if not (L0 < L1 < L2):
        g.append("ordnung")
    if any(m * comb(x, 3) + Fraction(k * m, 2) < A for x in L):
        g.append("kopplung")
    if L0 < L1 < L2:
        w = solve3([[1, 1, 1], [ff(x, 2) for x in L], [ff(x, 3) for x in L]], [1, U, V])
        if any(x <= 0 for x in w):
            g.append("gewicht")
    return ";".join(g)


def standard(q):
    s = isqrt(q)
    return (isqrt(9 * q) // 4, 2 * s, 12 * s)


def frei(q, k, m, A, U, V):
    # untere Grenze aus der Kopplung (monoton in L); spart nur Zeit
    lo = 3
    while lo <= k and m * comb(lo, 3) + Fraction(k * m, 2) < A:
        lo += 1
    for L0 in range(lo, k + 1):
        for L1 in range(L0 + 1, k + 1):
            for L2 in range(L1 + 1, k + 1):
                w = pruefe(q, (L0, L1, L2), k, m, A, U, V)
                if w is not None:
                    return (L0, L1, L2), w
    return None, None


def fmt(x):
    return f"{x.numerator}/{x.denominator}"


def main():
    qmin = int(sys.argv[1]) if len(sys.argv) > 1 else 9
    qmax = int(sys.argv[2]) if len(sys.argv) > 2 else 1000001
    out = sys.stdout
    out.write("q,m,L0,L1,L2,modus,w0,w1,w2,standard_grund\n")
    q = qmin if qmin % 2 else qmin + 1
    while q <= qmax:
        k, m, A, U, V = parameter(q)
        L = standard(q)
        w = pruefe(q, L, k, m, A, U, V)
        modus = "standard"
        g = ""
        if w is None:
            g = grund(q, L, k, m, A, U, V)
            L, w = frei(q, k, m, A, U, V)
            modus = "frei"
            if L is None:
                out.write(f"{q},{m},,,,keiner,,,,{g}\n")
                q += 2
                continue
        out.write(f"{q},{m},{L[0]},{L[1]},{L[2]},{modus},{fmt(w[0])},{fmt(w[1])},{fmt(w[2])},{g}\n")
        q += 2


if __name__ == "__main__":
    main()
