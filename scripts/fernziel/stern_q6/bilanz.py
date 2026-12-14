#!/usr/bin/env python3
"""Gesamtbilanz der Zerlegung: jede Klasse aus roh/lam_klassen_q<q>.txt hat
eine Rohausgabe mit Kissat-Exit 20 (UNSAT), "s VERIFIED" von drat-trim und
eine CNF-SHA-256, die mit der neu erzeugten CNF uebereinstimmt.

Aufruf: bilanz.py <q>
"""
import hashlib
import subprocess
import sys

q = int(sys.argv[1])
klassen = [z.split()[0] for z in open(f"roh/lam_klassen_q{q}.txt") if not z.startswith("#")]
ok = 0
for i, lam in enumerate(klassen, 1):
    r = open(f"roh/zerlegung_q{q}/k{i:03d}.txt").read()
    cnf = subprocess.run([sys.executable, "stern_cnf.py", str(q), "--modell", "kern", "--lam", lam],
                         capture_output=True, check=True).stdout
    h = hashlib.sha256(cnf).hexdigest()
    gut = (f"Lam={lam}" in r and f"sha256 cnf: {h}" in r and "\n# exit=20 " in r
           and "s UNSATISFIABLE" in r and "# drat-trim: s VERIFIED" in r and "NOT VERIFIED" not in r)
    if not gut:
        print(f"Klasse {i:03d} {lam}: NICHT belegt")
    ok += gut
print(f"q={q}: {ok} von {len(klassen)} Klassen UNSAT mit geprueftem DRAT-Beweis und passender CNF")
sys.exit(0 if ok == len(klassen) else 1)
