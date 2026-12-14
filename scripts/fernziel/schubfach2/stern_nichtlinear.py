#!/usr/bin/env python3
"""Gibt es einen lateinischen Wuerfel (4-Flach) mit einem Stern zu Kosten q-1?

W-Bild (Koordinate 1 = Farbe): gesucht sind eine lateinische Faerbung
lam: [q]^3 -> [q] (jede Achsengerade regenbogenfarbig) und W ⊆ [q]^3 mit
  * W enthaelt die drei Achsengeraden durch den Ursprung (Stern F12, F13, F14),
  * W trifft jede Achsengerade,
  * jede Farbklasse von W trifft jede Ebene {x_i = c},
  * |W| = q^2 + q - 1  (Ueberschuss e = q - 1).
Mit --linear wird lam(x) = -(x1+x2+x3) mod q festgehalten (Kontrolle: unloesbar).

Aufruf: stern_nichtlinear.py <q> [zeit] [--linear]
"""
import sys
from itertools import product

from ortools.sat.python import cp_model


def main():
    q = int(sys.argv[1])
    zeit = float(sys.argv[2]) if len(sys.argv) > 2 and not sys.argv[2].startswith("-") else 300.0
    linear = "--linear" in sys.argv
    P = list(product(range(q), repeat=3))
    M = cp_model.CpModel()
    s = {p: M.NewBoolVar("") for p in P}
    lam = {(p, a): M.NewBoolVar("") for p in P for a in range(q)}
    t = {(p, a): M.NewBoolVar("") for p in P for a in range(q)}
    for p in P:
        M.AddExactlyOne(lam[p, a] for a in range(q))
        for a in range(q):
            M.AddImplication(t[p, a], s[p])
            M.AddImplication(t[p, a], lam[p, a])
            M.AddBoolOr([t[p, a], s[p].Not(), lam[p, a].Not()])
        if linear:
            M.Add(lam[p, (-sum(p)) % q] == 1)
    for i in range(3):
        for rest in product(range(q), repeat=2):
            line = [rest[:i] + (c,) + rest[i:] for c in range(q)]
            M.AddBoolOr([s[p] for p in line])
            for a in range(q):
                M.AddExactlyOne(lam[p, a] for p in line)
        for c in range(q):
            plane = [p for p in P if p[i] == c]
            for a in range(q):
                M.AddBoolOr([t[p, a] for p in plane])
        for c in range(q):
            p = tuple(c if j == i else 0 for j in range(3))
            M.Add(s[p] == 1)
            if not linear:
                M.Add(lam[p, c] == 1)  # Normierung
    M.Add(sum(s.values()) == q * q + q - 1)
    sol = cp_model.CpSolver()
    sol.parameters.max_time_in_seconds = zeit
    sol.parameters.num_search_workers = 4
    st = sol.StatusName(sol.Solve(M))
    print(f"q={q} linear={linear} Zeitlimit={zeit}s Status={st}")
    if st in ("OPTIMAL", "FEASIBLE"):
        L = {p: next(a for a in range(q) if sol.Value(lam[p, a])) for p in P}
        W = sorted(p for p in P if sol.Value(s[p]))
        # unabhaengige Pruefung
        for i in range(3):
            for rest in product(range(q), repeat=2):
                line = [rest[:i] + (c,) + rest[i:] for c in range(q)]
                assert sorted(L[p] for p in line) == list(range(q))
                assert any(p in W for p in line)
            for c in range(q):
                for a in range(q):
                    assert any(p[i] == c and L[p] == a for p in W)
        assert len(W) == q * q + q - 1
        print("geprueft: lateinisch, W trifft jede Gerade, jede Farbklasse jede Ebene")
        print("lam (Schichten x3 = 0..q-1, Zeilen x1, Spalten x2):")
        for z in range(q):
            print(" | ".join(" ".join(str(L[(x, y, z)]) for y in range(q)) for x in range(q)))
        print("W als (Farbe, x1, x2, x3):")
        print(" ".join("".join(map(str, (L[p],) + p)) for p in W))


if __name__ == "__main__":
    main()
