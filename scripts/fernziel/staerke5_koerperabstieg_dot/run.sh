#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
for s in bounds geometry frames; do
    python3 "$s.py" > "$tmp/$s.txt"
    diff -u "ref/$s.txt" "$tmp/$s.txt"
    printf '%s: identical\n' "$s"
done
