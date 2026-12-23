#!/bin/sh
# Gegenlese zu STAERKE5-BZ, Zusatz: alle 12 285 Lagen der nicht desarguesschen Ebenen der Ordnung 9 einzeln.
# Aufruf: ./run_alle.sh [PROZESSE] > alle_lagen_output.txt     (etwa 20 CPU-Minuten; Voreinstellung 4 Prozesse)
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/gl_lage" gl_lage.c
python3 -B gl_alle.py "$W/gl_lage" "$W" "${1:-4}"
