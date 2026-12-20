#!/bin/bash
# Laeufe der Nachoptimierung CA(4250;5,7,5), 20.12.2026 (Reihenfolge wie im Bericht). Aus diesem Ordner:
set -u; SRC=../../../results/phase7/CA_4250_5_7_5.txt
gcc -O2 -o dontcare dontcare.c && gcc -O2 -o sa4249 sa4249.c -lm && gcc -O2 -o sa_bahn sa_bahn.c -lm
./dontcare $SRC > out/dontcare_4250.txt                                   # Schritt 1
python3 aut.py $SRC 5 > out/aut_4250.json                                 # Schritt 3 (pynauty)
# Schritt 2: SA bei N = 4249 (Zeile 1875 gestrichen); Argumente: start drop seed sek T0 T1 stage cand prefix
for p in "0.5 0.05 4" "0.3 0.05 8" "0.25 0.02 1" "0.15 0.02 4"; do set -- $p; ./sa4249 $SRC 1875 7 40 $1 $2 5000000 $3 out/sw_$1_$3 > out/sw_$1_$3.log & done; wait
for p in "0.6 11" "0.7 12" "0.8 13" "1.0 14"; do set -- $p; ./sa4249 $SRC 1875 $2 300 $1 0.08 30000000 4 out/l_$1 > out/l_$1.log & done; wait
# Schritt 3: Bahn-SA unter H <= T, |H| = 5, N = 4245
i=0; for p in "1,0,0 1.0" "0,1,0 2.0" "0,0,1 0.6" "1,1,1 1.5"; do set -- $p; i=$((i+1)); ./sa_bahn $SRC "$1" 1 2$i 60 $2 0.1 2000000 4 out/b5_$i > out/b5_$i.log & done; wait
# Schritt 2b: Abstand-1-Zuege (cand 0 = bester, -1 = zufaelliger Kandidat)
for p in "0.5 31" "1.0 32" "2.0 33" "3.0 34"; do set -- $p; ./sa4249 $SRC 1875 $2 60 $1 0.2 300000 0 out/d1_$1 > out/d1_$1.log & done; wait
./sa4249 $SRC 1875 41 600 1.0 0.2 2000000 -1 out/r_m1_10 > out/r_m1_10.log &
./sa4249 $SRC 1875 42 600 2.0 0.3 2000000 -1 out/r_m1_20 > out/r_m1_20.log &
./sa4249 $SRC 1875 43 600 0.7 0.1 60000000 4 out/r_c4_07 > out/r_c4_07.log &
./sa_bahn $SRC "0,0,1" 1 44 600 6.0 0.5 2000000 2 out/r_b5 > out/r_b5.log &
wait
./sa4249 $SRC 1876 51 600 1.0 0.2 3000000 0 out/f_a > out/f_a.log &
./sa4249 $SRC 1877 52 600 0.5 0.5 3000000 0 out/f_b > out/f_b.log &
./sa4249 $SRC 250 53 600 0.6 0.1 60000000 4 out/f_c > out/f_c.log &
wait
