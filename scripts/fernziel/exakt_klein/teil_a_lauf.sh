#!/usr/bin/env bash
# EXAKT-KLEIN Teil A: offene Teilfaelle M3-Q3-M42 auf 4 Kernen mit Wandzeitgrenze.
# Aufruf: teil_a_lauf.sh <scratch> <deadline_epoch> <csv>
# Jede Zeile der Fallliste: cube sub encoding timeout. Ein Fall startet nur, wenn
# timeout * 2.4 (Loesen + drat-trim) noch vor die Frist passt; sonst wird er gekuerzt
# (mindestens 120 s) oder nicht gestartet (NOT_STARTED).
set -u
S="$1"; DEADLINE="$2"; CSV="$3"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
run_one() {
  cube=$1; sub=$2; enc=$3; T=$4
  now=$(date +%s); rem=$(( DEADLINE - now ))
  cap=$(( rem * 10 / 24 ))
  [ "$cap" -lt "$T" ] && T=$cap
  if [ "$T" -lt 120 ]; then
    echo "$cube,$sub,,,$enc,,,,NOT_STARTED,,,,,,,,0" >> "$S/a_notstarted.csv"; return
  fi
  python3 "$REPO/scripts/fernziel/exakt_klein/teil_a_fall.py" "$cube" "$sub" --encoding "$enc" \
    --cubes-file "$S/cubes_42.txt" --workdir "$S/a_work" --timeout "$T" \
    --cadical "$S/cadical/build/cadical" --drat-trim "$S/drat-trim/drat-trim" --csv "$CSV" \
    > "$S/a_log_${cube}_${sub}.txt" 2>&1
}
export -f run_one; export S DEADLINE CSV REPO
cat <<LIST | xargs -P 4 -L 1 bash -c 'run_one "$@"' _
1401 29 stab324 2700
1401 30 stab324 2700
1401 34 stab324 2700
1403 22 stab324 900
1403 26 stab324 900
1403 28 stab324 900
1403 31 stab324 900
1401 33 base 900
LIST
echo "TEIL A FERTIG $(date -u +%FT%TZ)"
