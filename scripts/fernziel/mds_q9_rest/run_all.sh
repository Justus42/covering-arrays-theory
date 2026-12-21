#!/usr/bin/env bash
# Gesamtlauf q=9, t=5 (vollständig) und t=6 (vollständig mit EW-Daten), Kontrollen q=7,8, Machbarkeitsmessung t=7.
# Aufruf aus diesem Verzeichnis: ./run_all.sh > output.txt 2>&1
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# mds_q9_rest Gesamtlauf $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; $(dreadnaut --version 2>&1 | head -1 || true)"
echo "# EW-Daten: $(sha256sum data/maxMOLS9.5.txt data/maxMOLS9.4.txt | tr '\n' ' ')"
gcc -O2 -o cand cand.c; gcc -O2 -o dlx dlx.c; gcc -O2 -o color color.c
step() { echo; echo "===== $* ====="; local s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]"; }
filt() { grep -v "^      U:" || true; }
# Spezies (Netze aus den Ebenen) und EW-Abgleich
for m in 1 2 3 4; do step python3 nets.py 9 $m; done
step python3 ew_mols.py
# t = 5 (m = 2): Kette mit DLX-Zerlegung und mit Färbung, Kontrollen q = 7, 8
for q in 7 8 9; do step python3 chain.py $q 2 color; done
for q in 7 8 9; do step python3 chain.py $q 2; done
for q in 7 8 9; do step python3 analyze_chain.py $q 2; done
for q in 7 8 9; do step python3 linear_check.py $q 2; done
for q in 7 8 9; do step python3 indep_rest.py $q; done
for q in 7 8 9; do step python3 indep_final.py $q 2; done
# t = 6 (m = 3): Kontrollen q = 7, 8 (dort alle Netze einbettbar), q = 9 mit den 36 maximalen 5-MOLS(9)
for q in 7 8; do step python3 chain.py $q 3 color; done
step python3 chain.py 9 3 color data/maxMOLS9.5.txt
for q in 7 8; do step python3 analyze_chain.py $q 3 _color; done
step python3 analyze_chain.py 9 3 _color_full
for q in 7 8; do step python3 linear_check.py $q 3 _color; done
step python3 linear_check.py 9 3 _color_full
for q in 7 8; do step python3 indep_final.py $q 3 _color; done
step python3 indep_final.py 9 3 _color_full
# t = 7: Spezies von 4-MOLS(9) und Kostenmessung Stufe 2 -> 3 (zwei Spezies, vollständige DLX-Läufe)
step python3 species4.py
step python3 measure_t7.py 0 80
step python3 class_table.py 9 3 _color_full
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
