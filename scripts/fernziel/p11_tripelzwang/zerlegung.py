#!/usr/bin/env python3
"""Steigt ein (n, p^3, n-2)-Code um eine Spalte auf?

Sammelt mit aufstieg.c alle Netze im Code (je Wort alle Netze durch dieses Wort) und sucht
alle Zerlegungen der p^3 Woerter in p Netze (exakte Ueberdeckung, vollstaendig).
Jede Zerlegung ist genau eine weitere Spalte bis auf Umbenennung ihrer Symbole.
Fuer jede Zerlegung: Zahl der zyklischen Tripel des erweiterten Codes und ob er linear ist
(alle Tripel zyklisch).
Aufruf: zerlegung.py CODE p
        zerlegung.py --probe CODE p WORT...   (Gegenprobe: Netze durch die genannten Woerter
                                               mit eigenem Algorithmus X in Python zaehlen)
Fuer "keine weitere Spalte" genuegt ein Wort, durch das kein Netz geht.
"""
import itertools
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from familie import brute  # noqa: E402


def nets_through(code, p, w0):
    """Algorithmus X (Mengenfassung), unabhaengig von aufstieg.c."""
    n = len(code[0])
    pairs = list(itertools.combinations(range(n), 2))
    Y = {w: [(k, c[i], c[j]) for k, (i, j) in enumerate(pairs)] for w, c in enumerate(code)}
    X = {}
    for w, items in Y.items():
        for it in items:
            X.setdefault(it, set()).add(w)

    def select(r):
        cols = []
        for j in Y[r]:
            for i in X[j]:
                for k in Y[i]:
                    if k != j:
                        X[k].remove(i)
            cols.append(X.pop(j))
        return cols

    def deselect(r, cols):
        for j in reversed(Y[r]):
            X[j] = cols.pop()
            for i in X[j]:
                for k in Y[i]:
                    if k != j:
                        X[k].add(i)

    count = 0

    def solve():
        nonlocal count
        if not X:
            count += 1
            return
        c = min(X, key=lambda j: len(X[j]))
        for r in sorted(X[c]):
            cols = select(r)
            solve()
            deselect(r, cols)

    cols = select(w0)
    solve()
    deselect(w0, cols)
    return count


def probe():
    path, p = sys.argv[2], int(sys.argv[3])
    code = [tuple(map(int, l.split())) for l in open(path)]
    exe = os.path.join(HERE, "aufstieg")
    good = True
    for w in map(int, sys.argv[4:]):
        mine = nets_through(code, p, w)
        out = subprocess.run([exe, path, str(p), str(w)], capture_output=True, text=True,
                             check=True).stdout
        ref = int(out.split("Netze durch Wort")[1].split(":")[1].split(",")[0])
        good &= mine == ref
        print(f"{os.path.basename(path)}, Wort {w}: Python {mine}, aufstieg.c {ref} "
              f"-> {'OK' if mine == ref else 'FEHLER'}")
    return 0 if good else 1


def main():
    if sys.argv[1] == "--probe":
        sys.exit(probe())
    path, p = sys.argv[1], int(sys.argv[2])
    code = [tuple(map(int, l.split())) for l in open(path)]
    exe = os.path.join(HERE, "aufstieg")
    if not os.path.exists(exe):
        subprocess.run(["gcc", "-O2", "-o", exe, os.path.join(HERE, "aufstieg.c")], check=True)
    nets = set()
    per_word = {}
    for w in range(len(code)):
        out = subprocess.run([exe, path, str(p), str(w), "-100000000"],
                             capture_output=True, text=True, check=True).stdout
        k = 0
        for line in out.splitlines():
            if line.startswith("N "):
                nets.add(frozenset(map(int, line.split()[1:])))
                k += 1
        per_word[k] = per_word.get(k, 0) + 1
    nets = sorted(nets, key=sorted)
    print(f"{os.path.basename(path)}: Woerter {len(code)}, Netze insgesamt {len(nets)}, "
          f"Netze je Wort (Zahl: Woerter) {dict(sorted(per_word.items()))}")
    by_word = {}
    for i, N in enumerate(nets):
        for w in N:
            by_word.setdefault(w, []).append(i)
    sols = []

    def rec(chosen, covered):
        if len(covered) == len(code):
            sols.append(list(chosen))
            return
        w = min(x for x in range(len(code)) if x not in covered)
        for i in by_word.get(w, []):
            if nets[i] & covered:
                continue
            chosen.append(i)
            rec(chosen, covered | nets[i])
            chosen.pop()

    rec([], frozenset())
    print(f"  Zerlegungen in {p} Netze (= weitere Spalten): {len(sols)}")
    stat = {}
    for s in sols:
        ext = [None] * len(code)
        for lab, i in enumerate(s):
            for w in nets[i]:
                ext[w] = code[w] + (lab,)
        mds, cyc, tot = brute(ext, p, 3)
        stat[(mds, cyc, tot)] = stat.get((mds, cyc, tot), 0) + 1
    for (mds, cyc, tot), m in sorted(stat.items()):
        print(f"  {m} Erweiterung(en): MDS = {mds}, zyklische Tripel {cyc}/{tot}"
              + (" (linear)" if cyc == tot else ""))


if __name__ == "__main__":
    main()
