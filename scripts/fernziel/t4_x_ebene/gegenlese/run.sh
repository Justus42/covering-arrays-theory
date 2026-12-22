#!/bin/sh
# Zweitprogramm der eigenfamiliaeren Gegenlese (unabhaengig von ../check.py geschrieben).
# Braucht NumPy. Zeitangaben werden entfernt, damit die Ausgabe bytegleich ist.
set -eu
cd "$(dirname "$0")"
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
{ timeout 1h python3 -B ref.py; timeout 1h python3 -B extra.py; } | sed -E 's/ *\[[0-9.]+s\]$//' | grep -v '^$' 
