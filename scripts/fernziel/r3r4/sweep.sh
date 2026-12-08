#!/bin/bash
# sweep.sh q k Mstart [weitere run_sat-Optionen]: M aufsteigend bis UNSAT oder offen
q=$1; k=$2; M=$3; shift 3
cap=$((q*q-q+1))
while [ $M -le $cap ]; do
  line=$(python3 "$(dirname "$0")/run_sat.py" $q $k $M "$@")
  echo "$line"
  case "$line" in *"| SAT |"*) M=$((M+1));; *) break;; esac
done
