#!/bin/bash
# Nachoptimierung: Tabellen-Array minus eine Zeile, SA-Reparatur, 2400 s je Lauf, Zyklus 300 s, T0=1.
cd "$(dirname "$0")"
export GSA_CYC=300
./gsa 7 9 0 468 0 grp/triv_7_9.txt 11 2400 1 out/p7_r0 start/p7_r0.txt > out/p7_r0.log 2>&1 &
./gsa 7 9 0 468 0 grp/triv_7_9.txt 12 2400 1 out/p7_r1 start/p7_r1.txt > out/p7_r1.log 2>&1 &
./gsa 9 11 0 944 0 grp/triv_9_11.txt 13 2400 1 out/p9_r0 start/p9_r0.txt > out/p9_r0.log 2>&1 &
./gsa 9 11 0 944 0 grp/triv_9_11.txt 14 2400 1 out/p9_r71 start/p9_r71.txt > out/p9_r71.log 2>&1 &
wait
