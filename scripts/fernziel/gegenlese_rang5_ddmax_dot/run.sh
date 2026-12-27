#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 HUP INT TERM
g++ -O3 -std=c++17 rang5.cpp -o "$tmp/rang5"
g++ -O3 -std=c++17 dd.cpp -o "$tmp/dd"
"$tmp/rang5" > "$tmp/range"
cmp "$tmp/range" range-reference.txt
"$tmp/rang5" anchors > "$tmp/anchors0"
tail -n +2 "$tmp/anchors0" > "$tmp/anchors"
cmp "$tmp/anchors" anchor-reference.txt
"$tmp/rang5" codes > "$tmp/raum0"
tail -n +2 "$tmp/raum0" > "$tmp/raum"
cmp "$tmp/raum" raum-reference.txt
"$tmp/dd" > "$tmp/dd.txt"
cmp "$tmp/dd.txt" dd-reference.txt
"$tmp/dd" 3 > "$tmp/positive"
cmp "$tmp/positive" dd-positive-reference.txt
python3 checks.py > "$tmp/checks"
cmp "$tmp/checks" checks-reference.txt
cat "$tmp/range" "$tmp/dd.txt" "$tmp/positive" "$tmp/checks"
echo 'all six reference comparisons identical'
