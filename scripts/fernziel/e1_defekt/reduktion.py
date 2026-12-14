#!/usr/bin/env python3
"""reduktion.py q r: maschinelle Probe der Hyperebenen-Reduktion r -> r-1.

Behauptung: Ist S eine Loesung vom Typ 2 fuer (q, r), so ist S' = {x' : (x', 0) in S} eine Loesung
vom Typ 2 fuer (q, r-1). Gleichwertig: Unter der Abbildung x' -> (x', 0) geht jede Klausel der
CNF (q, r-1) in eine Klausel der CNF (q, r) ueber. Dann ist jede erfuellende Belegung der CNF (q, r),
eingeschraenkt auf die Hyperebene x_r = 0, eine erfuellende Belegung der CNF (q, r-1);
UNSAT fuer (q, r-1) zieht UNSAT fuer (q, r) nach sich. Exit 0, wenn die Inklusion gilt.
"""
import sys, subprocess, os
q, r = int(sys.argv[1]), int(sys.argv[2])
hier = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, hier)
from defekt_cnf import punkte
def klauseln(q, r):
    t = subprocess.run([sys.executable, os.path.join(hier, 'defekt_cnf.py'), str(q), str(r)],
                       capture_output=True, text=True, check=True).stdout.splitlines()
    return [tuple(map(int, z.split()[:-1])) for z in t if z and z[0] not in 'cp']
P1, _, _ = punkte(q, r - 1); P, _, _ = punkte(q, r)
idx = {x: v + 1 for v, x in enumerate(P)}
abb = {v + 1: idx[x + (0,)] for v, x in enumerate(P1)}
gross = set(frozenset(k) for k in klauseln(q, r))
klein = klauseln(q, r - 1)
fehlt = [k for k in klein if frozenset((1 if l > 0 else -1) * abb[abs(l)] for l in k) not in gross]
print(f"q={q}: {len(klein)} Klauseln von r={r-1}, abgebildet in CNF r={r} ({len(gross)} Klauseln): fehlend {len(fehlt)}")
sys.exit(1 if fehlt else 0)
