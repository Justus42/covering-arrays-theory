#!/bin/bash
# Screening q=7, k=9: je Gruppe 150 s, Seed 1, T0=3, Zyklus 50 s. Format: name m f const
cd "$(dirname "$0")"
export GSA_CYC=50
run(){ ./gsa 7 9 $2 $3 $4 grp/$1.txt 1 150 3 out/s7_$1 > out/s7_$1.log 2>&1; }
run symshift_7_9 70 30 0 & run symaff_7_9 11 30 1 & run agl_2_3_7_9 9 0 1 & run agl_3_2_7_9 7 9 1 & wait
run frob_7_3_7_9 23 30 0 & run frob_7_6_7_9 11 30 1 & run cycsh_7_7_9 70 30 0 & run triv_7_9 0 520 0 & wait
