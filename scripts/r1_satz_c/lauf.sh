#!/usr/bin/env bash
# R1-SATZ-C-SCHWELLE: beide Implementierungen je zweimal (Wiederholungslauf),
# parallel, ueber alle ungeraden q in [QMIN, QMAX]; Laufzeiten und SHA-256.
# Aufruf: scripts/r1_satz_c/lauf.sh <ausgabeordner> [QMIN] [QMAX]
set -euo pipefail
OUT=${1:?ausgabeordner}; QMIN=${2:-3}; QMAX=${3:-1000001}
DIR=$(cd "$(dirname "$0")" && pwd)
mkdir -p "$OUT"
for x in a1:a a2:a b1:b b2:b; do
  n=${x%%:*}; i=${x##*:}
  ( s=$(date +%s.%N); python3 "$DIR/zeuge_$i.py" "$QMIN" "$QMAX" > "$OUT/$n.csv"
    e=$(date +%s.%N); echo "$n zeuge_$i.py $QMIN $QMAX $(echo "$e - $s" | bc) s" > "$OUT/$n.time" ) &
done
wait
cat "$OUT"/a1.time "$OUT"/a2.time "$OUT"/b1.time "$OUT"/b2.time
(cd "$OUT" && sha256sum a1.csv a2.csv b1.csv b2.csv)
cmp "$OUT/a1.csv" "$OUT/a2.csv" && cmp "$OUT/a1.csv" "$OUT/b1.csv" && cmp "$OUT/b1.csv" "$OUT/b2.csv" \
  && echo "BYTEGLEICH 4/4" || { echo "ABWEICHUNG"; exit 1; }
