#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' 0 HUP INT TERM
python3 check.py > "$tmp"
diff -u ref/check.txt "$tmp"
cat "$tmp"
printf '%s\n' 'Referenzvergleich: OK'
