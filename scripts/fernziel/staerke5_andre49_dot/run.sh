#!/bin/sh
set -eu
cd "$(dirname "$0")"
base=$PWD
export PYTHONPATH="$base"
export OPENBLAS_NUM_THREADS=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for f in audit extend conics fixedtop extra segre independent outlier outlier2; do
  (cd "$tmp"; python3 "$base/$f.py") >"$tmp/$f.txt"
  cmp "ref/$f.txt" "$tmp/$f.txt"
  printf '%s: identisch\n' "$f"
done
printf '%s\n' 'Referenzvergleich: OK'
