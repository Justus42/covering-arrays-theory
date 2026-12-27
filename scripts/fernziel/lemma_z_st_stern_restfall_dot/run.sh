#!/bin/sh
set -eu
cd "$(dirname "$0")"
export PYTHONSAFEPATH=1
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for f in geometry layers nuclei; do
    python3 "$f.py" > "$tmp/$f.txt"
    diff -u "ref/$f.txt" "$tmp/$f.txt"
    cat "$tmp/$f.txt"
done
printf '%s\n' 'All three reference comparisons passed.'
