#!/bin/bash
# loese.sh <name> <q> [stern_cnf-Optionen...]: CNF bauen, Kissat lösen, Rohausgabe nach roh/<name>.txt
# Umgebung: KISSAT (Pfad zum Binary), ZEIT (Sekunden, Standard 7200), PROOF=1 schreibt DRAT nach cnf/<name>.drat
set -u
name=$1; q=$2; shift 2
K=${KISSAT:-kissat}; ZEIT=${ZEIT:-7200}
mkdir -p cnf roh
python3 stern_cnf.py $q "$@" > cnf/$name.cnf
extra=""; [ "${PROOF:-0}" = 1 ] && extra="--no-binary cnf/$name.drat"
{
  echo "# $(date -u +%FT%TZ) $K --time=$ZEIT cnf/$name.cnf $extra"
  echo "# sha256 cnf: $(sha256sum cnf/$name.cnf | cut -d' ' -f1)"
  start=$(date +%s.%N)
  $K --time=$ZEIT cnf/$name.cnf $extra
  rc=$?
  ende=$(date +%s.%N)
  echo "# exit=$rc wall=$(echo "$ende - $start" | bc) s"
} > roh/$name.txt 2>&1
echo "$name: $(grep '^s ' roh/$name.txt) $(tail -1 roh/$name.txt)"
