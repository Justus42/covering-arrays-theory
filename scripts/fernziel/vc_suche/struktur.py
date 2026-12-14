#!/usr/bin/env python3
"""Schreibt die Inzidenzstruktur (Punkte, 2-Flaechen) fuer sa.c.
Aufruf: struktur.py q r datei"""
import sys
from huelle import Huelle
q, r, pfad = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3]
H = Huelle(q, r)
with open(pfad, "w") as f:
    f.write(f"{len(H.L)} {len(H.flaechen)} {q} {len(H.typen)} {q**(r-2)}\n")
    for F in H.flaechen:
        f.write(" ".join(map(str, F)) + "\n")
