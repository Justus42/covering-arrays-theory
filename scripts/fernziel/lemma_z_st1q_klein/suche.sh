#!/usr/bin/env bash
# Suchlaeufe (nicht Teil von run_all.sh). Je Instanz Zeitgrenze von aussen (timeout, Exit 124 = offen).
# Aufruf: ./suche.sh <liste> ; jede Zeile der Liste: <sekunden> <argumente fuer phantom_sat.py>
cd "$(dirname "$0")"; mkdir -p logs
while read -r T ARGS; do
  [ -z "$T" ] && continue
  echo "$ARGS" | grep -q '^#' && continue
  name=$(echo "$ARGS" | tr ' ' '_')
  start=$(date +%s)
  timeout "$T" python3 phantom_sat.py $ARGS > "logs/$name.log" 2>&1; rc=$?
  end=$(date +%s)
  [ $rc -eq 124 ] && echo "phantom_sat.py $ARGS: offen nach $T s (timeout)" >> "logs/$name.log"
  echo "$(date -u +%FT%TZ) rc=$rc $((end-start))s :: $(tail -1 logs/$name.log)"
done < "$1"
