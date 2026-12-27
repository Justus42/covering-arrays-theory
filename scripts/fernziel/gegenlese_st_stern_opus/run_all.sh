#!/bin/sh
# Gegenlese (St*) Korang (Astra, Nachtrag 308): alle Rechnungen.
# Abhaengigkeiten: gcc (C99), Python 3 (Standardbibliothek).  4 Prozesse.
# Aufruf: sh run_all.sh        -> Standardteil, Referenz ausgabe.txt
#         sh run_all.sh lang   -> Langteil: p=11, d=3 ueber alle Bahnen (exakte
#                                 Zahlen); Referenz ausgabe_lang.txt.
# p=17, d=3 (ebene_lauf.py "$B" 17 3 real 4) ist nicht enthalten: nach 83 min
# ohne Ergebnis abgebrochen.
# Die Ausgabe enthaelt keine Zeiten und ist deterministisch.
set -eu
cd "$(dirname "$0")"
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT
gcc -O2 -std=c99 -o "$TMP/ebene_dfs" ebene_dfs.c
B="$TMP/ebene_dfs"
if [ "${1:-}" = "lang" ]; then
  echo "### Lang: p=11, d=3, alle Bahnen"
  python3 ebene_lauf.py "$B" 11 3 alle 4
  exit 0
fi
echo "### 1. Ebenes Modell: Bahnen der Richtungsmengen, Realisierbarkeit"
python3 ebene.py
echo "### 2. Ebenes Modell: reine Schichten (tau_W > d)"
python3 ebene_lauf.py "$B" 5 2 alle 4
python3 ebene_lauf.py "$B" 7 2 alle 4
python3 ebene_lauf.py "$B" 11 2 alle 4
python3 ebene_lauf.py "$B" 13 2 alle 4
python3 ebene_lauf.py "$B" 17 2 real 4
python3 ebene_lauf.py "$B" 11 3 real 4
python3 ebene_lauf.py "$B" 13 3 real 4
echo "### 2b. Nicht realisierbare Richtungsmenge, p=11, d=3, Teilsuche y1=1"
SPLIT=1 "$B" 11 3 1 4 6 7 9
echo "### 3. Raummodell"
python3 raum.py
echo "### 4. Formelkontrollen"
python3 kontrollen.py
