#!/bin/sh
# Reproduktion: LEMMA_Z_ST_STERN_RAUM_OPUS.md.  Python 3, Standardbibliothek, deterministisch.
# Aufruf aus diesem Verzeichnis:  sh run_all.sh > /tmp/a.txt && diff /tmp/a.txt ausgabe.txt
set -e
cd "$(dirname "$0")"
echo "== gegenbeispiel.py (Satz 3) =="
python3 gegenbeispiel.py
echo "== paarbudget.py (Satz 2, Lemma 3) =="
python3 paarbudget.py
echo "== ternaer.py (Lemma 4, F6) =="
python3 ternaer.py
echo "== annullator.py (Lemma 6, Lemma 7, F6) =="
python3 annullator.py
echo "== schranken.py (Satz 5) =="
python3 schranken.py
