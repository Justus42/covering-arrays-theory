"""SAT-Kodierung "(q+1)-Bogen in einer Laguerre-Ebene" (DIMACS) und Zeugenpruefung.

Variable x(g,v) = 1 + g*q + v: Bogenpunkt auf Erzeuger g ist v.
- genau ein Punkt je Erzeuger (eine lange Klausel, paarweise Ausschluesse),
- je Kreis hoechstens drei Bogenpunkte: fuer jede 4-Menge von Erzeugern eine Klausel.
Optional fix3: Einheitsklauseln K_g = Kreis 0 auf g = 0,1,2 (Normierung nur fuer
elation Laguerre-Ebenen gerechtfertigt, siehe arcsearch.c).

Aufruf:  arc_sat.py cnf <tabelle> <aus.cnf> [fix3]
         arc_sat.py check <tabelle> <solver-ausgabe>   (prueft ein SAT-Modell als Bogen)
"""
import itertools
import os
import sys


def read_table(path):
    with open(path) as fh:
        q, nc = map(int, fh.readline().split())
        rows = [list(map(int, fh.readline().split())) for _ in range(nc)]
    return q, rows


def cnf(table, out, fix3=False):
    q, rows = read_table(table)
    ng = q + 1
    var = lambda g, v: 1 + g * q + v
    cl = []
    for g in range(ng):
        cl.append([var(g, v) for v in range(q)])
        for v, w in itertools.combinations(range(q), 2):
            cl.append([-var(g, v), -var(g, w)])
    for r in rows:
        for S in itertools.combinations(range(ng), 4):
            cl.append([-var(g, r[g]) for g in S])
    if fix3:
        for g in range(3):
            cl.append([var(g, rows[0][g])])
    with open(out, "w") as fh:
        fh.write(f"p cnf {ng * q} {len(cl)}\n")
        for c in cl:
            fh.write(" ".join(map(str, c)) + " 0\n")
    print(f"{os.path.basename(out)}: {ng * q} Variablen, {len(cl)} Klauseln, fix3={fix3}")


def check(table, solout):
    q, rows = read_table(table)
    ng = q + 1
    lits = []
    with open(solout) as fh:
        for line in fh:
            if line.startswith("v "):
                lits += [int(x) for x in line.split()[1:]]
    pos = [l for l in lits if l > 0]
    K = [None] * ng
    for l in pos:
        g, v = divmod(l - 1, q)
        assert K[g] is None
        K[g] = v
    assert None not in K
    worst = max(sum(r[g] == K[g] for g in range(ng)) for r in rows)
    print(f"Modell: K = {K}, max. Treffer mit einem Kreis = {worst}, Bogen = {worst <= 3}")
    return worst <= 3


if __name__ == "__main__":
    if sys.argv[1] == "cnf":
        cnf(sys.argv[2], sys.argv[3], len(sys.argv) > 4 and sys.argv[4] == "fix3")
    else:
        sys.exit(0 if check(sys.argv[2], sys.argv[3]) else 1)
