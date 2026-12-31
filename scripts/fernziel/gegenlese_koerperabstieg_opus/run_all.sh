#!/bin/sh
# Gegenlese Koerperabstieg/MR-Koerperblock (Opus): eigene Rechnungen + Dots Pruefer.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for s in schranken zentren hermite kleinrechnungen; do
    python3 "$s.py" > "$tmp/$s.txt"
    diff -u "ref/$s.txt" "$tmp/$s.txt"
    printf '%s: identisch\n' "$s"
done
# Dots Pruefer unveraendert laufen lassen (vergleichen ihre eigenen Referenzen)
sh ../staerke5_koerperabstieg_dot/run.sh > "$tmp/dotA.txt"
tail -n 3 "$tmp/dotA.txt"
sh ../staerke5_mr_koerperblock_dot/run.sh > "$tmp/dotB.txt"
tail -n 5 "$tmp/dotB.txt"
echo "alle Pruefungen OK"
