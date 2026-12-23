#!/bin/sh
# Staerke 5, Hall(25): volle Bogenaufzaehlung in allen Lagen, Kontrollen, Gegenpruefer.
# Laufzeit etwa 25-30 min mit 4 Prozessen (JOBS=4).
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/arcs" arcs.c
gcc -O2 -Wall -o "$W/taustat" taustat.c
python3 -B run.py "$W"
python3 -B check_arcs.py "$W"
