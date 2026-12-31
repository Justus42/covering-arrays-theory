#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' 0 1 2 15
python3 check.py > "$tmp"
diff -u referenz.txt "$tmp"
cat "$tmp"
