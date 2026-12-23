#!/bin/sh
# Gegenlese zu STAERKE5-BZ: unabhaengige Rechnung (eigene Programme gl_lage.c, gl_netze.c, gl.py).
# Aufruf: ./run.sh > output.txt     Laufzeiten gehen nach stderr.  Deterministisch.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/gl_lage" gl_lage.c
gcc -O2 -Wall -o "$W/gl_netze" gl_netze.c
python3 -B gl.py "$W/gl_lage" "$W/gl_netze" "$W"
