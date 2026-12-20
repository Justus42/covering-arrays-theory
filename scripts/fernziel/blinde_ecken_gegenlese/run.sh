#!/bin/sh
# Reproduktion der eigenen Rechnungen (Gegenlese blinde Ecken).  Laufzeit ca. 1-2 h auf 4 Kernen.
# Aufruf aus diesem Verzeichnis:  ./run.sh   -> logs/*.log
set -e
cd "$(dirname "$0")"
mkdir -p build logs
cc -O2 -Wall -o build/ge_enum ge_enum.c
E=./build/ge_enum
python3 schwellen.py > logs/schwellen.log
MIT_4250=1 python3 blindzaehlung.py > logs/blindzaehlung.log
# q = 4 vollstaendig (keine Schwelle), k = 1..5, plus Brute-Force-Abgleich k <= 3 (Invariantenmengen)
for k in 1 2 3 4 5; do GE_SIG=1 $E 4 $k -1; done > logs/q4_voll.log
for k in 0 1 2 3; do GE_SIG=1 GE_BRUTE=1 $E 4 $k -1; done > logs/q4_brute.log
# q = 5 unter den Schwellen aus schwellen.py (k = 9 und groesser: direkt)
for a in "1 90" "2 221" "3 391" "4 602" "7 275" "8 158"; do set -- $a; GE_SIG=1 $E 5 $1 $2; done > logs/q5_klein.log
for p in 0 1 2 3; do $E 5 5 509 2 $p 4 > logs/q5_k5_p$p.log & done; wait
for p in 0 1 2 3; do $E 5 6 392 2 $p 4 > logs/q5_k6_p$p.log & done; wait
# Achsenreduktion (R1) gegen (R1'): gleiche Invariantenmengen
for a in "1 90" "2 221" "3 391" "4 602"; do set -- $a; GE_SIG=1 GE_AX=1 $E 5 $1 $2; done > logs/q5_ax1.log
# Schrankenmodi lb = 0/1/2 muessen dieselben Mengen liefern (q = 5, k = 1..3)
for lb in 0 1 2; do for a in "1 90" "2 221" "3 391"; do set -- $a; GE_SIG=1 $E 5 $1 $2 $lb; done; done > logs/q5_lbmodi.log
# Negativkontrollen: Konstante vor k um 1 zu gross -> Verletzungen genau an den Gleichheitsfaellen
{ GE_CK=2 $E 4 2 -1; GE_CK=96 $E 5 3 391; GE_CK=136 $E 6 4 596; } > logs/negativ.log
# q = 6 (eigene Aufzaehlung, soweit gerechnet; Schwellen wie schwellen.py, k = 4 mit Dots 596)
for a in "1 167" "2 344" "3 592"; do set -- $a; $E 6 $1 $2; done > logs/q6_klein.log
