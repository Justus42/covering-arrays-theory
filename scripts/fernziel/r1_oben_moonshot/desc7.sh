#!/bin/bash
# q=7: Abstieg unter G7 (z-Translation auf Spalten 0..6) ab Phase-6A-Coset-Lift (490), je 1800 s.
cd "$(dirname "$0")"
export GSA_CYC=120
./gsa 7 9 70 0 0 grp/zt_7_9.txt 31 1800 0.7 out/d7_a start/coset7.txt > out/d7_a.log 2>&1 &
./gsa 7 9 70 0 0 grp/zt_7_9.txt 32 1800 2.5 out/d7_b start/coset7.txt > out/d7_b.log 2>&1 &
wait
