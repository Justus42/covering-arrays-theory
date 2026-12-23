#!/bin/sh
# STAERKE5-OHNE-E: Boegen der Form B_P(d) in nicht desarguesschen Ebenen der Ordnung 9, 25, 27.
# Laufzeit mit 4 Prozessen etwa 60 min (Ordnung 9: 3 min; Stichproben Ordnung 25, 27: 55 min).
# Keine Einzelrechnung (ein Aufruf unten) laeuft laenger als 15 min.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
JOBS=${JOBS:-4}
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/boegen" boegen.c
gcc -O2 -Wall -o "$W/arcs" ../staerke5_hall25/arcs.c
echo "== Ebenen: Axiome und Desargues-Test =="
python3 -B ebenen.py pg9 hall9 hall9d hughes9 pg25 hughes25 nf25 nf25d pg27 tw27 tw27d
echo "== Lagenbahnen =="
python3 -B bahnen.py hall9 hall9d hughes9 hughes25 nf25 nf25d tw27 tw27d
echo "== Ordnung 9 vollstaendig =="
python3 -B ordnung9.py "$W/boegen" "$W"
echo "== Stichproben Ordnung 25, 27 =="
python3 -B stichprobe.py "$W/boegen" "$W" pg25 5 "$JOBS"
python3 -B stichprobe.py "$W/boegen" "$W" pg27 2 "$JOBS"
python3 -B stichprobe.py "$W/boegen" "$W" hughes25 600 "$JOBS"
python3 -B stichprobe.py "$W/boegen" "$W" nf25 300 "$JOBS"
python3 -B stichprobe.py "$W/boegen" "$W" nf25d 300 "$JOBS"
python3 -B stichprobe.py "$W/boegen" "$W" tw27 150 "$JOBS"
python3 -B stichprobe.py "$W/boegen" "$W" tw27d 150 "$JOBS"
echo "== Gegenprobe =="
python3 -B gegenprobe.py "$W/boegen" "$W" "$W/arcs"
echo "== Ordnung 9: Ergaenzungspunkte in Paaren und Dreiern =="
python3 -B dreier9.py "$W/boegen" "$W"
echo "== N_4 im Reed-Solomon-Modell =="
python3 -B n4_rs.py
