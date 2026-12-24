#!/usr/bin/env bash
# CP-SAT bei q = 4 (nicht Teil von run_all.sh); je Lauf hoechstens 900 s, vier Threads.
# Startloesung: Hamming-Faser (164 Woerter) mit Ergaenzung aus lemma_z_fc0/witness (N = 362).
set -u
cd "$(dirname "$0")"
python3 solve.py 4 362 164 max 900 hint/q4_N362_S.txt hint/q4_K164.txt
python3 solve.py 4 362 164 min 900 hint/q4_N362_S.txt hint/q4_K164.txt
python3 solve.py 4 362 140 max 900 hint/q4_N362_S.txt hint/q4_K140.txt
python3 solve.py 4 362 120 max 900 hint/q4_N362_S.txt hint/q4_K120.txt
