#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
repo="$(cd "$1" && pwd)"
export OMP_NUM_THREADS=1
python3 data.py "$repo" >input.txt
g++ -O3 -std=c++17 stripe.cpp -o stripe
./stripe --check 0 <input.txt
mkdir -p batch join02
awk 'NR%82==1{print $1;}' input.txt | xargs -P "${JOBS:-6}" -I '{}' bash -c './stripe "$1" 0 0 <input.txt >batch/"$1".txt' _ '{}'
grep -hE '^(JA|NEIN)' batch/*.txt | sort -k2,2 >ausgabe-neulauf.txt
seq 0 8 | xargs -P "${JOBS:-6}" -I '{}' bash -c './stripe n06k2-02 0 "$1" n06k2-02 --all <input.txt >join02/"$1".txt 2>join02/"$1".log' _ '{}'
cat join02/*.log
python3 glue.py join02
python3 check_glue.py "$repo" join02
