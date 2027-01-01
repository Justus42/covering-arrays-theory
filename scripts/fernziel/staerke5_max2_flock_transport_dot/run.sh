#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' 0 1 2 3 15
python3 check.py > "$out"
diff -u referenz.txt "$out"
echo 'Alle Referenzausgaben identisch.'
