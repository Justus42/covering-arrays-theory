#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' 0 1 2 3 15
"${CXX:-g++}" -std=c++17 -O3 phase.cpp -o "$tmp/phase"
"$tmp/phase" > "$tmp/raw"
cp "$tmp/raw" "$tmp/out"
for arg in fresh min minfull pencil verifydfs; do
    "$tmp/phase" "$arg" >> "$tmp/out"
done
"$tmp/phase" dump > "$tmp/matrices"
python3 certcheck.py "$tmp/raw" "$tmp/matrices" >> "$tmp/out"
diff -u referenz.txt "$tmp/out"
echo 'Alle Referenzausgaben identisch.'
