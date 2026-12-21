#!/bin/bash
# Reproduktion: ./run_all.sh > output.txt   (Laufzeiten gehen nach stderr)
# LONG=1 ./run_all.sh rechnet zusaetzlich mu(13, 5) mit mu.c (ein Programm, etwa 25 min auf 4 Kernen).
set -e
cd "$(dirname "$0")"
gcc -O3 -march=native -fopenmp -o mu mu.c
echo "== 1. mu(PRS(p+1, t-1)), Programm 1 (mu.c, alle Nebenklassen)"
for a in "5 4" "7 4" "7 5" "11 4" "11 5"; do ./mu $a; done
if [ "${LONG:-0}" = 1 ]; then ./mu 13 5; fi
echo
echo "== 2. mu, Programm 2 (mu2.py, Nullstellen-Normierung, dividierte Differenzen)"
for a in "5 4" "7 4" "7 5" "11 4" "11 5"; do python3 mu2.py $a; done
echo
echo "== 3. Lemma E: tiefe Loecher von Y = RS(k') auf p+2-j Punkten (m = 0 <=> tiefes Loch), Programm 1 (mu.c)"
echo "   Aufruf mu p k'+1 j-1; Vorhersage: Zahl der Nebenklassen mit m = 0 ist (j-1)(p-1)"
for a in "5 3 1" "7 3 1" "7 4 1" "7 3 2" "11 3 1" "11 4 1" "11 3 2"; do ./mu $a | head -2; done
echo
echo "== 4. Lemma E, Programm 2 (holes2.py, Lagrange, Zugehoerigkeit zu D_z)"
for a in "5 2 1" "7 2 1" "7 3 1" "7 2 2" "11 2 1" "11 3 1" "11 2 2"; do python3 holes2.py $a; done
echo
echo "== 5. Schranken c(p, t) (bounds.py)"
python3 bounds.py
echo
echo "== 6. Zweitrechnung der Schranken (bounds2.py)"
python3 bounds2.py
