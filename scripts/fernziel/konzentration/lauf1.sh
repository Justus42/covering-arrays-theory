#!/bin/bash
# KONZ-LAUF1: Quotientenmodelle oberste Stufe, CP-SAT, 4 Threads, Saat 1.
cd "$(dirname "$0")"
mkdir -p roh
for a in "3 3 kubik" "4 3 kubik" "4 3 zufall:1" "5 3 kubik" "5 3 zufall:1" "7 3 kubik" "7 3 zufall:1" "8 3 zufall:1" "9 3 zufall:1" \
         "4 4 kubik" "4 4 zufall:1" "5 4 kubik" "5 4 zufall:1" "7 4 kubik"; do
  set -- $a
  f=roh/quot_q$1_c$2_${3/:/}.txt
  echo "$(date -u +%T) start $a" >> roh/lauf1_protokoll.txt
  python3 quot.py $1 $2 $3 300 4 > $f 2>&1
  echo "$(date -u +%T) ende  $a: $(grep -m1 '^|C|' $f)" >> roh/lauf1_protokoll.txt
done
