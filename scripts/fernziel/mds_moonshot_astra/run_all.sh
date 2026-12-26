#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -I check.py > "$out"
diff -u reference.txt "$out"
cat "$out"
