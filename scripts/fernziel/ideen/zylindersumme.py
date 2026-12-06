#!/usr/bin/env python3
"""Zylindersumme S_min(s, t) der Rang-Bauart in der Zelle R2 (t = q-1, n = q+2, q = s+1).

Fuer einen K-Unterraum C von (K^2)^n mit dim_K C = t+1 (K = F_s) ist
  S(C) = Summe ueber projektive Codewoerter [c] von q^(Zahl der Nullstellen von c)
       = Summe ueber Teilmengen J von [n] von s^|J| * |P(C_J)|,   C_J = {c in C : c_J = 0},
und |A(C)| <= S(C). Wegen dim C_J >= t+1-2|J| gilt S(C) >= S_min mit
  S_min(s, t) = Summe_{j=0}^{floor(t/2)} C(n, j) * s^j * (s^(t+1-2j) - 1)/(s - 1).
Gleichheit S(C) = S_min gilt, wenn dim C_J = max(0, t+1-2|J|) fuer alle J.
Exakte Ganzzahlarithmetik; Dezimalwerte abgeschnitten. Nur Standardbibliothek.
Aufruf: python3 scripts/fernziel/ideen/zylindersumme.py [--out PFAD]
"""
import argparse
from fractions import Fraction
from math import comb


def trunc(fr, digits):
    sign = '-' if fr < 0 else ''
    fr = abs(fr)
    scaled = fr.numerator * 10 ** digits // fr.denominator
    return f"{sign}{scaled // 10 ** digits}.{scaled % 10 ** digits:0{digits}d}"


def s_min(s, t, n):
    return sum(comb(n, j) * s ** j * ((s ** (t + 1 - 2 * j) - 1) // (s - 1)) for j in range(t // 2 + 1))


def expectation_floor(s, q, t, n):
    prod = Fraction(1)
    for h in range(3, t + 6):
        prod *= 1 - Fraction(1, s ** h)
    return (q ** n * (1 - prod)).__floor__()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--out', default='docs/fernziel/ideen/zylindersumme.txt')
    args = ap.parse_args()
    lines = [
        '# zylindersumme: S_min(s,t) fuer die Zelle R2, t = q-1, n = q+2, q = s+1 (erzeugt von scripts/fernziel/ideen/zylindersumme.py)',
        '# S_min = Summe_{j=0}^{floor(t/2)} C(n,j) s^j (s^(t+1-2j)-1)/(s-1);  B = floor(q^n (1 - prod_{h=3}^{t+5}(1-s^-h)))',
        '# Spalten: s | q | t | S_min | q^t | x_S = S_min - q^t | x_S/q^(t-1) | x_S/((q-1)q^(t-2)) | B | x_B/q^(t-1)',
        '# Dezimalwerte: 6 Stellen, abgeschnitten, aus exakten Bruechen',
    ]
    for s in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16, 17, 19, 23, 25, 27, 29, 31, 32, 64, 128):
        q, t, n = s + 1, s, s + 3
        sm = s_min(s, t, n)
        xs = sm - q ** t
        b = expectation_floor(s, q, t, n)
        lines.append(' | '.join(str(v) for v in (
            s, q, t, sm, q ** t, xs,
            trunc(Fraction(xs, q ** (t - 1)), 6),
            trunc(Fraction(xs, (q - 1) * q ** (t - 2)), 6),
            b, trunc(Fraction(b - q ** t, q ** (t - 1)), 6))) if q <= 10 else ' | '.join(str(v) for v in (
            s, q, t, '-', '-', '-',
            trunc(Fraction(xs, q ** (t - 1)), 6),
            trunc(Fraction(xs, (q - 1) * q ** (t - 2)), 6),
            '-', trunc(Fraction(b - q ** t, q ** (t - 1)), 6))))
    lines.append('# Kontrolle t = 3 (Zelle R1 der Idee RANG-MDS, n = q+2): S_min = 2q^3 - q^2')
    for s in (2, 3, 4, 5, 7, 8, 9, 11, 13, 16):
        q = s + 1
        sm = s_min(s, 3, q + 2)
        lines.append(f'{s} | {q} | {sm} | {2 * q ** 3 - q ** 2} | {"gleich" if sm == 2 * q ** 3 - q ** 2 else "UNGLEICH"}')
    with open(args.out, 'w', encoding='utf-8') as f:
        f.write('\n'.join(lines) + '\n')


if __name__ == '__main__':
    main()
