#!/bin/sh
# STAERKE5-DO-PARABELN: C(f) fuer die bekannten planaren Funktionen kleiner Ordnung; Vermutung (S) fuer q <= 9 vollstaendig.
# Laufzeit etwa 10 min mit 4 Kernen; jede Einzelrechnung unter 2 min.  Ordnung 729: lauf729.sh (Langlauf, eigenes Protokoll).
# Erwartet ist ueberall "Fehler 0".  Ausgabe bytegleich zu output.txt; Laufzeiten und Knotenzahlen gehen auf stderr.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/csuche" csuche.c -lpthread
C="$W/csuche"

echo "== A. Alle planaren f mit f(0) = 0, q <= 9: DO-Form und (S) (2-zu-1 => punktsymmetrisch) =="
for a in "3 1" "5 1" "7 1" "3 2"; do $C alle $a; done

echo "== B. Gegenprobe: alle q^n additiven M einzeln (brute) gegen die Tiefensuche (suche) =="
for f in 1:2 1:4; do $C brute 3 3 $f; $C suche 3 3 $f 4; done
for f in 1:2 1:14 1:36,2:10,2:4; do $C brute 3 4 $f; $C suche 3 4 $f 4; done

echo "== C. Ordnung 243: alle CCZ-Klassen planarer Funktionen nach Andreoli u. a. (2024), Tabelle 1 =="
for f in 1:2 1:4 1:10 1:14 1:10,1:6,-1:2 1:10,-1:6,-1:2 1:90,1:2 1:162,1:108,2:84,1:2; do $C suche 3 5 $f 4; done
echo "-- x^14 ohne Skalierungssymmetrie (Gegenprobe der Reduktion)"; $C suche 3 5 1:14 4 ohneskal

echo "== D. Koerper und Albert-Zwillingskoerper, p = 5, 7 (Satz W) =="
for a in "5 2 1:2" "7 2 1:2" "5 3 1:2" "5 3 1:6" "7 3 1:2" "7 3 1:8" "5 4 1:2"; do $C suche $a 4; done
