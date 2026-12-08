#!/bin/sh
# Lauf FERN-FASER (IDEEN-FERN, 08.12.2026): alle abelschen Gruppen der Ordnung M, Summenfaser-Bereich bis M = q^2, fuer q = 3, 4, 5.
# Aufruf: sh scripts/fernziel/fern/faser_koord_lauf.sh > docs/fernziel/fern/faser_koord.txt
set -e
B=${TMPDIR:-/tmp}/faser_koord_bin
gcc -O2 -std=c99 -o "$B" "$(dirname "$0")/faser_koord.c"
echo "# FASER-KOORD: n_max(G) = groesste Familie von q-Mengen mit paarweise voller Summenmenge; Deckel ncap"
echo "## q=3, ncap=8 (Ziel n=5; Schwelle M>=7 fuer <=34; CAN(3,5,3)=33)"
for g in "5" "6" "7" "8" "2 4" "2 2 2" "9" "3 3"; do "$B" 3 8 $g; done
echo "## q=4, ncap=10 (Ziel n=6; Schwelle M>=13 fuer 315 < 340 Tabelle)"
for g in "9" "3 3" "10" "11" "12" "2 6" "13" "14" "15" "16" "2 8" "4 4" "2 2 4" "2 2 2 2"; do "$B" 4 10 $g; done
echo "## q=5, ncap=7 (Ziel n=7; Schwelle M>=19 fuer 4111 < 4250 Tabelle)"
for g in "11" "12" "2 6" "13" "14" "15" "16" "2 8" "4 4" "2 2 4" "2 2 2 2" "17" "18" "3 6" "19" "20" "2 10" "21" "22" "23" "24" "2 12" "2 2 6" "25" "5 5"; do "$B" 5 7 $g; done
