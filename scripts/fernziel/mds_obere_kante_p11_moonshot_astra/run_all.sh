#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
"${CXX:-g++}" -std=c++17 -O3 -Wall -Wextra -D_GLIBCXX_ASSERTIONS check.cpp -o "$tmp/check"
python3 prepare.py | "$tmp/check" > "$tmp/out"
python3 prepare.py "$tmp/out" > "$tmp/sample"
cat "$tmp/sample" >> "$tmp/out"
diff -u ausgabe.txt "$tmp/out"
tail -4 "$tmp/out"
