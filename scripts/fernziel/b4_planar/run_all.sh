#!/bin/bash
# B4: alle 4-MOLS(9) mit planarem Quadrat. Gesamtlauf; Protokoll nach stdout (output.txt), Einzellogs in logs/.
# Braucht: gcc, nauty/Traces 2.8.8 (libnauty-dev, dreadnaut), Python 3 (Standardbibliothek; prep.py nutzt
# ../mds_q9_t7 und dreadnaut). Laufzeit etwa 15 min auf 1 Thread (davon P0 ohne Symmetrie etwa 7 min).
# NOSYM0=0 ./run_all.sh  ueberspringt den Lauf ohne Symmetrie fuer P0.
set -e
cd "$(dirname "$0")"
mkdir -p input logs certs
echo "== Vorbereitung (prep.py)"
python3 prep.py
gcc -O3 -march=native -Wall -DWORDSIZE=64 -DMAXN=0 -I/usr/include/x86_64-linux-gnu/nauty -I/usr/include/nauty \
    -o b4 b4.c -lnautyL0
echo "== Maximalitaet der 96 Vertreter"
./b4 input/P0.txt input/reps.txt reps > logs/reps.txt
tail -1 logs/reps.txt
for i in 0 1 2 3 4 5 6 7 8 9 10; do
    echo "== P$i"
    ./b4 input/P$i.txt input/reps.txt sym certs/P$i.txt > logs/P$i.sym.txt
    ./b4 input/P$i.txt input/reps.txt sym2 > logs/P$i.sym2.txt
    if [ "$i" != 0 ] || [ "${NOSYM0:-1}" != 0 ]; then
        ./b4 input/P$i.txt input/reps.txt nosym > logs/P$i.nosym.txt
    fi
    xz -9 -f certs/P$i.txt
done
echo "== Zusammenfassung (summary.py)"
python3 summary.py
echo "== Unabhaengige Pruefung der Zertifikate (verify_certs.py)"
python3 verify_certs.py
echo "== Gegenprobe der Tripelzahlen ueber die Massenformel (mass.py)"
python3 mass.py
