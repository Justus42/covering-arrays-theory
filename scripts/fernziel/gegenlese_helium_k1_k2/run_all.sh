#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
tmp1=$(mktemp)
tmp2=$(mktemp)
trap 'rm -f "$tmp1" "$tmp2"' EXIT
python3 verify_k1_k2.py > "$tmp1"
python3 verify_k1_k2.py > "$tmp2"
diff -u "$tmp1" "$tmp2"
if [[ -f output.txt ]]; then
  diff -u output.txt "$tmp1"
fi
cat "$tmp1"
