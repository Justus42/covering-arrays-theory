#!/bin/sh
# STAERKE5-DO-PARABELN, Langlauf: C(x^122) ueber GF(729) (Coulter-Matthews, k = 5, n = 6), vollstaendig.
# Vier Teillaeufe (TEIL=i/4, Aufgaben a mit a % 4 == i), je etwa 22 min mit 4 Kernen (je unter 1 h),
# danach Abschluss und Nachpruefung der Funde ("zusammen").  Ausgabe nach lauf729_output.txt; Laufzeiten auf stderr.
set -eu
cd "$(dirname "$0")"
export LC_ALL=C
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
gcc -O2 -Wall -o "$W/csuche" csuche.c -lpthread
for i in 0 1 2 3; do TEIL=$i/4 "$W/csuche" suche 3 6 1:122 4 > "$W/teil$i.txt"; done
{
  echo "== C(x^122) ueber GF(729): vier Teillaeufe, dann Abschluss =="
  cat "$W"/teil0.txt "$W"/teil1.txt "$W"/teil2.txt "$W"/teil3.txt
  cat "$W"/teil*.txt | "$W/csuche" zusammen 3 6 1:122
} > lauf729_output.txt
