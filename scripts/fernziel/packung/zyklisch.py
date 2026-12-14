#!/usr/bin/env python3
"""Perfekte Ursprungsmuster (Bedingung (M)) fuer q prim, ohne Tafeln.

  pruefe_M(q, P)            Bedingung (M) fuer ganzzahlige Punkte P mod q
  bahn(q, r, s)             P = {(lam^x, lam^(s x)) : x in Z_r}, lam von
                            Ordnung r (Bahn einer Diagonalmatrix); (M) haengt
                            dann nur von der Differenz b - a ab
  haeufigkeit(P, qmax)      alle Primzahlen q <= qmax, q = 1 mod (r-1), fuer
                            die dieselben ganzzahligen Punkte (M) erfuellen

  doppel(m, qmin, qmax)     r = 2m Punkte als zwei Bahnen von diag(lam, lam^2),
                            lam von Ordnung m: (1,1)-Bahn und B-Bahn, B frei
                            (fuer gerades r gibt es keine volle Bahn: a, b,
                            a-b muessten alle zu r teilerfremd sein)

Aufruf:
  zyklisch.py bahn r qmax [anzahl]
  zyklisch.py doppel m qmin qmax [anzahl]
  zyklisch.py fest qmax a1 b1 ... ar br
"""
import sys
from itertools import combinations


def primzahlen(grenze):
    sieb = bytearray([1]) * (grenze + 1)
    sieb[:2] = b"\0\0"
    for i in range(2, int(grenze ** 0.5) + 1):
        if sieb[i]:
            sieb[i * i::i] = bytearray(len(sieb[i * i::i]))
    return [i for i in range(grenze + 1) if sieb[i]]


def pruefe_M(q, P):
    """(M): fuer i < j sind die Werte det(u_k, u_i - u_j), k != j, ungleich 0
    und liegen in r-1 verschiedenen Nebenklassen der Untergruppe vom Index
    r-1.  Klassen ueber v^((q-1)/(r-1)) (ohne diskreten Logarithmus)."""
    r = len(P)
    n = r - 1
    if (q - 1) % n:
        return False
    ex = (q - 1) // n
    for i, j in combinations(range(r), 2):
        wa, wb = P[i][0] - P[j][0], P[i][1] - P[j][1]
        kl = set()
        for k in range(r):
            if k == j:
                continue
            v = (P[k][0] * wb - P[k][1] * wa) % q
            if v == 0:
                return False
            kl.add(pow(v, ex, q))
        if len(kl) != n:
            return False
    return True


def element_der_ordnung(q, r):
    for g in range(2, q):
        lam = pow(g, (q - 1) // r, q)
        if all(pow(lam, r // p, q) != 1 for p in range(2, r + 1)
               if r % p == 0 and all(p % t for t in range(2, p))):
            return lam
    return None


def bahn(q, r, s):
    lam = element_der_ordnung(q, r)
    return [(pow(lam, x, q), pow(lam, s * x, q)) for x in range(r)]


def bahn_ok(q, r, s, lam):
    """(M) fuer die Bahn; wegen der Drehsymmetrie genuegen Paare (0, d)."""
    n = r - 1
    ex = (q - 1) // n
    mu = pow(lam, s, q)
    for d in range(1, r // 2 + 1):
        A = (1 - pow(mu, d, q)) % q
        Bq = (1 - pow(lam, d, q)) % q
        kl = set()
        for k in range(r):
            if k == d:
                continue
            v = (pow(lam, k, q) * A - pow(mu, k, q) * Bq) % q
            if v == 0:
                return False
            c = pow(v, ex, q)
            if c in kl:
                return False
            kl.add(c)
    return True


def doppel(q, m, anzahl):
    """Zwei Bahnen der Laenge m unter diag(lam, lam^2); r = 2m."""
    r = 2 * m
    n = r - 1
    ex = (q - 1) // n
    lam = element_der_ordnung(q, m)
    kl = [pow(v, ex, q) for v in range(q)]
    kl[0] = -1
    bahnA = [(pow(lam, x, q), pow(lam, 2 * x, q)) for x in range(m)]
    # Paare modulo Drehung: (A0, Ad), (B0, Bd) fuer d <= m//2, (A0, Bx) alle x
    treffer = []
    tests = 0
    for b1 in range(1, q):
        for b2 in range(1, q):
            tests += 1
            P = bahnA + [(b1 * a % q, b2 * c % q) for a, c in bahnA]
            ok = True
            paare = ([(0, m + x) for x in range(m)]
                     + [(0, d) for d in range(1, m // 2 + 1)]
                     + [(m, m + d) for d in range(1, m // 2 + 1)])
            for i, j in paare:
                wa, wb = P[i][0] - P[j][0], P[i][1] - P[j][1]
                ges = set()
                for k in range(r):
                    if k == j:
                        continue
                    c = kl[(P[k][0] * wb - P[k][1] * wa) % q]
                    if c < 0 or c in ges:
                        ok = False
                        break
                    ges.add(c)
                if not ok:
                    break
            if ok:
                assert pruefe_M(q, P), "Symmetrieargument verletzt"
                treffer.append(P)
                if len(treffer) >= anzahl:
                    return treffer, tests
    return treffer, tests


def ggt(a, b):
    while b:
        a, b = b, a % b
    return a


def main():
    if sys.argv[1] == "bahn":
        r, qmax = int(sys.argv[2]), int(sys.argv[3])
        anzahl = int(sys.argv[4]) if len(sys.argv) > 4 else 3
        m = r * (r - 1)
        print(f"# Bahnmuster r={r}: Primzahlen q = 1 mod {m}, q <= {qmax}")
        kand = [q for q in primzahlen(qmax) if q % m == 1]
        ss = [s for s in range(2, r) if ggt(s - 1, r) == 1 and ggt(s, r) == 1]
        gef = 0
        tests = 0
        for q in kand:
            lam = element_der_ordnung(q, r)
            for s in ss:
                tests += 1
                if bahn_ok(q, r, s, lam):
                    P = bahn(q, r, s)
                    assert pruefe_M(q, P), "Symmetrieargument verletzt"
                    print(f"TREFFER q={q} r={r} s={s} lambda={lam} P="
                          + " ".join(f"{a} {b}" for a, b in P), flush=True)
                    gef += 1
                    if gef >= anzahl:
                        break
            if gef >= anzahl:
                break
        print(f"# ENDE r={r}: {gef} Treffer, {tests} Tests (q, s), "
              f"{len(kand)} Primzahlen im Bereich, Exponenten s in {ss}")
    elif sys.argv[1] == "doppel":
        m, qmin, qmax = int(sys.argv[2]), int(sys.argv[3]), int(sys.argv[4])
        anzahl = int(sys.argv[5]) if len(sys.argv) > 5 else 1
        r = 2 * m
        mod = m * (r - 1) // ggt(m, r - 1)
        print(f"# Doppelbahn r={r}: Primzahlen q = 1 mod {mod}, "
              f"{qmin} <= q <= {qmax}")
        for q in primzahlen(qmax):
            if q < qmin or q % mod != 1:
                continue
            tr, tests = doppel(q, m, anzahl)
            for P in tr:
                print(f"TREFFER q={q} r={r} P="
                      + " ".join(f"{a} {b}" for a, b in P), flush=True)
            print(f"q={q}: {len(tr)} Treffer, {tests} Tests", flush=True)
            if tr:
                break
    elif sys.argv[1] == "fest":
        qmax = int(sys.argv[2])
        z = [int(a) for a in sys.argv[3:]]
        P = list(zip(z[0::2], z[1::2]))
        r = len(P)
        kand = [q for q in primzahlen(qmax) if q % (r - 1) == 1 and q > r]
        tr = [q for q in kand if pruefe_M(q, P)]
        print(f"# feste ganzzahlige Punkte P={P}, r={r}")
        print(f"Primzahlen q = 1 mod {r - 1}, q <= {qmax}: {len(kand)}; "
              f"davon mit (M): {len(tr)}  (Anteil {len(tr) / len(kand):.5f})")
        print("erste Treffer:", tr[:25])


if __name__ == "__main__":
    main()
