#!/bin/bash
# Screening q=7, zweite Haelfte (nachgeholt, gleiche Parameter wie screen_q7.sh): je 150 s, Seed 1, T0=3, Zyklus 50 s.
cd "$(dirname "$0")"
export GSA_CYC=50
run(){ ./gsa 7 9 $2 $3 $4 grp/$1.txt 1 150 3 out/s7_$1 > out/s7_$1.log 2>&1; }
run frob_7_3_7_9 23 30 0 & run frob_7_6_7_9 11 30 1 & run cycsh_7_7_9 70 30 0 & run zt_7_9 70 30 0 & wait
