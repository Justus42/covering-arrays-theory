#!/usr/bin/env python3
"""CNF (DIMACS) fuer die Sternfrage aus Lemma K (Schubfach 2, §5).

Frage: Gibt es einen lateinischen Wuerfel der Ordnung q, in dem ein 4-Flach
einen Stern (drei volle Flaechen F12, F13, F14 durch einen Punkt) enthaelt
und nur den Ueberschuss e_K = q-1 hat?

W-Bild (Koordinate 1 = Farbe, wie stern_nichtlinear.py): gesucht sind
  lam: [q]^3 -> [q]  lateinisch (jede Achsengerade regenbogenfarbig),
  W  ⊆ [q]^3         mit
    (S) W enthaelt die drei Achsengeraden durch 0,
    (G) W trifft jede Achsengerade,
    (E) jede Farbklasse von W trifft jede Ebene {x_i = c},
    (K) |W| = q^2 + q - 1.

Modell "voll" (Standard, ohne Lemma K): (K) wird exakt ersetzt durch
    (K') jede Gerade der Richtung 1 ausser der Achse traegt hoechstens einen
         Punkt von W.
  Begruendung: |W| = sum ueber die q^2 Geraden der Richtung 1 von |W ∩ l|;
  die Achse traegt q Punkte, jede andere wegen (G) mindestens einen.
  Also |W| = q^2+q-1  <=>  jede andere traegt genau einen.
Normierung (ohne Einschraenkung, Bericht §5 / stern_nichtlinear.py):
  lam(c e_i) = c fuer alle c und i = 1, 2, 3.
  (Koordinatenwerte so umbenennen, dass der Sternpunkt 0 ist; Farben so,
  dass lam(c,0,0) = c; dann die Werte von x2 und x3 mit festem 0 so, dass
  lam(0,c,0) = c und lam(0,0,c) = c.)
Keine weitere Symmetriebrechung.

Modell "kern" (benutzt Lemma K, Teil 1 und 2): W = Stern ∪ {(b, c, Lam(b,c))}
  mit Lam lateinisches Quadrat der Ordnung q-1 auf {1..q-1}. Gegenprobe.

Option --nur-W (Kontrolle): statt "lam lateinisch" nur "zwei Punkte von W
  auf einer Geraden haben verschiedene Farben". Das ist die Kernfrage ohne
  lateinische Fortsetzung (stern_kern.py): erwartet loesbar fuer q = 5..8,
  unloesbar fuer q = 3, 4.

Option --lam <n*n Ziffern> (nur mit --modell kern): Lam fest vorgeben
  (Einheitsklauseln), fuer die Zerlegung nach Klassen (lam_klassen.py).

Aufruf: stern_cnf.py <q> [--modell voll|kern] [--nur-W] [--lam Z] > datei.cnf
Variablenkarte als Kommentarzeilen "c var s x1 x2 x3 = n" und
"c var lam x1 x2 x3 a = n" am Dateianfang.
"""
import sys
from itertools import combinations, product


def baue(q, modell="voll", nur_w=False, lam_fest=None):
    P = list(product(range(q), repeat=3))
    nv = 0
    var = {}

    def neu(key):
        nonlocal nv
        nv += 1
        var[key] = nv
        return nv

    for p in P:
        neu(("s",) + p)
    for p in P:
        for a in range(q):
            neu(("lam",) + p + (a,))
    for p in P:
        for a in range(q):
            neu(("t",) + p + (a,))
    if modell == "kern":
        for x, y, d in product(range(1, q), repeat=3):
            neu(("Lam", x, y, d))

    S = lambda p: var[("s",) + p]
    L = lambda p, a: var[("lam",) + p + (a,)]
    T = lambda p, a: var[("t",) + p + (a,)]
    cl = []

    def genau_eins(lits):
        cl.append(list(lits))
        hoechstens_eins(lits)

    def hoechstens_eins(lits):
        for u, v in combinations(lits, 2):
            cl.append([-u, -v])

    def linien(i):
        for rest in product(range(q), repeat=2):
            yield rest, [rest[:i] + (c,) + rest[i:] for c in range(q)]

    # lam: genau eine Farbe je Zelle; t <-> s & lam
    for p in P:
        genau_eins([L(p, a) for a in range(q)])
        for a in range(q):
            cl.append([-T(p, a), S(p)])
            cl.append([-T(p, a), L(p, a)])
            cl.append([T(p, a), -S(p), -L(p, a)])
    for i in range(3):
        for rest, line in linien(i):
            # (G)
            cl.append([S(p) for p in line])
            for a in range(q):
                if nur_w:
                    hoechstens_eins([T(p, a) for p in line])
                else:
                    genau_eins([L(p, a) for p in line])
        # (E)
        for c in range(q):
            plane = [p for p in P if p[i] == c]
            for a in range(q):
                cl.append([T(p, a) for p in plane])
        # (S) und Normierung
        for c in range(q):
            p = tuple(c if j == i else 0 for j in range(3))
            cl.append([S(p)])
            cl.append([L(p, c)])
    if modell == "voll":
        # (K'): Richtung 1 (Index 0), alle Geraden ausser der Achse
        for rest, line in linien(0):
            if rest != (0, 0):
                hoechstens_eins([S(p) for p in line])
    elif modell == "kern":
        Lam = lambda x, y, d: var[("Lam", x, y, d)]
        F1 = range(1, q)
        for x in F1:
            for y in F1:
                genau_eins([Lam(x, y, d) for d in F1])
                genau_eins([Lam(x, d, y) for d in F1])
                genau_eins([Lam(d, x, y) for d in F1])
        for p in P:
            nz = sum(1 for v in p if v != 0)
            if nz == 3:
                cl.append([-S(p), Lam(*p)])
                cl.append([S(p), -Lam(*p)])
            elif nz == 2:
                cl.append([-S(p)])
            # nz <= 1: Sternpunkt, schon gesetzt
        if lam_fest is not None:
            n = q - 1
            assert len(lam_fest) == n * n
            for x in F1:
                for y in F1:
                    cl.append([Lam(x, y, int(lam_fest[(x - 1) * n + (y - 1)]))])
    else:
        raise SystemExit("unbekanntes Modell")
    return nv, var, cl


def main():
    args = sys.argv[1:]
    q = int(args[0])
    modell = args[args.index("--modell") + 1] if "--modell" in args else "voll"
    nur_w = "--nur-W" in args
    lam_fest = args[args.index("--lam") + 1] if "--lam" in args else None
    if lam_fest is not None and modell != "kern":
        raise SystemExit("--lam nur mit --modell kern")
    nv, var, cl = baue(q, modell, nur_w, lam_fest)
    out = sys.stdout
    out.write(f"c stern_cnf.py q={q} modell={modell} nur_W={nur_w} lam={lam_fest}\n")
    for key, n in var.items():
        if key[0] in ("s", "lam"):
            out.write("c var " + " ".join(map(str, key)) + f" = {n}\n")
    out.write(f"p cnf {nv} {len(cl)}\n")
    for c in cl:
        out.write(" ".join(map(str, c)) + " 0\n")


if __name__ == "__main__":
    main()
