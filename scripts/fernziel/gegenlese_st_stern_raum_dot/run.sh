#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for f in geometry budgets moments ternary; do
    python3 "$f.py" > "$tmp/$f.txt"
    diff -u "ref/$f.txt" "$tmp/$f.txt"
    cat "$tmp/$f.txt"
done
printf '%s\n' 'Alle vier Referenzvergleiche identisch.'
