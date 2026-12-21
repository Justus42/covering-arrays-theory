#!/usr/bin/env bash
# Teillauf p = 11, K = 4: vollständige Suche für alle o = 3..62 (alle 7-Netze mit Ankern, deren minimaler
# Linientyp >= 3 ist; Definition in netz.c und im Bericht). Etwa 1,5 h Wanduhr auf 4 Threads.
# Schreibt teillauf/loes_o3.txt (Lösungen), teillauf/run.err (Fortschritt je o), teillauf/run.out (Summen).
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p work teillauf
gcc -O2 -march=native -Wno-alloc-size-larger-than -o work/netz netz.c -lm -lpthread
work/netz run 11 4 4 teillauf/loes_o3.txt 3 62 > teillauf/run.out 2> teillauf/run.err
