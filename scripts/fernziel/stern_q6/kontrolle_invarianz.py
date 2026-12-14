#!/usr/bin/env python3
"""Probe zu §2d (Symmetrie): Fuer q = 5 wird die Kernbedingung (Modell kern --nur-W) fuer ALLE
576 lateinischen Quadrate Lam der Ordnung 4 einzeln geloest. Ist G eine Symmetrie, so ist die Menge
der loesbaren Lam eine Vereinigung von Bahnen (lam_klassen.py). Aufruf: kontrolle_invarianz.py <kissat>"""
import os, subprocess, sys, tempfile
from itertools import permutations
from lam_klassen import alle_quadrate, bild
K = sys.argv[1]; q = 5; n = 4
Qs = alle_quadrate(n)
pis = list(permutations(range(1, n + 1))); sig = list(permutations(range(3)))
d = tempfile.mkdtemp(); c = os.path.join(d, "c.cnf")
loesbar = set()
for Q in Qs:
    lam = "".join(map(str, Q))
    open(c, "wb").write(subprocess.run([sys.executable, "stern_cnf.py", str(q), "--modell", "kern", "--nur-W", "--lam", lam], capture_output=True, check=True).stdout)
    rc = subprocess.run([K, "-q", "-n", c], capture_output=True).returncode
    assert rc in (10, 20)
    if rc == 10:
        loesbar.add(Q)
bahnen_ok = all(bild(Q, n, p, s) in loesbar for Q in loesbar for p in pis for s in sig)
print(f"q={q}: {len(loesbar)} von {len(Qs)} Lam loesbar; Menge G-invariant: {bahnen_ok}")
