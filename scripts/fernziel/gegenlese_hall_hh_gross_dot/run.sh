#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT HUP INT TERM
c++ -O3 -std=c++17 hh_independent.cpp -o "$tmp/hh"
"$tmp/hh" > "$tmp/hh.txt"
diff -u ref/hh.txt "$tmp/hh.txt"
python3 -I check_z_independent.py > "$tmp/z.txt"
diff -u ref/z.txt "$tmp/z.txt"
cat "$tmp/hh.txt" "$tmp/z.txt"
echo "Referenzvergleich: OK"
