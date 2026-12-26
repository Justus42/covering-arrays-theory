#!/bin/sh
# Reproduziert die Rechnungen von docs/fernziel/STAERKE5_Z2_OPUS.md. Deterministisch.
# Etwa 17 min Wanduhr auf 4 Kernen. Schreibt output.txt.
# Abhaengigkeiten: gcc (C-Standardbibliothek), python3 (Standardbibliothek);
# Eingaben ../staerke5_additiv/c9.txt, c25.txt (Fable, im Repo).
set -e
cd "$(dirname "$0")"
gcc -O2 -o arcz2 arcz2.c
gcc -O2 -o z2add z2add.c
{
echo "== D/E Proben ohne Suche (check_z2.py) =="
python3 check_z2.py
./part_b.sh
./part_f.sh
} > output.txt 2>&1
rm -f arcz2 z2add
echo done
