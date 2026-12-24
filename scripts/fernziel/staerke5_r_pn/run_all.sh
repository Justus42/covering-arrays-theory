#!/bin/sh
# STAERKE5-R-PN: Parabelnetze (PN) und Regularitaet von Schichten (R).
# Laufzeit etwa 4 min auf einem Kern (pg9 "lage alle" 70 s, pg8 "parab" 10 s, Dickson 81 Masken 8/16/24 je 15-20 s).
# Keine Einzelrechnung laeuft laenger als 2 min.  Jede Kontrolle zaehlt in "Fehler"; erwartet ist ueberall "Fehler 0".
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/fahne" fahne.c
gcc -O2 -Wall -o "$W/dickson81" dickson81.c
for e in pg5 pg7 pg8 pg9 pg11 pg13 hall9 hall9d hughes9 tw27; do
    python3 -B ebenen.py "$e" "$W/$e.txt"
done
python3 -B tw27netze.py "$W/tw27par.txt"
F="$W/fahne"

echo "== (PN) Kontrollen: eine Fahne ((unendlich), Ferngerade) in PG(2,q), q ungerade =="
for q in 5 7 9 11 13; do
    v=$((q * q + q))
    echo "-- pg$q Fahne $v $v"; "$F" "$W/pg$q.txt" parab $v $v
done
echo "== (PN) tw27: die zwei bekannten Netze an der Fahne ((unendlich), Ferngerade) =="
"$F" "$W/tw27.txt" datei 756 756 "$W/tw27par.txt"
echo "== (PN) Gegenbeispiel gerader Ordnung: PG(2,8), Fahne 72 72 =="
"$F" "$W/pg8.txt" parab 72 72
echo "== (PN) Ordnung 9: alle 910 Fahnen =="
for e in pg9 hall9 hall9d hughes9; do
    echo "-- $e"; "$F" "$W/$e.txt" parab alle
done
echo "-- hall9d am Translationspunkt 90 (Bild der Ferngeraden von hall9): alle 10 Fahnen"
for b in 81 82 83 84 85 86 87 88 89 90; do "$F" "$W/hall9d.txt" parab 90 $b; done
echo "-- hall9d Lage 90 81 90 (am Translationspunkt)"; "$F" "$W/hall9d.txt" lage 90 81 90
echo "== (R) alle Lagen =="
for e in pg5 pg7 pg9 hall9 hall9d hughes9; do
    echo "-- $e"; "$F" "$W/$e.txt" lage alle
done
echo "-- pg8 Lage 72 64 72"; "$F" "$W/pg8.txt" lage 72 64 72
echo "== (R) Dickson-Halbkoerper der Ordnung 81: G-invariante Boegen am Translationspunkt =="
for m in 31 24 8 16; do
    echo "-- Maske $m"; "$W/dickson81" 600 $m
done
