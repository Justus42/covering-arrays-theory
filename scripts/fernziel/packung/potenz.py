#!/usr/bin/env python3
"""Vollstaendige Suche nach (M)-Punktmengen fuer Primzahlpotenzen q
(Tafelkoerper; langsamer als perfekt.c, dafuer nicht auf Primzahlen beschraenkt).

Aufruf: potenz.py r knoten_max q1 q2 ...
Ausgabe je q: erste Loesung oder keine, Knotenzahl, vollstaendig ja/nein.
"""
import sys
import time

import ebene

r, kmax = int(sys.argv[1]), int(sys.argv[2])
for q in map(int, sys.argv[3:]):
    t = time.time()
    K, sols, knoten = ebene.suche_perfekt(q, r, 1, knoten_max=kmax)
    voll = "ja" if (sols or knoten <= kmax) else "nein (Knotengrenze)"
    print(f"q={q} r={r} Loesung={sols[0] if sols else None} knoten={knoten} "
          f"Suche abgeschlossen: {voll} zeit={time.time() - t:.1f}s", flush=True)
