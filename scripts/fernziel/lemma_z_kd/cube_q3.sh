#!/usr/bin/env bash
# CP-SAT, Codes in [3]^5 (nicht Teil von run_all.sh): Gibt es einen Code mit K0 Woertern und einem
# Wuerfel mit Defekt >= t? Der Wuerfel ist wegen der Symmetrie fest (Tripel 0,1,2, uebrige Stellen 0).
set -u
cd "$(dirname "$0")"
python3 solve.py 3 0 18 cube2 600
python3 solve.py 3 0 17 cube2 600
python3 solve.py 3 0 16 cube2 600
python3 solve.py 3 0 16 cube3 600
python3 solve.py 3 0 15 cube3 600
