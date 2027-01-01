#!/bin/sh
# Reproduktion: Staerke 5, (P4) bei p = 5 (Opus).  Nur gcc (C-Standardbibliothek) und python3
# (Standardbibliothek).  Deterministisch, ohne Zufall (Stichproben mit festem Startwert).
#
# Laufzeit (ein Kern, Xeon 2,3 GHz):
#   sh run_all.sh          voll, ca. 8 min  (alle 236 Paarklassen der 20 nichtdesargues-
#                          schen Spreizungen von PG(3,5)), Vergleich mit referenz.txt
#   sh run_all.sh --teil   Teilpruefung, ca. 2 min (je Spreizungstyp nur die erste Paarklasse,
#                          dazu vollstaendig p = 3 und die Klassifikation bei p = 5),
#                          Vergleich mit referenz_teil.txt
set -e
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
B=$(mktemp -d)
trap 'rm -rf "$B"' EXIT
gcc -O2 -o "$B/spreads" spreads.c
gcc -O2 -o "$B/suchraum" suchraum.c
if [ "$1" = "--teil" ]; then TEIL="--teil 1"; REF=referenz_teil.txt; else TEIL=""; REF=referenz.txt; fi
{ python3 pruefe_formeln.py; "$B/suchraum" 3; "$B/suchraum" 5; "$B/spreads" 3; "$B/spreads" 5 $TEIL; } > ausgabe.txt
if diff -u "$REF" ausgabe.txt; then echo "OK: Ausgabe gleich $REF"; else echo "ABWEICHUNG"; exit 1; fi
