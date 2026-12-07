#!/usr/bin/env python3
"""R1-SATZ-C-SCHWELLE, Implementierung B (nur ganze Zahlen, Orientierungstests).

Getrennt von zeuge_a.py geschrieben; gleiche Aufgabe, gleiche Ausgabe.
Alle Groessen werden mit dem Nenner D = q^2 + m (Momente) bzw. 4q (Kopplung)
ganzzahlig gemacht; Gewichte sind Quotienten von Orientierungsdeterminanten
(baryzentrische Koordinaten), gekuerzt mit gcd.

Ausgabe: CSV q,m,L0,L1,L2,modus,w0,w1,w2,standard_grund (siehe zeuge_a.py).
"""
import sys
from math import gcd, isqrt


def m_von(q):
    # kleinstes ganzes m mit m^2 >= 16 q, d. h. m = ceil(4 sqrt q)
    s = isqrt(16 * q)
    return s if s * s == 16 * q else s + 1


def l0_von(q):
    # groesstes ganzes L mit (4L)^2 <= 9q, d. h. L = floor(3 sqrt(q) / 4)
    L = isqrt(9 * q) // 4
    while 16 * (L + 1) ** 2 <= 9 * q:
        L += 1
    while 16 * L * L > 9 * q:
        L -= 1
    return L


def c3(n):
    return n * (n - 1) * (n - 2) // 6


class Fall:
    def __init__(self, q):
        self.q = q
        self.k = q + 2
        self.m = m_von(q)
        k, m = self.k, self.m
        self.D = q * q + m
        # Zielpunkt P = (X/D, Y/D)
        self.X = k * (k - 1) * (q + m)
        self.Y = k * (k - 1) * (k - 2) * (1 + m)

    def kopplung_ok(self, L):
        # m C(L,3) + k m / 2 >= (q-1)(q^2-1)/(4q), mal 4q
        q, k, m = self.q, self.k, self.m
        return 4 * q * m * c3(L) + 2 * q * k * m >= (q - 1) * (q * q - 1)

    def punkt(self, L):
        D = self.D
        return (L * (L - 1) * D, L * (L - 1) * (L - 2) * D)

    def gewichte(self, Ls):
        """Baryzentrische Koordinaten von P bzgl. der drei Kurvenpunkte.
        Rueckgabe Liste von (Zaehler, Nenner) mit Nenner > 0, oder None."""
        P = (self.X, self.Y)
        a, b, c = (self.punkt(L) for L in Ls)

        def orient(u, v, w):
            return (v[0] - u[0]) * (w[1] - u[1]) - (v[1] - u[1]) * (w[0] - u[0])

        gesamt = orient(a, b, c)
        if gesamt == 0:
            return None
        teile = [orient(P, b, c), orient(a, P, c), orient(a, b, P)]
        aus = []
        for z in teile:
            n = gesamt
            if n < 0:
                z, n = -z, -n
            g = gcd(z, n)
            aus.append((z // g, n // g))
        return aus

    def zulaessig(self, Ls):
        L0, L1, L2 = Ls
        if L0 < 3 or L2 > self.k or not (L0 < L1 < L2):
            return None
        for L in Ls:
            if self.k - L > self.q - 1 or not self.kopplung_ok(L):
                return None
        w = self.gewichte(Ls)
        if w is None or min(z for z, _ in w) <= 0:
            return None
        return w

    def grund(self, Ls):
        L0, L1, L2 = Ls
        g = []
        if L0 < 3:
            g.append("L0<3")
        if L2 > self.k:
            g.append("L2>k")
        geordnet = L0 < L1 < L2
        if not geordnet:
            g.append("ordnung")
        if not all(self.kopplung_ok(L) for L in Ls):
            g.append("kopplung")
        if geordnet:
            w = self.gewichte(Ls)
            if min(z for z, _ in w) <= 0:
                g.append("gewicht")
        return ";".join(g)

    def frei(self):
        start = 3
        while start <= self.k and not self.kopplung_ok(start):
            start += 1
        for L0 in range(start, self.k + 1):
            for L1 in range(L0 + 1, self.k + 1):
                for L2 in range(L1 + 1, self.k + 1):
                    w = self.zulaessig((L0, L1, L2))
                    if w is not None:
                        return (L0, L1, L2), w
        return None, None


def zeile(q):
    f = Fall(q)
    r = isqrt(q)
    std = (l0_von(q), 2 * r, 12 * r)
    w = f.zulaessig(std)
    if w is not None:
        Ls, modus, g = std, "standard", ""
    else:
        g = f.grund(std)
        Ls, w = f.frei()
        modus = "frei"
        if Ls is None:
            return "%d,%d,,,,keiner,,,,%s" % (q, f.m, g)
    ws = ["%d/%d" % zn for zn in w]
    return "%d,%d,%d,%d,%d,%s,%s,%s,%s,%s" % (q, f.m, Ls[0], Ls[1], Ls[2], modus, ws[0], ws[1], ws[2], g)


def main():
    a = sys.argv[1:]
    qmin = int(a[0]) if a else 9
    qmax = int(a[1]) if len(a) > 1 else 1000001
    w = sys.stdout.write
    w("q,m,L0,L1,L2,modus,w0,w1,w2,standard_grund\n")
    for q in range(qmin | 1, qmax + 1, 2):
        w(zeile(q) + "\n")


if __name__ == "__main__":
    main()
