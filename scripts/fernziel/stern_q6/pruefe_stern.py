#!/usr/bin/env python3
"""Unabhaengige Pruefung einer Sternloesung (ohne Loeser, ohne CNF-Logik).

Liest die Variablenkarte aus der CNF und die Belegung ("v ..."-Zeilen) des
SAT-Loesers, baut lam und W und prueft direkt die Definition:
  lam lateinisch, W enthaelt die drei Achsengeraden durch 0, W trifft jede
  Achsengerade, jede Farbklasse von W trifft jede Ebene, |W| = q^2+q-1.
Zusaetzlich: Rueckuebersetzung in das 4-Flach K ⊆ [q]^4 (Punkte
(lam(x), x1, x2, x3)) und Nachzaehlung dort: L_K trifft jede Achsengerade
von [q]^4 genau einmal, S = {(lam(w), w) : w in W} trifft jede 2-Flaeche
von K, e_K = |S| - q^2 = q-1, und F12, F13, F14 durch (0,0,0,0) sind voll.

Aufruf: pruefe_stern.py <datei.cnf> <loeser_ausgabe> [--ausgabe <wuerfel.txt>]
"""
import sys
from itertools import combinations, product


def lies(cnf, sol):
    karte = {}
    q = None
    for z in open(cnf):
        if z.startswith("c stern_cnf.py"):
            q = int(z.split("q=")[1].split()[0])
        if z.startswith("c var "):
            teile = z.split()
            karte[int(teile[-1])] = tuple(teile[2:-2])
        if z.startswith("p "):
            break
    wahr = set()
    for z in open(sol):
        if z.startswith("v "):
            wahr.update(int(x) for x in z.split()[1:] if int(x) > 0)
    return q, karte, wahr


def main():
    q, karte, wahr = lies(sys.argv[1], sys.argv[2])
    P = list(product(range(q), repeat=3))
    lam, W = {}, set()
    for n, key in karte.items():
        if n in wahr:
            if key[0] == "s":
                W.add(tuple(map(int, key[1:])))
            else:
                p = tuple(map(int, key[1:4]))
                assert p not in lam
                lam[p] = int(key[4])
    assert set(lam) == set(P)
    lines = []
    for i in range(3):
        for rest in product(range(q), repeat=2):
            lines.append([rest[:i] + (c,) + rest[i:] for c in range(q)])
    for l in lines:
        assert sorted(lam[p] for p in l) == list(range(q)), "nicht lateinisch"
        assert any(p in W for p in l), "Gerade ohne W"
    for i in range(3):
        for c in range(q):
            p = tuple(c if j == i else 0 for j in range(3))
            assert p in W, "Stern fehlt"
            for a in range(q):
                assert any(w[i] == c and lam[w] == a for w in W), "Ebene/Farbe"
    assert len(W) == q * q + q - 1, len(W)
    # 4-Flach
    LK = {(lam[p],) + p for p in P}
    S = {(lam[w],) + w for w in W}
    for i in range(4):
        for rest in product(range(q), repeat=3):
            line = [rest[:i] + (c,) + rest[i:] for c in range(q)]
            assert sum(1 for p in line if p in LK) == 1
    for i, j in combinations(range(4), 2):
        frei = [k for k in range(4) if k not in (i, j)]
        for fest in product(range(q), repeat=2):
            assert any(s[frei[0]] == fest[0] and s[frei[1]] == fest[1] for s in S)
    assert len(S) - q * q == q - 1
    for j in (1, 2, 3):
        F = [s for s in LK if all(s[k] == 0 for k in (1, 2, 3) if k != j)]
        assert len(F) == q and all(s in S for s in F)
    print(f"q={q}: geprueft (Definition im W-Bild und im 4-Flach), |W|={len(W)}, e_K={len(S) - q*q}")
    if "--ausgabe" in sys.argv:
        with open(sys.argv[sys.argv.index("--ausgabe") + 1], "w") as f:
            f.write(f"# lateinischer Wuerfel lam(x1,x2,x3), q={q}; Zeile: x1 x2 x3 lam inW\n")
            for p in P:
                f.write(f"{p[0]} {p[1]} {p[2]} {lam[p]} {int(p in W)}\n")


if __name__ == "__main__":
    main()
