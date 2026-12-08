#!/usr/bin/env python3
"""Zeugenfilter FASER-KOORD, allgemeine Fassung (Auftrag IDEEN-FERN, 08.12.2026): p_n(q) per SAT.

Gesucht: M paarweise disjunkte Treffermengen aller 2-Flaechen von [q]^n (gleichwertig: Faerbung mit M Farben,
jede 2-Flaeche traegt alle Farben). Existenz => CAN(n-2, n, q) <= floor(q^n / M).
Kodierung: x_{w,c}; je Wort hoechstens eine Farbe (paarweise); je Flaeche und Farbe eine Klausel mit q^2 Literalen.
Symmetriebrechung: Wort 0 hat Farbe 0. Loeser: Glucose 4 aus python-sat, Zeitlimit ueber Konfliktbudget-Scheiben. Bei SAT wird die kleinste Klasse
als Datei polychrom_q<q>_n<n>_M<M>.txt ins Arbeitsverzeichnis geschrieben (danach mit beiden Verifizierern pruefen).
Aufruf: python3 scripts/fernziel/fern/polychrom_n.py q n M sekunden [glucose4|cadical153]
"""
import itertools
import sys
import time

from pysat.solvers import Solver


def main():
    q, n, M, limit = map(int, sys.argv[1:5])
    words = list(itertools.product(range(q), repeat=n))
    idx = {w: i for i, w in enumerate(words)}
    var = lambda w, c: idx[w] * M + c + 1
    cl = []
    for w in words:
        for c1 in range(M):
            for c2 in range(c1 + 1, M):
                cl.append([-var(w, c1), -var(w, c2)])
    nf = 0
    for j, k in itertools.combinations(range(n), 2):
        rest = [i for i in range(n) if i not in (j, k)]
        for fix in itertools.product(range(q), repeat=n - 2):
            w = [0] * n
            for i, v in zip(rest, fix):
                w[i] = v
            face = []
            for a in range(q):
                for b in range(q):
                    w[j], w[k] = a, b
                    face.append(tuple(w))
            nf += 1
            for c in range(M):
                cl.append([var(x, c) for x in face])
    cl.append([var(words[0], 0)])
    t0 = time.time()
    res = None
    name = sys.argv[5] if len(sys.argv) > 5 else "glucose4"
    s = Solver(name=name, bootstrap_with=cl)
    if name == "cadical153":  # kein Konfliktbudget in python-sat: Zeitlimit von aussen (timeout), dann keine Ausgabe
        res = s.solve()
    else:  # Konfliktbudget als Zeitscheiben
        while time.time() - t0 < limit:
            s.conf_budget(200000)
            res = s.solve_limited(expect_interrupt=False)
            if res is not None:
                break
    dt = time.time() - t0
    out = "q=%d n=%d M=%d | Variablen=%d Klauseln=%d Flaechen=%d | " % (q, n, M, len(words) * M, len(cl), nf)
    if res is None:
        print(out + "OFFEN nach %.0f s (Zeitlimit %d s), Loeser %s" % (dt, limit, name))
    elif res is False:
        print(out + "UNSAT nach %.0f s: keine %d disjunkten Treffermengen (ohne Zertifikat)" % (dt, M))
    else:
        model = set(v for v in s.get_model() if v > 0)
        sizes = [sum(1 for w in words if var(w, c) in model) for c in range(M)]
        print(out + "SAT nach %.0f s: Klassengroessen %s, kleinste %d => CAN(%d,%d,%d) <= %d" % (dt, sizes, min(sizes), n - 2, n, q, min(sizes)))
        cbest = sizes.index(min(sizes))
        with open("polychrom_q%d_n%d_M%d.txt" % (q, n, M), "w") as f:
            for w in words:
                if var(w, cbest) in model:
                    f.write(" ".join(map(str, w)) + "\n")
    sys.stdout.flush()


if __name__ == "__main__":
    main()
