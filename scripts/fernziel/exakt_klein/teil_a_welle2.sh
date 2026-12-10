#!/usr/bin/env bash
# EXAKT-KLEIN Teil A, Welle 2 nach Container-Neustart (06:05 UTC): gleiche Fallausfuehrung
# wie teil_a_lauf.sh, Zeitgrenze je Fall = Restzeit bis zur Frist / 2,4.
set -u
S="$1"; DEADLINE="$2"; CSV="$3"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
now=$(date +%s); T=$(( (DEADLINE - now) * 10 / 24 ))
for spec in "1403 22" "1403 28" "1403 31" "1401 30"; do
  set -- $spec
  python3 "$REPO/scripts/fernziel/exakt_klein/teil_a_fall.py" "$1" "$2" --encoding stab324 \
    --cubes-file "$S/cubes_42.txt" --workdir "$S/a_work" --timeout "$T" \
    --cadical "$S/cadical/build/cadical" --drat-trim "$S/drat-trim/drat-trim" --csv "$CSV" \
    > "$S/a2_log_$1_$2.txt" 2>&1 &
done
wait
echo "WELLE 2 FERTIG $(date -u +%FT%TZ)"
