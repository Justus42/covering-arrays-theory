#!/usr/bin/env bash
# Knuth-Schaetzer p = 13, K = 6, je o einzeln (S Pfade, Saat), 4 Prozesse parallel; Ausgabe mess/est13_s<seed>.txt
set -euo pipefail
cd "$(dirname "$0")"
S=${1:-2000}; seed=${2:-1}; J=${3:-4}
mkdir -p work mess
gcc -O2 -march=native -o work/netz13 netz13.c -lm -lpthread
os=$(awk '/^o /{print $2}' mess/info13.txt)
for o in $os; do echo "$o"; done | xargs -P "$J" -I{} sh -c "work/netz13 est 13 6 $S $seed {} --detail 2>/dev/null > work/est_${seed}_{}.txt"
{ echo "# netz13 est 13 6 $S $seed <o> --detail, $(date -u +%Y-%m-%dT%H:%M:%SZ)"; for o in $os; do cat "work/est_${seed}_$o.txt"; done; } > "mess/est13_s$seed.txt"
