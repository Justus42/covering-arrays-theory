#!/bin/bash
# q=9: Bahnensuche unter G9 (F9-Translation, Spalten 0..8), Start 945er-Array minus eine Bahn plus 8 freie Zeilen, N=944.
cd "$(dirname "$0")"
export GSA_CYC=200
./gsa 9 11 104 8 0 grp/f9trans_9_11.txt 21 2000 20 out/o9_r0 start/o9_r0.txt > out/o9_r0.log 2>&1 &
./gsa 9 11 104 8 0 grp/f9trans_9_11.txt 22 2000 60 out/o9_r1 start/o9_r1.txt > out/o9_r1.log 2>&1 &
wait
