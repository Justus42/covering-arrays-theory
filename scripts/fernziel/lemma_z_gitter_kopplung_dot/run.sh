#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
TMP=$(mktemp)
trap 'rm -f "$TMP"' 0 1 2 15
{
    python3 structure.py
    python3 model.py
    for q in 8 16 32 64 128; do python3 sparse6.py "$q" 1 0; done
    python3 sparse6.py 32 2 0
    python3 sparse6.py 64 2 0
    python3 sparse6.py 64 1 2
    python3 sparse6.py 32 2 1 --no-tail
} >"$TMP"
diff -u referenz.txt "$TMP"
cat "$TMP"
