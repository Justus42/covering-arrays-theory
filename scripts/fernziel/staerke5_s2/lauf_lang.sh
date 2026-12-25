#!/bin/sh
# STAERKE5-S2 Langlauf: Vollstaendigkeitsprobe fuer klass81.  Ohne Bueschel-Kanonisierung (VOLL) wird jeder
# A2-Kandidat einzeln fortgesetzt, in 4 Teilen parallel; die Vereinigung der gefundenen Teilraeume mit I muss gleich
# der Vereinigung der O(I)-Bahnen der 44 kanonischen Teilraeume sein (BAHN).  Laufzeit etwa 15 min mit 4 Kernen.
# Ausgabe bytegleich zu lang_output.txt.  Braucht: gcc.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/klass81" klass81.c
for i in 0 1 2 3; do VOLL=1 TEIL=$i/4 "$W/klass81" > "$W/voll_$i.txt" 2>/dev/null & done
wait
for i in 0 1 2 3; do echo "-- Teil $i/4 --"; grep -v '^TR' "$W/voll_$i.txt"; done
BAHN=1 "$W/klass81" 2>/dev/null > "$W/bahn.txt"
grep -v '^TR' "$W/bahn.txt" | tail -n 1
cat "$W"/voll_*.txt | grep '^TR' | sort -u > "$W/v.txt"
grep '^TR' "$W/bahn.txt" | sort -u > "$W/b.txt"
echo "VOLL (Vereinigung der 4 Teile): $(wc -l < "$W/v.txt") Teilraeume; BAHN: $(wc -l < "$W/b.txt") Teilraeume"
if cmp -s "$W/v.txt" "$W/b.txt"; then echo "Vergleich: gleich"; else echo "Vergleich: VERSCHIEDEN"; fi
