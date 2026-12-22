#!/bin/sh
# STAERKE5-DREIECK, eigenfamiliaere Gegenlese: Zweitprogramm. Nur Standardbibliothek.
# Exit-Code 1 ist erwartet: zwei Zusatzpruefungen (z-Werte bei q = 5, 13) liegen
# ausserhalb des im Bericht behaupteten Bereichs und bleiben als FAIL stehen.
cd "$(dirname "$0")" && python3 ref.py
