#!/usr/bin/env bash
# EXAKT-KLEIN Teil B: Worker zieht Faelle "N k v V0 V1 timeout" aus einer Warteschlange (flock)
# und loest sie mit teil_b_fall.py. Aufruf: teil_b_pool.sh <scratch> <queue> <csv> <deadline_epoch>
set -u
S="$1"; Q="$2"; CSV="$3"; DL="$4"
REPO="$(cd "$(dirname "$0")/../../.." && pwd)"
while true; do
  line=$( { flock 8; l=$(head -n 1 "$Q"); [ -n "$l" ] && sed -i '1d' "$Q"; echo "$l"; } 8>"$Q.lock" )
  [ -z "$line" ] && break
  set -- $line
  T=$6; rem=$(( DL - $(date +%s) )); cap=$(( rem * 10 / 15 )); [ $cap -lt $T ] && T=$cap
  if [ $T -lt 60 ]; then echo "$line NOT_STARTED" >> "$S/b_notstarted.txt"; continue; fi
  python3 "$REPO/scripts/fernziel/exakt_klein/teil_b_fall.py" $1 $2 $3 $4 $5 --workdir "$S/b_work" \
    --timeout $T --cadical "$S/cadical/build/cadical" --drat-trim "$S/drat-trim/drat-trim.real" \
    --csv "$CSV" >> "$S/b_pool.log" 2>&1
done
