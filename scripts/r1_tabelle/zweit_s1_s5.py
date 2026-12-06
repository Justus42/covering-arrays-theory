#!/usr/bin/env python3
"""Zweitimplementierung von S1 und S5 fuer R1-TABELLE (getrennt geschrieben, importiert nichts
aus r1_tabelle.py).  Nur Standardbibliothek.

S1: direkte Suche nach dem kleinsten d >= 0 mit  d >= 2q  oder  Q*L <= d*(B-L)
    (Q = q^2(q-1), B = C(q+1,3), L = ceil(q/4)); das ist (4.2)/(4.3) aus R1_CKRS §4.
S5: d ist ausgeschlossen, wenn es b > 0 gibt mit a + g < 1, wobei
       a^4 = X = 2 P0^3 R0 / (9 A^3),   g^2 = Y = S0 (1/2 + h0/3) / A,
       A = (q-1)(q^2-1)/(4q),  S0 = k d (q^2+d)/N,  R0 = 2 C(k,3) d/N,
       P0 = (q+b) C(k,2) d/N,  h0 = (1+q/b) C(k,2) d/N,  k = q+2, N = q^3+d.
    Entscheidung ohne Wurzel und ohne Naeherung:  a + g < 1  <=>  Y < 1  und
       (1-sqrt(Y))^4 > X  <=>  Y < 1, W := 1 + 6Y + Y^2 - X > 0 und 16 Y (1+Y)^2 < W^2.
    (Aus (1-s)^4 = 1 + 6s^2 + s^4 - 4s(1+s^2) mit s = sqrt(Y).)  Gilt das, existieren
    rationale alpha, gamma mit a < alpha, g < gamma, alpha + gamma < 1 (Dichte von Q);
    das Programm gibt solche explizit aus und prueft sie.
    Die Wahl von b: Gitter b/q = 2^(j/16), danach rationale Dreiteilungssuche mit
    decimal (60 Stellen) nur zur AUSWAHL; entschieden wird ausschliesslich exakt.
Ausgabe: eine Zeile 'S1S5 q:S1:S5 ...' wie r1_tabelle.py.
"""
from decimal import Decimal, getcontext
from fractions import Fraction

getcontext().prec = 60


def binom(n, r):
    num = 1
    den = 1
    for i in range(r):
        num *= n - i
        den *= i + 1
    return num // den


def S1(q):
    L = (q + 3) // 4
    B = binom(q + 1, 3)
    Q = q * q * (q - 1)
    d = 0
    while not (d >= 2 * q or Q * L <= d * (B - L)):
        d += 1
    return d


def XY(q, d, b):
    k = q + 2
    N = q ** 3 + d
    A = Fraction((q - 1) * (q * q - 1), 4 * q)
    S0 = Fraction(k * d * (q * q + d), N)
    R0 = Fraction(2 * binom(k, 3) * d, N)
    K2 = binom(k, 2)
    P0 = (q + b) * Fraction(K2 * d, N)
    h0 = (1 + Fraction(q) / b) * Fraction(K2 * d, N)
    X = 2 * P0 ** 3 * R0 / (9 * A ** 3)
    Y = S0 * (Fraction(1, 2) + h0 / 3) / A
    return X, Y


def below_one(X, Y):
    """Exakt: X^(1/4) + Y^(1/2) < 1 ?"""
    if Y >= 1:
        return False
    W = 1 + 6 * Y + Y * Y - X
    return W > 0 and 16 * Y * (1 + Y) ** 2 < W * W


def score_dec(q, d, b):
    X, Y = XY(q, d, b)
    x = Decimal(X.numerator) / Decimal(X.denominator)
    y = Decimal(Y.numerator) / Decimal(Y.denominator)
    return x.sqrt().sqrt() + y.sqrt()


def choose_b(q, d):
    grid = [Fraction(q) * (Fraction(2) ** (j // 16)) * Fraction(int(Decimal(2) ** (Decimal(j % 16) / 16) * 10 ** 9), 10 ** 9)
            for j in range(-16 * 12, 16 * 12)]
    best = min(range(len(grid)), key=lambda i: score_dec(q, d, grid[i]))
    lo = grid[max(best - 1, 0)]
    hi = grid[min(best + 1, len(grid) - 1)]
    for _ in range(90):
        m1 = lo + (hi - lo) / 3
        m2 = hi - (hi - lo) / 3
        if score_dec(q, d, m1) < score_dec(q, d, m2):
            hi = m2
        else:
            lo = m1
        lo = lo.limit_denominator(10 ** 12)
        hi = hi.limit_denominator(10 ** 12)
    return ((lo + hi) / 2).limit_denominator(10 ** 8)


def rational_witness(X, Y):
    """Rationale alpha, gamma mit X < alpha^4, Y < gamma^2, alpha + gamma < 1 (falls vorhanden)."""
    for digits in range(6, 80, 6):
        s = 10 ** digits
        # gamma: kleinste j/s mit (j/s)^2 > Y
        g = int((Decimal(Y.numerator) / Decimal(Y.denominator)).sqrt() * s)
        while Fraction(g, s) ** 2 <= Y:
            g += 1
        a = int((Decimal(X.numerator) / Decimal(X.denominator)).sqrt().sqrt() * s)
        while Fraction(a, s) ** 4 <= X:
            a += 1
        al, ga = Fraction(a, s), Fraction(g, s)
        if al + ga < 1:
            return al, ga
    return None


def S5(q):
    d = 1
    last = None
    while True:
        b = choose_b(q, d)
        X, Y = XY(q, d, b)
        if not below_one(X, Y):
            return d, last
        w = rational_witness(X, Y)
        assert w is not None and X < w[0] ** 4 and Y < w[1] ** 2 and w[0] + w[1] < 1
        last = (b, w[0], w[1])
        d += 1


def main():
    out = []
    for q in range(7, 102, 2):
        s1 = S1(q)
        s5, w = S5(q)
        out.append(f'{q}:{s1}:{s5}')
        print(f'q={q} S1={s1} S5={s5} Zeuge(d={s5 - 1}): b={w[0] if w else None} '
              f'alpha={w[1] if w else None} gamma={w[2] if w else None}', flush=True)
    print('S1S5', ' '.join(out))


if __name__ == '__main__':
    main()
