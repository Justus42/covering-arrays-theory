#!/bin/bash
# R3R4-RECHNUNG: Gate 0 und die schnellen Teile von A1/A2 reproduzieren (Repo-Wurzel als cwd).
# Voraussetzungen: CaDiCaL, Kissat, drat-trim (Pfade in run_sat.py), GAP mit SmallGroups, gcc.
# Lange Instanzen (30 min) nicht enthalten; Befehle dafuer im Bericht §A1.3.
set -u
R=scripts/fernziel/r3r4
W=${1:-/tmp/r3r4_lauf}
mkdir -p "$W"
echo "## Gate 0 (a)"
for k in 2 4 6 8; do python3 $R/run_sat.py 2 $k 3 --out "$W/sat"; python3 $R/run_sat.py 2 $k 4 --out "$W/sat"; done
echo "## Gate 0 (b)"
python3 $R/run_sat.py 3 3 6 --out "$W/sat"; python3 $R/run_sat.py 3 3 7 --out "$W/sat"
python3 $R/run_sat.py 3 3 6 --enc B --out "$W/sat"; python3 $R/run_sat.py 3 3 7 --enc B --out "$W/sat"
python3 $R/run_sat.py 3 3 7 --sym none --solver kissat --out "$W/sat"
python3 $R/run_sat.py 3 3 7 --sym vpl --out "$W/sat"
echo "## Gate 0 (c)"
for k in 2 3 4 5 6 7; do python3 $R/polychrom_check.py sumfiber 3 5 1,2 $k; python3 $R/polychrom_check.py sumfiber 4 9 1,3,4 $k; done
for k in 2 3 4 5 6; do python3 $R/polychrom_check.py sumfiber 5 13 1,2,6,9 $k; done
python3 $R/polychrom_check.py sumfiber 2 3 1 8
echo "## Gate 0 (c) Negativkontrollen"
python3 $R/polychrom_check.py sumfiber 4 9 1,2,4 4; python3 $R/polychrom_check.py sumfiber 5 14 1,2,6,9 4
echo "## A1 q = 3"
python3 $R/run_sat.py 3 5 6 --out "$W/sat"; python3 $R/run_sat.py 3 5 6 --enc B --out "$W/sat"
python3 $R/run_sat.py 3 5 6 --solver kissat --out "$W/sat"; python3 $R/run_sat.py 3 5 6 --sym vpl --out "$W/sat"
python3 $R/run_sat.py 3 6 6 --out "$W/sat"; python3 $R/run_sat.py 3 7 6 --out "$W/sat"
echo "## A2 Gruppen"
gap -q -b $R/export_groups.g < /dev/null > "$W/groups60.txt"; sha256sum "$W/groups60.txt"
gcc -O2 -o "$W/groupsearch" $R/groupsearch.c
for q in 3 4 5 6 7; do "$W/groupsearch" $q $q < "$W/groups60.txt" > "$W/gs_q$q.txt" 2> "$W/gs_q$q.err"; echo "q=$q $(cat "$W/gs_q$q.err") $(grep -c ^FOUND "$W/gs_q$q.txt") FOUND"; done
for f in docs/fernziel/r3r4/a2_gruppen/q7_*.json; do python3 $R/polychrom_check.py group "$f" 6; done
python3 $R/sl23_check.py
