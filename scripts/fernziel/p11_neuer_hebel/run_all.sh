#!/bin/sh
set -eu
cd "$(dirname "$0")"
work=$(mktemp -d)
trap 'rm -f "$work/nets" "$work/log"; rmdir "$work"' EXIT
g++ -std=c++17 -O3 -march=native -Wall -Wextra nets.cpp -o "$work/nets"
timeout 4h "$work/nets" > "$work/log"
cat "$work/log"
python3 affine.py "$work/log"
