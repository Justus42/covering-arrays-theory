#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
g++ -std=c++17 -O3 -march=native -Wall -Wextra rank.cpp -o "$tmp/rank"
"$tmp/rank" 0 > "$tmp/odd" 2> "$tmp/a" &
pid=$!
"$tmp/rank" 1 > "$tmp/even" 2> "$tmp/b"
wait "$pid"
cat "$tmp/odd" "$tmp/even"
python3 slice.py "$tmp/a" "$tmp/b"
