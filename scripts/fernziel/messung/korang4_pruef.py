"""KORANG4-SUCHE, Programm B: zweite, getrennt geschriebene Pruefung des Kriteriums.

Weg: fuer jedes Paar i < j die Annullatoren a, b von U = <l_i, l_j> (alle a mit
a.l_i = a.l_j = 0, Brute Force ueber F_q^4) bestimmen und pruefen, dass
w -> (a.w, b.w) die Menge W auf ganz F_q^2 abbildet. Koerperarithmetik ohne Tabellen,
jedes Produkt direkt als Polynomprodukt modulo f (dieselben Polynome wie Programm A,
sonst waeren die Koordinaten nicht vergleichbar):
  F_4: x^2+x+1 ueber F_2;  F_8: x^3+x+1 ueber F_2;  F_9: x^2+1 ueber F_3.
Rang 4 von Lambda: einziger Annullator aller Spalten ist 0.

Aufruf: python3 korang4_pruef.py <ergebnis.json> [...]   (liest lambdas, W_koord)
"""
import json
import sys
from itertools import product

FIELD = {3: (3, 1, None), 5: (5, 1, None), 7: (7, 1, None),
         4: (2, 2, [1, 1]), 8: (2, 3, [1, 1, 0]), 9: (3, 2, [1, 0])}
# f = x^m + sum_{i<m} f_i x^i  mit (f_0, ..., f_{m-1}) wie oben


def _coef(a, p, m):
    return [(a // p ** i) % p for i in range(m)]


def fadd(q, a, b):
    p, m, _ = FIELD[q]
    if m == 1:
        return (a + b) % p
    ca, cb = _coef(a, p, m), _coef(b, p, m)
    return sum(((ca[i] + cb[i]) % p) * p ** i for i in range(m))


def fmul(q, a, b):
    p, m, f = FIELD[q]
    if m == 1:
        return (a * b) % p
    ca, cb = _coef(a, p, m), _coef(b, p, m)
    pr = [0] * (2 * m)
    for i in range(m):
        for j in range(m):
            pr[i + j] += ca[i] * cb[j]
    for d in range(2 * m - 1, m - 1, -1):
        c = pr[d] % p
        pr[d] = 0
        for i in range(m):
            pr[d - m + i] -= c * f[i]
    return sum((pr[i] % p) * p ** i for i in range(m))


def dot(q, a, x):
    s = 0
    for ai, xi in zip(a, x):
        s = fadd(q, s, fmul(q, ai, xi))
    return s


def field_tables_equal(q, add, mul):
    return all(add[a][b] == fadd(q, a, b) and mul[a][b] == fmul(q, a, b)
               for a in range(q) for b in range(q))


def annihilators(q, vecs):
    return [a for a in product(range(q), repeat=4)
            if all(dot(q, a, v) == 0 for v in vecs)]


def criterion_dual(q, lambdas, W):
    """W: Liste von Koordinatentupeln. True genau dann, wenn W + U = F_q^4 fuer alle Paare."""
    lambdas = [tuple(l) for l in lambdas]
    W = [tuple(w) for w in W]
    if len(annihilators(q, lambdas)) != 1:
        raise ValueError("Lambda nicht surjektiv")
    for i in range(len(lambdas)):
        for j in range(i + 1, len(lambdas)):
            ann = annihilators(q, [lambdas[i], lambdas[j]])
            if len(ann) != q * q:
                raise ValueError(f"Spalten {i}, {j} abhaengig")
            a = next(x for x in ann if any(x))
            # b: Annullator, der kein Vielfaches von a ist
            mult = {tuple(fmul(q, c, ai) for ai in a) for c in range(q)}
            b = next(x for x in ann if x not in mult)
            img = {(dot(q, a, w), dot(q, b, w)) for w in W}
            if len(img) != q * q:
                return False
    return True


def main():
    bad = 0
    for path in sys.argv[1:]:
        rec = json.load(open(path))
        q = rec["q"]
        if not rec.get("W_koord"):
            print(path, "keine Loesung")
            continue
        W = [tuple(int(c) for c in s) for s in rec["W_koord"]]
        ok = criterion_dual(q, rec["lambdas"], W)
        has0 = (0, 0, 0, 0) in W
        print(f"{rec['id']}: |W| = {len(W)}, Kriterium B = {ok}, 0 in W = {has0}")
        bad += (not ok)
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
