#!/bin/bash
# Z-T, KV-L ueber Mittelung beider Endpunkte (Opus): alle Rechnungen. Ausgabe nach stdout (= output.txt).
# Braucht gcc (C11, pthreads) und Python 3 mit numpy. Laufzeit etwa 40 min auf 4 Threads
# (q = 13: 8 bis 14 min je Lage; keine Einzelrechnung ueber 15 min).
set -e
cd "$(dirname "$0")"
BIN="${TMPDIR:-/tmp}/zt_kvl_streuung_$$"
gcc -O2 -std=c11 -Wall -o "$BIN" streuung.c -lpthread
echo "== lemmata.py"
python3 lemmata.py
echo "== streuung.c (4 Threads)"
for q in 7 11; do
    for L in M Z HM RD; do "$BIN" $q $L 4; done
done
for L in Z HM RD; do "$BIN" 13 $L 4; done
rm -f "$BIN"
echo "== Ende"
