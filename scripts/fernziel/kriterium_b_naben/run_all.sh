#!/bin/sh
# Reproduktion aller Ausgaben; Aufruf aus scripts/fernziel/kriterium_b_naben
set -e
for N in 33 34 36 40; do python3 sa_small.py 3 $N 1 400000 modelle/CA_${N}_3_5_3_s1.txt; done > out/sa_log.txt
for N in 380 420; do python3 sa_small.py 4 $N 1 3000000 modelle/CA_${N}_4_6_4_s1.txt; done >> out/sa_log.txt
python3 naben_check.py ../nachopt464/out/CA_328_4_6_4_start_c0.txt 4 > out/q4_CA_328.txt
python3 naben_check.py ../../../results/phase7/CA_4250_5_7_5.txt 5 > out/q5_CA_4250.txt
for N in 33 34 36 40; do python3 naben_check.py modelle/CA_${N}_3_5_3_s1.txt 3; done > out/modelle_q3.txt
for N in 380 420; do python3 naben_check.py modelle/CA_${N}_4_6_4_s1.txt 4; done > out/modelle_q4.txt
