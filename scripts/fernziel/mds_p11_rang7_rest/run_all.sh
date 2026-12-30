#!/usr/bin/env bash
# Rang 7, Restklasse ohne Zentrum (p = 11, Zielcode (13, 11^9, 5)_11).
# Erzeugt ausgabe_neu.txt und vergleicht mit der Referenz ausgabe.txt (ohne Zeiten).
# JOBS = Zahl paralleler Prozesse (Standard 4). Gemessen: 2,0 CPU-Stunden, 45 Minuten Wandzeit mit 4 Kernen.
set -euo pipefail
cd "$(dirname "$0")"
JOBS=${JOBS:-4}
B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
g++ -O2 -march=native -o "$B/rang7" rang7.cpp
g++ -O2 -march=native -o "$B/burnside" burnside.cpp
OUT=ausgabe_neu.txt
{
  echo "## 1 Restklasse je Ankerbahn (Burnside, Kontrolle der Fixpunktformel)"
  "$B/burnside"
  echo "## 2 Unabhaengige Gegenrechnung des Eingangs (gegen.py)"
  python3 gegen.py 3 700 1040 1810
  echo "## 3 Positivkontrollen: Opus-Beispiele zu Anker 3"
  for FR in 0 2; do
    "$B/rang7" beispiel 3 $FR 06AAA784092 904893A3A37
    "$B/rang7" beispiel 3 $FR 028336016A5 A1336360968
  done
  echo "## 4 Positivkontrolle: Raeume U ⊇ O(3) zu Anker 3 (FR 0: alle 16 226; FR 2: die ersten 10)"
  "$B/rang7" kontrolle 3 0
  "$B/rang7" kontrolle 3 2 10
  echo "## 5 Vollaufzaehlung, Anker aus anker_leicht.txt (FR = 2)"
  xargs -P "$JOBS" -I{} "$B/rang7" lauf {} 2 < anker_leicht.txt > "$B/lauf.txt"
  grep '^anker' "$B/lauf.txt" | sort -k2,2n
  grep -v '^anker' "$B/lauf.txt" || true
  awk '$1=="anker"{n++; k+=$10; r+=$14; b+=$18; u+=$20; if($8==0) z++} END{printf "Summe leicht: Anker %d knoten %d raeume %d bleibt %d unbehandelt %d minpool0 %d\n",n,k,r,b,u,z}' "$B/lauf.txt"
  echo "## 6 Knuth-Schaetzung, Anker aus anker_schwer.txt (FR = 2, 30 Proben)"
  xargs -P "$JOBS" -I{} "$B/rang7" schaetz {} 2 30 < anker_schwer.txt | sort -k2,2n
} > "$OUT"
if diff -q ausgabe.txt "$OUT" > /dev/null; then echo "OK: Ausgabe gleich Referenz"; else echo "ABWEICHUNG: diff ausgabe.txt $OUT"; exit 1; fi
