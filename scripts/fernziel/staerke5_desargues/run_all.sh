#!/usr/bin/env bash
# Kontrollen zu docs/fernziel/STAERKE5_DESARGUES_OPUS.md. Nur Python-Standardbibliothek.
# Aufruf aus diesem Ordner: ./run_all.sh   (schreibt output.txt neu, Laufzeiten nach laufzeit.txt)
set -euo pipefail
# kein __pycache__ in ../staerke5_ohne_e (ebenen.py wird nur gelesen)
cd "$(dirname "$0")"
start=$(date +%s%N)
PYTHONDONTWRITEBYTECODE=1 python3 check.py > output.txt 2> laufzeit.txt
ende=$(date +%s%N)
echo "Wanduhr gesamt: $(( (ende - start) / 1000000 )) ms" >> laufzeit.txt
cat output.txt
tail -n 1 laufzeit.txt
