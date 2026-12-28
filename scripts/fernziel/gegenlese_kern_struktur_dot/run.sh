#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
export PYTHONDONTWRITEBYTECODE=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
python3 check.py > "$tmp/check.txt"
python3 cliques.py > "$tmp/cliques.txt"
python3 families.py > "$tmp/families.txt"
for f in check cliques families; do
  cmp "$tmp/$f.txt" "ref/$f.txt"
  printf '%s\n' "$f: Referenz bestaetigt"
done
printf '%s\n' 'Alle drei Referenzen bestaetigt.'
