#!/bin/sh
# STAERKE5-SCHICHT: einzelne Schichten (Netze aus Boegen der Form) ausserhalb von PG(2,q).
# Laufzeit mit 4 Prozessen etwa 70 min (Ordnung 9, Halbkoerper: unter 1 min; planare Funktionen und
# PG(2,q): etwa 7 min; Schichtenkarte Ordnung 25, 27: etwa 25 min; weitere duale Translationsebenen:
# etwa 35 min).
# Keine Einzelrechnung (ein Aufruf unten) laeuft laenger als 15 min.
# Ebenen und Lagenbahnen kommen unveraendert aus ../staerke5_ohne_e, ueberdeckung.c aus ../staerke5_bz.
# Die Ausgabe haengt nicht von JOBS ab.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
JOBS=${JOBS:-4}
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/paarboegen" paarboegen.c
gcc -O2 -Wall -o "$W/ueberdeckung" ../staerke5_bz/ueberdeckung.c
echo "== Satz H: kommutative Halbkoerper =="
python3 -B halbkoerper.py
echo "== Satz P: gerade planare Funktionen, Coulter-Matthews-Ebene der Ordnung 81 =="
python3 -B planar.py voll
echo "== Zentralkollineationen, Ordnung 9 =="
python3 -B zentral.py pg9 hall9 hall9d hughes9
echo "== Schichtenkarte Ordnung 9 (Kontrolle) =="
for e in pg9 hall9 hall9d hughes9; do
    python3 -B schichtkarte.py "$W/paarboegen" "$W" "$e" "$JOBS" 600
done
echo "== PG(2,q): alle Schichten =="
python3 -B netze.py "$W/ueberdeckung" pg 5 7 9 11 13 17 19 23 25 27
echo "== Schichtenkarte Ordnung 25, 27 =="
for e in tw27 tw27d nf25d nf25 hughes25; do
    python3 -B schichtkarte.py "$W/paarboegen" "$W" "$e" "$JOBS" 8
done
echo "== nf25: Lagen an den ausgezeichneten Fernpunkten, voll =="
python3 -B volllage.py "$W/paarboegen" "$W/ueberdeckung" "$W" nf25 8 9 -j "$JOBS"
echo "== tw27: Formel und gemischte Schichten =="
python3 -B netze.py "$W/ueberdeckung" "$W/paarboegen" "$W" tw27
echo "== Weitere duale Translationsebenen: Lagen am Translationspunkt =="
for e in nf25 inf25 andre25 andre27a andre27b; do
    python3 -B weitere.py "$W/paarboegen" "$W" "$e" "$JOBS"
done
