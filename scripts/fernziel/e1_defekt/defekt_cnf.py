#!/usr/bin/env python3
"""defekt_cnf.py q r [--typ 2|1] [--sb]: CNF fuer die e=1-Defektfrage (Lemma C, Nr. 157).

L = {x in F_q^r : sum x_i = 0}. Gesucht S in L mit (nach Translation c = 0)
  Typ 2 (Frage):      0 nicht in S, |S cap F_ij(0)| = 2, jede andere 2-Flaeche genau 1 Punkt.
  Typ 1 (Kontrolle):  0 in S,       |S cap F_ij(0)| = 2, jede andere 2-Flaeche genau 1 Punkt.
Daraus folgt |S| = q^(r-2) + 1 (die Flaechen eines Typs zerlegen L).

Nur die additive Gruppe von F_q geht ein: F_q = (Z_p)^k, Elemente als ganze Zahlen 0..q-1
mit Basis-p-Ziffern, Addition ziffernweise mod p (also F_8 = Z_2^3, F_9 = Z_3^2, nicht Z_8, Z_9).
--sb: Symmetriebrechung s(e_1 - e_2) = 1 (Typ 2). Begruendung: x -> a*x (a in F_q^*) erhaelt L,
alle Flaechen und 0; F_q^* wirkt transitiv auf die q-1 Punkte a(e_1 - e_2) von F_12(0)\\{0}.
--lokal m (Diagnose, Relaxierung): nur Bedingungen fuer Flaechen, deren Werte ausserhalb {i,j}
mindestens m Nullen haben; m = r-3: nur Flaechen in 3-Flachs durch 0.
Variablen: Punkt Nr. v+1 = Punkt mit Index v in der Aufzaehlung (x_1..x_{r-1}) lexikographisch.
"""
import sys, itertools

def faktor(q):
    for p in range(2, q + 1):
        if q % p == 0:
            k, m = 0, q
            while m % p == 0:
                m //= p; k += 1
            if m != 1:
                sys.exit(f"q={q} ist keine Primzahlpotenz")
            return p, k

def gruppe(q):
    p, k = faktor(q)
    def ziff(a):
        return [(a // p**i) % p for i in range(k)]
    def zahl(d):
        return sum(c * p**i for i, c in enumerate(d))
    add = [[zahl([(x + y) % p for x, y in zip(ziff(a), ziff(b))]) for b in range(q)] for a in range(q)]
    neg = [zahl([(-x) % p for x in ziff(a)]) for a in range(q)]
    return add, neg

def punkte(q, r):
    add, neg = gruppe(q)
    P = []
    for t in itertools.product(range(q), repeat=r - 1):
        s = 0
        for a in t:
            s = add[s][a]
        P.append(t + (neg[s],))
    return P, add, neg

def flaechen(P, r):
    """dict (i,j) -> dict schluessel -> Liste von Punktindizes."""
    F = {}
    for i, j in itertools.combinations(range(r), 2):
        aussen = [m for m in range(r) if m not in (i, j)]
        D = {}
        for v, x in enumerate(P):
            D.setdefault(tuple(x[m] for m in aussen), []).append(v)
        F[(i, j)] = D
    return F

def main():
    a = sys.argv[1:]
    q, r = int(a[0]), int(a[1])
    typ = int(a[a.index('--typ') + 1]) if '--typ' in a else 2
    sb = '--sb' in a
    lokal = int(a[a.index('--lokal') + 1]) if '--lokal' in a else 0
    P, add, neg = punkte(q, r)
    idx = {x: v for v, x in enumerate(P)}
    F = flaechen(P, r)
    null = idx[tuple([0] * r)]
    K = []
    K.append([(null + 1) if typ == 1 else -(null + 1)])
    for (i, j), D in F.items():
        aussen = [m for m in range(r) if m not in (i, j)]
        for key, vs in D.items():
            if sum(1 for c in key if c == 0) < lokal:
                continue  # Diagnose: nur Flaechen mit >= lokal Nullen im Schluessel
            lits = [v + 1 for v in vs]
            if all(c == 0 for c in key):  # F_ij(0): genau 2
                for t in itertools.combinations(lits, 3):
                    K.append([-l for l in t])
                for l in lits:
                    K.append([m for m in lits if m != l])
            else:  # genau 1
                K.append(lits)
                for x, y in itertools.combinations(lits, 2):
                    K.append([-x, -y])
    if sb:
        if typ != 2:
            sys.exit("--sb nur fuer Typ 2")
        x = [0] * r; x[0] = 1; x[1] = neg[1]
        K.append([idx[tuple(x)] + 1])
    print(f"c e1_defekt q={q} r={r} typ={typ} sb={sb} lokal={lokal} add=(Z_p)^k")
    print(f"p cnf {len(P)} {len(K)}")
    out = sys.stdout
    for k in K:
        out.write(" ".join(map(str, k)) + " 0\n")

if __name__ == "__main__":
    main()
