#!/usr/bin/env bash
# Staerke 5, Andre-/subregulaere Ebenen: Uebertragung der Baer-Kosetten-/Huellkurvenmethode.
#   bash run_all.sh            Standardlauf (ca. 40 CPU-Minuten; mit JOBS=4 ca. 12 min Wandzeit)
# Ausgabe: ausgabe.neu (deterministisch, ohne Zeiten), Vergleich byteweise mit referenz/ausgabe.txt.
# Nur gcc (C99) und python3 (Standardbibliothek).
set -euo pipefail
cd "$(dirname "$0")"
JOBS=${JOBS:-4}
W=$(mktemp -d)
trap 'rm -rf "$W"' EXIT
export PYTHONDONTWRITEBYTECODE=1
gcc -O2 -std=gnu99 -Wall -o "$W/bogen" bogen.c
{
  echo "### 1 Strukturpruefungen (struktur.py)"; python3 struktur.py
  echo; echo "### 2 Schwellen (schwellen.py)"; python3 schwellen.py
  echo; echo "### 3 Bruchstelle: verdrehte Kubik (kubik.py)"; python3 kubik.py
  echo; echo "### 4 Gegenprobe Typen (typen.py)"; python3 typen.py
  echo; echo "### 5 Boegen der Form, unabhaengige Suche (bauen.py, bogen.c)"; python3 bauen.py "$W"
} > "$W/teil1.txt"
xargs -P "$JOBS" -L 1 sh -c '"$0/bogen" "$0/$1.txt" "$2" | sed "s/^/$1 /" > "$0/erg_$1_$2.txt"' "$W" < "$W/auftraege"
{
  cat "$W/teil1.txt"
  while read -r name i; do cat "$W/erg_${name}_$i.txt"; done < "$W/auftraege"
  echo "Summen je Ebene (Paare gewichtet mit Bahngroesse; Boegen mod Translationen):"
  while read -r name i; do cat "$W/erg_${name}_$i.txt"; done < "$W/auftraege" |
    awk '{e=$1; n[e]+=$6; if ($8>0) {mit[e]+=$6}; mx[e]=($8>mx[e]?$8:mx[e])} END {for (e in n) printf "%s: Paare %d, davon mit Bogen %d, max Boegen je Paar %d\n", e, n[e], mit[e], mx[e]}' | sort
} > ausgabe.neu
if cmp -s ausgabe.neu referenz/ausgabe.txt; then echo "Referenzvergleich: OK"; else echo "Referenzvergleich: ABWEICHUNG"; diff ausgabe.neu referenz/ausgabe.txt | head -20; exit 1; fi
