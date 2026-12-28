#!/bin/sh
set -eu
cd "$(dirname "$0")"
w=$(mktemp -d)
trap 'rm -rf "$w"' 0 1 2 3 15
c++ -O3 -std=c++17 dd_independent.cpp -o "$w/audit"
for t in 41 10; do
    "$w/audit" type697.txt "$t" > "$w/goal$t.txt"
    diff -u "ref/goal$t.txt" "$w/goal$t.txt"
    cat "$w/goal$t.txt"
done
printf 'B: Referenzvergleich OK\n'
