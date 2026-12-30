#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -rf -- "$work"' EXIT
for name in exact3 search; do
    "${CXX:-g++}" -std=c++17 -O3 -ffp-contract=off -Wall -Wextra "$name.cpp" -o "$work/$name"
    "$work/$name" >> "$work/witnesses"
done
python3 -I check.py "$work/witnesses" > "$work/output"
diff -u reference.txt "$work/output"
cat "$work/output"
echo 'OK'
