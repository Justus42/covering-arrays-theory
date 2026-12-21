#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -f "$work/orbit" "$work/a" "$work/b" "$work/counts"; rmdir "$work"' EXIT
g++ -std=c++17 -Wall -Wextra -O3 orbit.cpp -o "$work/orbit"
python3 check.py > "$work/a"
"$work/orbit" > "$work/b"
awk '/^p=/{print $1,$2} /^k=/ && $1!="k=3"{print $1,$3}' "$work/a" > "$work/counts"
awk '{print $1,$2}' "$work/b" | diff -u "$work/counts" -
cat "$work/a" "$work/b"
echo "Counts agree."
