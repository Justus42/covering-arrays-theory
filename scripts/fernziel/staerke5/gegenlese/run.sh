#!/bin/sh
# Gegenlese STAERKE5: Zweitprogramm ausfuehren. Ausgabe (stdout) ist deterministisch;
# Zeiten gehen nach stderr.  Vergleich:  ./run.sh | diff -u output.txt -
set -e
cd "$(dirname "$0")"
exec python3 ref.py
