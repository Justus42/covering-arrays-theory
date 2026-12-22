#!/usr/bin/env python3
"""Gegenprobe zu nebenklassen.c mit anderer Formulierung und anderem Suchverfahren.

Statt der Funktionale wird die verbotene Differenzmenge direkt gebildet:
  B = { H e : Gewicht(e) <= n - t }   (Bilder der Woerter kleinen Gewichts),
S ist zulaessig, wenn keine Differenz zweier Punkte von S in B liegt (das ist woertlich
der Mindestabstand n-t+1 von C = H^{-1}(S)). Gezaehlt werden alle p-Mengen S mit 0 in S
ueber Nachbarschafts-Bitmengen (Python-Ganzzahlen).
Faelle: p = 5, 7, 11 mit (n, t) = (5, 3), alle Klassen; p = 11 mit (6, 3), alle Klassen;
p = 11 mit (6, 4), alle 1548 normierten Boegen (eine Summenzeile).
Ausgabe je Fall: Zahl der S, davon Geraden; Vergleich mit nebenklassen.c.
"""
import itertools
import sys

import familie as F


def forbidden(H, p, w):
    r, n = len(H), len(H[0])
    cols = [[H[i][j] for i in range(r)] for j in range(n)]
    B = set()
    for T in itertools.combinations(range(n), w):
        for coeff in itertools.product(range(p), repeat=w):
            v = [sum(c * cols[j][i] for c, j in zip(coeff, T)) % p for i in range(r)]
            B.add(sum(x * p ** i for i, x in enumerate(v)))
    return B


def count(H, p, t):
    r, n = len(H), len(H[0])
    N = p ** r
    B = forbidden(H, p, n - t)
    ok = [x for x in range(1, N) if x not in B]
    idx = {x: i for i, x in enumerate(ok)}

    def sub(x, y):
        return sum(((x // p ** i - y // p ** i) % p) * p ** i for i in range(r))

    nb = []
    for x in ok:
        m = 0
        for y in ok:
            if y > x and sub(y, x) in idx:
                m |= 1 << idx[y]
        nb.append(m)
    total = lines = 0
    stack = [(1, m, (x,)) for x, m in zip(ok, nb)]
    while stack:
        k, cand, pts = stack.pop()
        if k == p - 1:
            total += 1
            # Gerade durch 0: alle Punkte Vielfache des ersten
            x0 = pts[0]
            mult = {sum(((c * (x0 // p ** i)) % p) * p ** i for i in range(r)) for c in range(1, p)}
            lines += set(pts) == mult
            continue
        if bin(cand).count("1") < p - 1 - k:
            continue
        c = cand
        while c:
            low = c & -c
            i = low.bit_length() - 1
            c ^= low
            stack.append((k + 1, cand & nb[i], pts + (ok[i],)))
    return total, lines


def compare(H, p, t, label, quiet=False):
    r = len(H)
    fun = F.functionals(H, p)
    sols, cnt = F.run(p, r, fun)
    ref = (sum(cnt[:-1]), cnt[0])
    got = count(H, p, t)
    if not quiet:
        print(f"{label}: Gegenprobe (alle S, Geraden) = {got}, nebenklassen.c = {ref} "
              f"-> {'OK' if got == ref else 'FEHLER'}", flush=True)
    return got == ref, got


def main():
    good = True
    for p in (5, 7, 11):
        for tau, _ in F.pgl2_classes(p, 5):
            good &= compare(F.H_from_points(tau, p), p, 3, f"p={p} (5,3) tau={tau}")[0]
    for tau, _ in F.pgl2_classes(11, 6):
        good &= compare(F.H_from_points(tau, 11), 11, 3, f"p=11 (6,3) tau={tau}")[0]
    arcs = same = allS = allL = 0
    for pts in F.arcs6(11):
        H = [[q[i] for q in pts] for i in range(3)]
        ok, got = compare(H, 11, 4, "", quiet=True)
        arcs += 1
        same += ok
        allS += got[0]
        allL += got[1]
        good &= ok
    print(f"p=11 (6,4): Boegen {arcs}, uebereinstimmend {same}, Summe aller S {allS}, "
          f"davon Geraden {allL} -> {'OK' if same == arcs and allS == allL else 'FEHLER'}")
    print("GESAMT:", "OK" if good else "FEHLER")
    return 0 if good else 1


if __name__ == "__main__":
    sys.exit(main())
