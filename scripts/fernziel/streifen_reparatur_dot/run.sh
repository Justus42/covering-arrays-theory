#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 pruefer.py > "$tmp"
diff -u ausgabe.txt "$tmp"
cat "$tmp"
