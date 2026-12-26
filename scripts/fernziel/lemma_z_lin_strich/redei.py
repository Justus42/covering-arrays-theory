"""Lemma R, Rechenkontrolle: Richtungen von Funktionen F_p -> F_p (Redei; Lovasz-Schrijver).

Fuer f : F_p -> F_p sei D(f) = {(f(x) - f(y))/(x - y) : x != y}. Die b mit z -> f(z) - b z bijektiv sind genau
die b ausserhalb D(f). Satz (Redei 1970, Lovasz-Schrijver 1981, hier nicht nachgelesen): f nicht affin =>
|D(f)| >= (p+3)/2. Hier erschoepfend fuer p = 11, 13: Normierung f(0) = f(1) = 0 (Abziehen einer linearen
Funktion verschiebt D), f(2) in {0, 1} (Skalieren), dann Tiefensuche ueber f(3), ..., f(p-1) mit Abbruch,
sobald |D| > Schranke. Ausgabe: Zahl der normierten f mit |D| <= Schranke, getrennt nach affin / nicht affin.
"""
import sys


def search(p, bound):
    inv = [0] + [pow(x, p - 2, p) for x in range(1, p)]
    f = [0] * p
    res = {'affin': 0, 'nicht affin': 0}
    hist = {}

    def rec(x, D):
        if x == p:
            aff = all(f[z] == f[1] * z % p for z in range(p))  # f(0) = 0
            res['affin' if aff else 'nicht affin'] += 1
            k = bin(D).count('1')
            hist[k] = hist.get(k, 0) + 1
            return
        for v in range(p):
            D2 = D
            for y in range(x):
                D2 |= 1 << ((v - f[y]) * inv[(x - y) % p] % p)
            if bin(D2).count('1') <= bound:
                f[x] = v
                rec(x + 1, D2)
        f[x] = 0

    for v2 in (0, 1):
        f[0] = 0; f[1] = 0; f[2] = v2
        D = 1 << 0
        for y in (0, 1):
            D |= 1 << ((v2 - f[y]) * inv[(2 - y) % p] % p)
        if bin(D).count('1') <= bound:
            rec(3, D)
    return res, hist


if __name__ == "__main__":
    for p in map(int, sys.argv[1:]):
        b1 = (p + 1) // 2
        r, h = search(p, b1)
        print(f"p={p}: normierte f mit |D(f)| <= (p+1)/2 = {b1}: {r}")
        b2 = (p + 3) // 2
        r, h = search(p, b2)
        print(f"p={p}: normierte f mit |D(f)| <= (p+3)/2 = {b2}: {r}, Verteilung |D|: {dict(sorted(h.items()))}")
