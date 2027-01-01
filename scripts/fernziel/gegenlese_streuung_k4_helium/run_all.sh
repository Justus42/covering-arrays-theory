#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$DIR"
sha256sum -c SHA256SUMS
TMP=$(mktemp)
trap 'rm -f "$TMP"' EXIT
python3 check_fw_gk.py > "$TMP"
python3 check_astra_k4_toy.py >> "$TMP"
diff -u referenz.txt "$TMP"
echo "OK: Ausgabe gleich referenz.txt"
