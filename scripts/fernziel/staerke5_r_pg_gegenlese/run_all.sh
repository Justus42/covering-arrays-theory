#!/bin/sh
# Gegenlese Opus zu STAERKE5_R_PG_NEON.md: rechnerische Stuetzung.
# Schreibt output.txt (deterministisch) und laufzeit.txt; Python 3, nur Standardbibliothek.
set -eu
cd "$(dirname "$0")"
t0=$(date +%s.%N)
{
  echo "== A. Segre-freie Kontrolle von §1: alle Boegen der Form durch (1,0),(2,0) =="
  for q in 5 7 9 11 13; do python3 arcs.py $q; done
  echo "== B. gemischte q-Bueschel durch (1,0) (Neon §4; erwartet 0 fuer q >= 7) =="
  for q in 5 7 9 11 13; do python3 mixed.py $q; done
  echo "== C. q = 5 (Neon §5) =="
  python3 q5.py
} > output.txt
t1=$(date +%s.%N)
python3 -c "import sys,platform; print(f'Gesamtlaufzeit {float(sys.argv[2])-float(sys.argv[1]):.2f} s; Python {platform.python_version()}; {platform.processor() or platform.machine()}; 1 Thread')" "$t0" "$t1" > laufzeit.txt
cat output.txt laufzeit.txt
