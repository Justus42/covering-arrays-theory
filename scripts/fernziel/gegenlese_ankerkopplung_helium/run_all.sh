#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
python3 -I -u verify_ankerkopplung.py > "$out"
cat "$out"
diff -u referenz.txt "$out"
echo "OK: Ausgabe gleich referenz.txt"
