#!/usr/bin/env python3
"""Prueft die Zeugen der Sternrelaxation (witness/stern_q*_m*_*.txt) ohne Loeser.

Ein Zeuge beschreibt die Zeilen der q Wuerfel c_l = F0 x [q]_l um die Flaeche F0 mit den Zeilen (s,s), s < m,
ausserhalb von F0: Zeilen "l a b z M" (Wuerfel l, Zelle (a,b) von F0, Ebene z >= 1, Marke M in {K,R}).
Geprueft wird jede Bedingung (a) bis (e) aus stern.py direkt aus den Definitionen, dazu:
  - Landebilanz (L) an F0: Summe (cov - 1) ueber F0 \\ S = (q-1) m + q (m-1);
  - Zahl der K-Woerter um F0 gegen die Schranke (q-m)^2 - |m^2 - q| aus Folgerung L3;
  - Modus "opus": Loecher von F0 = Kreuze (jede Zelle ausserhalb der Kreuze hat einen K-Nachbarn).
"""
import sys
from collections import Counter
from pathlib import Path

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
CHECKS = [0, 0]


def ok(name, cond):
    CHECKS[0] += 1
    if not cond:
        CHECKS[1] += 1
        print(f"  FEHLER: {name}")
    return bool(cond)


def pruefe(path):
    name = path.stem
    parts = name.split("_")
    q, m, mode = int(parts[1][1:]), int(parts[2][1:]), parts[3]
    rows = []
    for ln in path.read_text().splitlines():
        l, a, b, z, mk = ln.split()
        rows.append((int(l), int(a), int(b), int(z), mk))
    ok(f"{name}: Wertebereich", all(0 <= l < q and 0 <= a < q and 0 <= b < q and 1 <= z < q and mk in "KR"
                                      for l, a, b, z, mk in rows))
    ok(f"{name}: keine doppelte Zeile", len({r[:4] for r in rows}) == len(rows))
    f0 = {(s, s) for s in range(m)}
    good = True
    for l in range(q):
        cube = [(a, b, z, mk) for (ll, a, b, z, mk) in rows if ll == l]
        allpts = [(a, b, z, mk) for a, b, z, mk in cube] + [(s, s, 0, "R") for s in range(m)]
        good &= len(cube) == q - 1                                                  # (b)
        for axis in range(3):                                                       # (a) Ebenen, (c), (d)
            cnt = Counter(p[axis] for p in allpts)
            cntK = Counter(p[axis] for p in allpts if p[3] == "K")
            good &= all(cnt[v] >= 1 for v in range(q))
            good &= all(cntK[v] <= 1 for v in range(q))
            good &= all(cnt[v] == 1 for v in range(q) if cntK[v] == 1)
        for axes in ((0, 1), (0, 2), (1, 2)):                                       # (a) Geraden
            cnt = Counter((p[axes[0]], p[axes[1]]) for p in allpts)
            good &= max(cnt.values()) <= 1
    ok(f"{name}: (a)-(d) je Wuerfel (Deckung, Geraden, k = m-1, K hoechstens einmal und allein je Ebene)", good)
    land = Counter((a, b) for (_, a, b, _, _) in rows)
    landK = Counter((a, b) for (_, a, b, _, mk) in rows if mk == "K")
    cells = [(a, b) for a in range(q) for b in range(q) if (a, b) not in f0]
    iota = {(a, b): (1 if a < m else 0) + (1 if b < m else 0) for a, b in cells}
    ok(f"{name}: (c) hoechstens eine K-Landung je Zelle", all(landK[c] <= 1 for c in cells))
    ok(f"{name}: (d) K-Landezellen ausserhalb der Kreuze und ohne weitere Landung",
       all(iota[c] == 0 and land[c] == 1 for c in cells if landK[c] == 1))
    ok(f"{name}: keine Landung auf einer Zeile von F0", all(land[c] == 0 for c in f0))
    cov = {c: iota[c] + land[c] for c in cells}
    ok(f"{name}: (e) verlustfrei auf F0 (cov <= 2)", max(cov.values()) <= 2)
    ok(f"{name}: (L) an F0: Summe (cov-1) = (q-1)m + q(m-1)",
       sum(v - 1 for v in cov.values()) == (q - 1) * m + q * (m - 1))
    nK = sum(landK.values())
    bound = (q - m) ** 2 - abs(m * m - q)
    ok(f"{name}: K-Woerter um F0 <= (q-m)^2 - |m^2-q|", nK <= bound)
    off = [c for c in cells if iota[c] == 0]
    holes_off = sum(1 for c in off if landK[c] == 0)
    fremd = sum(1 for c in off if landK[c] == 0 and land[c] == 2)
    sat = sum(1 for c in cells if iota[c] == 1 and land[c] == 1)
    if mode == "opus":
        ok(f"{name}: Modus opus: Loecher von F0 = Kreuze", holes_off == 0)
    print(f"{name}: q={q} m={m} | K-Woerter um F0 = {nK}, Schranke (q-m)^2-|m^2-q| = {bound}"
          f"{' (angenommen)' if nK == bound else ''} | Loecher ausserhalb der Kreuze {holes_off}, davon Fremdecken {fremd}"
          f" | gesaettigte Kreuzzellen {sat} von {2 * m * (q - m)}")


def main():
    print("Sternrelaxation: Zeugen ohne Loeser geprueft")
    files = sorted((HERE / "witness").glob("stern_q*_m*_*.txt"),
                   key=lambda p: (int(p.stem.split("_")[1][1:]), int(p.stem.split("_")[2][1:]), p.stem.split("_")[3]))
    for f in files:
        pruefe(f)
    print(f"Zeugen: {len(files)}, Einzelkontrollen: {CHECKS[0]}, fehlgeschlagen: {CHECKS[1]}")


if __name__ == "__main__":
    main()
