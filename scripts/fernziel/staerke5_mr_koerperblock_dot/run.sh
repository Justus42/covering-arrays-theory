#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
c++ -O3 -std=c++17 twist.cpp -o "$tmp/twist"
"$tmp/twist" > "$tmp/twist.txt"
diff -u ref/twist.txt "$tmp/twist.txt"
printf '%s\n' 'twist: identical'
for s in local moments extension; do
    python3 "$s.py" > "$tmp/$s.txt"
    diff -u "ref/$s.txt" "$tmp/$s.txt"
    printf '%s: identical\n' "$s"
done
python3 shortchart.py "$tmp/models.json" > "$tmp/shortchart.txt"
diff -u ref/shortchart.txt "$tmp/shortchart.txt"
diff -u short-models.json "$tmp/models.json"
printf '%s\n' 'shortchart and JSON: identical'
