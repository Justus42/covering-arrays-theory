#!/bin/sh
# Reproduziert output.txt. Laufzeit: siehe R4_MDS_PRIM_FABLE.md, Abschnitt 2.6.
set -e
cd "$(dirname "$0")"
gcc -O2 -o pencil pencil.c
gcc -O2 -o global global.c
echo "== Bueschel-Reinheit (pencil.c) =="
for a in "7 7" "7 6" "7 5" "11 11" "11 10" "11 9" "11 8" "13 13" "13 12" "13 11" "13 10"; do ./pencil $a; done
echo "== Klassifikation mit desarguesscher Ableitung (global.c) =="
for a in "5 5" "7 7" "7 6" "7 5" "11 11" "11 10" "11 9" "11 8" "13 13" "13 12" "13 11" "13 10" $EXTRA; do ./global $a 4000000000; done
echo "== check.py =="
python3 check.py
