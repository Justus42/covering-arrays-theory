#!/bin/sh
# Eigene Aufzaehlung q = 6 oberhalb k = 3 (lange Laeufe, je Teil parallel).  Schwellen aus schwellen.py
# (k = 4 mit Dots 596, k = 9 mit 306 statt der K6-Reserve).  Aufruf: ./run_q6.sh [k ...]
set -e
cd "$(dirname "$0")"
mkdir -p build logs
[ -x build/ge_enum ] || cc -O2 -Wall -o build/ge_enum ge_enum.c
ks=${*:-"4 5 6 7 8 9 10 11"}
for k in $ks; do
  case $k in 4) s=596;; 5) s=538;; 6) s=480;; 7) s=422;; 8) s=364;; 9) s=306;; 10) s=248;; 11) s=190;; esac
  np=2; [ $k -le 5 ] && np=4
  [ $k -eq 4 ] && np=2
  p=0; while [ $p -lt $np ]; do
    ( t0=$(date +%s); ./build/ge_enum 6 $k $s 2 $p $np > logs/q6_k${k}_p$p.log; echo "sec=$(( $(date +%s)-t0 ))" >> logs/q6_k${k}_p$p.log ) &
    p=$((p+1)); done
  wait
done
