#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
python3 check.py > "$tmp"
diff -u reference.txt "$tmp"
