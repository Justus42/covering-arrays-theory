#!/usr/bin/env python3
"""Polychromatische 2-Flaechen-Faerbungen von [q]^n fuer n -> unendlich: Wortmodell (Zeugenfilter zu Gemini A2.1).

Reduktion (Ramsey, wie Alon-Krech-Szabo fuer den binaeren Wuerfel; Herleitung in IDEEN_R3R4_BEWERTUNG_CLAUDE.md §3.4):
Gibt es fuer jedes n eine Faerbung von [q]^n mit M Farben, in der jede Koordinaten-2-Flaeche alle M Farben traegt,
so gibt es fuer jedes k eine Faerbung chi der Woerter der Laenge <= k ueber L = {1..q-1} mit M Farben, so dass fuer
alle (alpha, beta, gamma) mit Gesamtlaenge <= k-2 die Familie { alpha x beta y gamma : x, y in L oder leer } alle
M Farben traegt. Umgekehrt gibt eine solche Faerbung aller endlichen Woerter Faerbungen fuer jedes n.
M_k(q) := groesstes M im Modell der Laenge k; M_k faellt in k, und p(q) = lim_k M_k(q).

Exakt per SAT (python-sat, Cadical 1.5.3), Konfliktbudget fest, deterministisch.
Aufruf: python3 scripts/fernziel/ideen/r3r4_polychrom.py > docs/fernziel/ideen/r3r4_polychrom.txt
"""
import itertools
from pysat.solvers import Cadical153

BUDGET = 400_000


def model(q, k):
    L = [(a,) for a in range(1, q)]
    words = [w for j in range(k + 1) for w in itertools.product(range(1, q), repeat=j)]
    idx = {w: i for i, w in enumerate(words)}
    faces = set()
    opts = [()] + L
    for tot in range(k - 1):
        for la in range(tot + 1):
            for lb in range(tot - la + 1):
                lc = tot - la - lb
                for al in itertools.product(range(1, q), repeat=la):
                    for be in itertools.product(range(1, q), repeat=lb):
                        for ga in itertools.product(range(1, q), repeat=lc):
                            faces.add(frozenset(idx[al + x + be + y + ga] for x in opts for y in opts))
    faces = [f for f in faces if not any(g < f for g in faces)]  # nur minimale Familien
    return words, faces


def solve(q, k, M):
    words, faces = model(q, k)
    if min(len(f) for f in faces) < M:
        return False, len(words), len(faces)
    var = lambda w, c: w * M + c + 1
    s = Cadical153()
    for w in range(len(words)):
        s.add_clause([var(w, c) for c in range(M)])
        for c in range(M):
            for d in range(c + 1, M):
                s.add_clause([-var(w, c), -var(w, d)])
    s.add_clause([var(0, 0)])  # leeres Wort: Farbe 0
    for f in faces:
        for c in range(M):
            s.add_clause([var(w, c) for w in f])
    s.conf_budget(BUDGET)
    res = s.solve_limited()
    s.delete()
    return res, len(words), len(faces)


def main():
    print("# r3r4_polychrom: Wortmodell M_k(q), exakt (SAT), Konfliktbudget je Instanz", BUDGET, flush=True)
    print("# q k | Woerter minimale-Familien | M:Ergebnis aufsteigend ab Summenfaser-Wert | Befund   [Schranke aus Nachbarstellen: q^2-q+1]", flush=True)
    ref = {2: 3, 3: 5, 4: 9}  # zyklische Summenfaser (D6); gibt eine Modellfaerbung fuer jedes k
    for q, ks in [(2, (2, 4, 8)), (3, (2, 3, 4, 5, 6)), (4, (2, 3, 4))]:
        cap = q * q - q + 1
        for k in ks:
            out, best, M, last = [], None, ref[q], True
            while M <= cap:
                last, nw, nf = solve(q, k, M)
                out.append("%d:%s" % (M, {True: "SAT", False: "UNSAT", None: "offen"}[last]))
                if not last:
                    break
                best = M
                M += 1
            if last:
                befund = "M_k = %d (Schranke erreicht)" % best
            elif last is False:
                befund = "M_k = %s" % best
                cap = best  # M_k faellt in k
            else:
                befund = "M_k >= %s, %d offen" % (best, M)
            print(q, k, "|", nw, nf, "|", " ".join(out), "|", befund, "| Schranke", q * q - q + 1, flush=True)


if __name__ == "__main__":
    main()
