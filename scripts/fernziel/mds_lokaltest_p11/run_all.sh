#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
sha256sum -c SHA256SUMS
for src in rows links; do
    "${CXX:-g++}" -std=c++20 -O3 -march=native "$src.cpp" -o "$tmp/$src"
done
{
    python3 -B check.py
    "$tmp/rows" >"$tmp/list" 2>"$tmp/list.tmp"
    cat "$tmp/list".tmp
    sha256sum <"$tmp/list"
    python3 partitions.py <"$tmp/list"
    "$tmp/links" 0 <"$tmp/list" >"$tmp/cyclic" &
    pid=$!
    "$tmp/links" 1 <"$tmp/list"
    "$tmp/links" 2 <"$tmp/list"
    wait "$pid"
    cat "$tmp/cyclic"
} | tee "$tmp/output"
diff -u reference.txt "$tmp/output"
