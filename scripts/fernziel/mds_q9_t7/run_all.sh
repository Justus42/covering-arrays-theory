#!/usr/bin/env bash
# Lauf t = 7 (q = 9, m = 4) mit Kontrollen. Aufruf aus diesem Verzeichnis: ./run_all.sh > output.txt 2>&1
# Ergebnisse je Spezies/Klasse liegen in work_q9_m4/ und werden bei erneutem Aufruf wiederverwendet.
set -euo pipefail
cd "$(dirname "$0")"
t0=$(date +%s)
echo "# mds_q9_t7 $(date -u +%Y-%m-%dT%H:%M:%SZ), Commit $(git rev-parse --short HEAD)"
echo "# Hardware: $(lscpu | grep 'Model name' | sed 's/ \+/ /g'), $(nproc) Threads; $(dreadnaut --version 2>&1 | head -1 || true)"
for p in cand cand2 dlx dlx2 dlx3 color color2; do gcc -O2 -o $p $p.c; done
step() { echo; echo "===== $* ====="; local s=$(date +%s.%N); "$@"; echo "[Dauer $(echo "$(date +%s.%N) - $s" | bc) s]"; }
# 1. Kontrolle der beschleunigten Programme: t = 5, 6 bei q = 7, 8, 9 gegen die Ketten aus mds_q9_rest
for qm in "7 2" "8 2" "9 2" "7 3" "8 3" "9 3"; do set -- $qm; step python3 chain7.py $1 $2 9 1; done
O=../mds_q9_rest
for x in "7 2 chain_q7_m2_color" "8 2 chain_q8_m2_color" "9 2 chain_q9_m2_color" "7 3 chain_q7_m3_color" "8 3 chain_q8_m3_color" "9 3 chain_q9_m3_color_full"; do
  set -- $x; step python3 compare_old.py $1 $2 $O/$3.json; done
# 2. Spezies von 4-MOLS(9) (96 = 74 + 22, EW) und lineare Vergleichsklassen
step python3 species4.py
step python3 lin7.py
# 3. Knuth-Schätzung der Stufe 2 -> 3 je Spezies (1000 Pfade)
step python3 estimate.py 1000
# 4. Stufe 2 -> 3 mit Wurzel-Symmetrie, dann Stufen 4..7
step python3 run_l3sym.py 4
step python3 compare_sym.py
step python3 finish_chain.py 4
# 5. Kontrollen der Kette
step python3 analyze_chain.py 9 4 _v2
step python3 lincheck7.py
step python3 indep_final.py 9 4 _v2
step python3 indep_dead.py
step python3 class_table7.py
echo; echo "# Gesamtdauer $(( $(date +%s) - t0 )) s"
