#!/usr/bin/env bash
# Lemma Z, Fast-Code-Fall (FC0): vollstaendige Reproduktion der Kontrollen (Bericht docs/fernziel/LEMMA_Z_FC0.md).
# Python 3 mit NumPy, ein Prozess, fester Seed (20261224 + q) fuer die ausgeduennten Testmengen, keine Suche.
# check2.py rechnet (E1), (E2) und F2 ein zweites Mal direkt aus den Definitionen.
# solve.py (CP-SAT, erzeugt witness/) gehoert nicht zur Reproduktion; seine Ergebnisse werden hier nur geprueft.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
python3 check2.py | diff -u output2.txt -
echo "OK: output.txt und output2.txt bytegleich reproduziert"
