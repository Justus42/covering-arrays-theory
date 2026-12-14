#!/usr/bin/env python3
"""Klassen der lateinischen Quadrate Lam der Ordnung n = q-1 auf {1..n}
unter der Symmetriegruppe der normierten Sternfrage.

Gruppe G = S_n x S_3:
  * pi in S_n wirkt simultan auf Zeilen, Spalten und Symbole
    (Lam'(pi x, pi y) = pi Lam(x, y));  das ist die simultane Umbenennung
    der Werte 1..n aller drei Raumkoordinaten und der Farben, die die
    Normierung lam(c e_i) = c erhaelt;
  * sigma in S_3 permutiert die drei Raumkoordinaten; der Graph
    {(x, y, Lam(x, y))} geht in eine Konjugierte (Parastrophe) ueber.
Beide sind Symmetrien des ganzen Problems (stern_cnf.py), also genuegt je
Bahn ein Vertreter.

Ausgabe: je Zeile ein Vertreter als n*n Ziffern (zeilenweise) und die
Bahnlaenge; am Ende die Probe sum(Bahnlaengen) = Zahl aller Quadrate.

Aufruf: lam_klassen.py <q>
"""
import sys
from itertools import permutations


def alle_quadrate(n):
    """Alle lateinischen Quadrate auf {1..n} als Tupel der Laenge n*n."""
    zeilen = list(permutations(range(1, n + 1)))
    erg = []

    def rek(teil, spalten):
        if len(teil) == n:
            erg.append(tuple(v for z in teil for v in z))
            return
        for z in zeilen:
            if all(z[j] not in spalten[j] for j in range(n)):
                rek(teil + [z], [spalten[j] | {z[j]} for j in range(n)])

    rek([], [set() for _ in range(n)])
    return erg


def bild(Q, n, pi, sigma):
    """Bild des Graphen {(x, y, Q[x,y])} unter Koordinatenpermutation sigma
    und simultaner Umbenennung pi (pi[v-1] = neuer Wert von v)."""
    neu = [0] * (n * n)
    for x in range(1, n + 1):
        for y in range(1, n + 1):
            t = (x, y, Q[(x - 1) * n + (y - 1)])
            t = tuple(t[sigma[i]] for i in range(3))
            t = tuple(pi[v - 1] for v in t)
            neu[(t[0] - 1) * n + (t[1] - 1)] = t[2]
    return tuple(neu)


def main():
    q = int(sys.argv[1])
    n = q - 1
    Qs = alle_quadrate(n)
    gesehen = set()
    klassen = []
    pis = list(permutations(range(1, n + 1)))
    sigmas = list(permutations(range(3)))
    for Q in Qs:  # lexikographisch aufsteigend erzeugt
        if Q in gesehen:
            continue
        bahn = {bild(Q, n, pi, s) for pi in pis for s in sigmas}
        assert Q == min(bahn)
        gesehen |= bahn
        klassen.append((Q, len(bahn)))
    print(f"# q={q} n={n} Quadrate={len(Qs)} Klassen={len(klassen)}")
    for Q, l in klassen:
        print("".join(map(str, Q)), l)
    s = sum(l for _, l in klassen)
    assert s == len(Qs) == len(gesehen)
    print(f"# Probe: Summe der Bahnlaengen = {s} = Zahl der Quadrate")


if __name__ == "__main__":
    main()
