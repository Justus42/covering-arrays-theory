#!/bin/bash
# KONZ-LAUF2: volles Problem q = 5 (c = 5, P = Einheit) mit Startloesung s = 300
# aus Lauf 1, 900 s; dazu q = 7, c = 4, P = zufall:1, 300 s.  4 Threads, Saat 1.
cd "$(dirname "$0")"
echo "$(date -u +%T) start voll 5 (Hinweis quot_q5_c3_kubik)" >> roh/lauf2_protokoll.txt
python3 voll.py 5 900 4 roh/quot_q5_c3_kubik.txt > roh/voll_q5.txt 2>&1
echo "$(date -u +%T) ende  voll 5: $(grep -m1 '^|C|' roh/voll_q5.txt)" >> roh/lauf2_protokoll.txt
echo "$(date -u +%T) start 7 4 zufall:1" >> roh/lauf2_protokoll.txt
python3 quot.py 7 4 zufall:1 300 4 > roh/quot_q7_c4_zufall1.txt 2>&1
echo "$(date -u +%T) ende  7 4 zufall:1: $(grep -m1 '^|C|' roh/quot_q7_c4_zufall1.txt)" >> roh/lauf2_protokoll.txt
