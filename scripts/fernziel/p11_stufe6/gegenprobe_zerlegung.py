#!/usr/bin/env python3
"""Zweites Programm fuer die Frage "sechste Spalte?": alle Netze im Code mit eigenem Algorithmus X (Python,
ohne aufstieg.c), dann alle Zerlegungen in p Netze. Ein Netz wird nur von seinem kleinsten Wort aus gesucht
(Netze durch Wort w, die kein kleineres Wort enthalten).
Aufruf: gegenprobe_zerlegung.py CODE p
"""
import itertools
import sys


def main():
    path, p = sys.argv[1], int(sys.argv[2])
    code = [tuple(map(int, l.split())) for l in open(path)]
    n = len(code[0])
    pairs = list(itertools.combinations(range(n), 2))
    nets = []
    for w0 in range(len(code)):
        # Woerter, die mit w0 in hoechstens einer Spalte uebereinstimmen und groesser als w0 sind
        cand = [w for w in range(w0 + 1, len(code)) if sum(a == b for a, b in zip(code[w], code[w0])) <= 1]
        Y = {w: [(k, code[w][i], code[w][j]) for k, (i, j) in enumerate(pairs)] for w in cand}
        X = {}
        for w, items in Y.items():
            for it in items:
                X.setdefault(it, set()).add(w)
        need = {(k, code[w0][i], code[w0][j]) for k, (i, j) in enumerate(pairs)}
        for it in need:
            X.pop(it, None)
        allitems = {(k, a, b) for k in range(len(pairs)) for a in range(p) for b in range(p)} - need
        if any(it not in X for it in allitems):
            continue
        for w in list(Y):
            if any(it in need for it in Y[w]):
                for it in Y[w]:
                    if it in X:
                        X[it].discard(w)
                del Y[w]
        sol = []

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

        def solve():
            if not X:
                nets.append(frozenset([w0] + sol))
                return
            c = min(X, key=lambda j: len(X[j]))
            for r in sorted(X[c]):
                cols = select(r)
                sol.append(r)
                solve()
                sol.pop()
                deselect(r, cols)

        solve()
    by_word = {}
    for i, N in enumerate(nets):
        for w in N:
            by_word.setdefault(w, []).append(i)
    count = 0

    def rec(covered):
        nonlocal count
        if len(covered) == len(code):
            count += 1
            return
        w = min(x for x in range(len(code)) if x not in covered)
        for i in by_word.get(w, []):
            if not nets[i] & covered:
                rec(covered | nets[i])

    rec(frozenset())
    print(f"{path.split('/')[-1]}: Netze {len(nets)} (Python), Zerlegungen in {p} Netze: {count}")


if __name__ == "__main__":
    main()
