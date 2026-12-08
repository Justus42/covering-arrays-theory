#!/bin/sh
# KATALOG-BILLIG: Bau, Gate 0 und Hauptlaeufe. Aufruf aus scripts/fernziel/katalog/:
#   ./run_katalog.sh build
#   ./run_katalog.sh gate0
#   ./run_katalog.sh main Q A B [NPARTS]     (z. B. main 4 3 2 1, main 5 5 4 4)
set -e
cd "$(dirname "$0")"
mkdir -p build out/gate0
case "$1" in
build)
  cc -O2 -o build/enum_kat enum_kat.c
  cc -O2 -o build/kanon_kat kanon_kat.c
  cc -O2 -DBREAK_SORT -o build/kanon_kat_breaksort kanon_kat.c
  cc -O2 -o build/raw_q4 raw_q4.c
  ;;
gate0)
  { echo "# Reproduktion der A3-Minima (enum_kat, R4/R5 an)"
    ./build/enum_kat 4 3 2 run 0 1 1 | grep -E "^k=|^part|^min"
    ./build/enum_kat 5 21 20 run 0 1 1 | grep -E "^k=|^part|^min"
    echo "# dieselben Laeufe ohne R4/R5"
    ./build/enum_kat 4 3 2 run 0 1 0 | grep -E "^k=|^part"
    ./build/enum_kat 5 21 20 run 0 1 0 | grep -E "^k=|^part"
    echo "# Kanonisierung"
    ./build/kanon_kat 3 selftest 20261208 1000
    ./build/kanon_kat 4 selftest 20261208 1000
    ./build/kanon_kat 5 selftest 20261208 1000
    echo "# Negativkontrolle: ohne z-Sortierung (muss Invarianzfehler melden)"
    ./build/kanon_kat_breaksort 4 selftest 20261208 1000 || true
  } > out/gate0/gate0.txt 2>&1
  ./build/enum_kat 4 3 2 dump 0 1 1 | grep "^S " | sort > out/gate0/dump_q4_r1.txt
  ./build/enum_kat 4 3 2 dump 0 1 0 | grep "^S " | sort > out/gate0/dump_q4_r0.txt
  cmp out/gate0/dump_q4_r1.txt out/gate0/dump_q4_r0.txt && echo "dump q=4 3/2 mit und ohne R4/R5 byte-gleich" >> out/gate0/gate0.txt
  ;;
gate0raw)
  for k in 2 3 4 5; do ./build/raw_q4 $k 3 2 0 1; done > out/gate0/raw_q4_k2-5.txt
  for p in 0 1 2 3; do ./build/raw_q4 6 3 2 $p 4 > out/gate0/raw_q4_k6_part$p.txt & done; wait
  # Vergleich nach dem Hauptlauf q = 4: python3 gate0_raw_cmp.py out/klassen_q4_3_2.txt out/gate0/raw_q4_*.txt
  ;;
main)
  Q=$2; A=$3; B=$4; NP=${5:-1}; TL=${6:-0}; tag=q${Q}_${A}_${B}
  i=0; while [ $i -lt $NP ]; do timeout $TL ./build/enum_kat $Q $A $B dump $i $NP 1 > out/dump_${tag}_part$i.txt & i=$((i+1)); done; wait
  cat out/dump_${tag}_part*.txt | ./build/kanon_kat $Q classify > out/klassen_${tag}.txt
  ;;
esac
