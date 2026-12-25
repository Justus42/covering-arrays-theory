#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
python3 -B src/check.py > "$tmp"
cat "$tmp"
diff -u ref/referenz.txt "$tmp"
printf '%s\n' 'Referenzvergleich: identisch'
