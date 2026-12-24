#!/usr/bin/env bash
# CP-SAT-Raster bei q = 3 (nicht Teil von run_all.sh); je Lauf hoechstens 60 s, vier Threads.
# Startloesung jeweils: Hamming-Faser (18 Woerter) mit Ergaenzung (N = 33) aus lemma_z_fc0/witness, K gekuerzt.
set -u
cd "$(dirname "$0")"
for N in 33 34 35 36; do
  for K in 17 15 13 10; do
    python3 solve.py 3 $N $K max 60 hint/q3_N33_S.txt hint/q3_K$K.txt
  done
done
for K in 17 15 13 10; do python3 solve.py 3 36 $K min 60 hint/q3_N33_S.txt hint/q3_K$K.txt; done
