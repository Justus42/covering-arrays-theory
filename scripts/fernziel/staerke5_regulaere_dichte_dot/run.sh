#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
OUT=$(mktemp)
trap 'rm -f "$OUT"' 0
trap 'exit 1' HUP INT TERM
PYTHONSAFEPATH=1 python3 density.py > "$OUT"
cmp "$OUT" ref.txt
cat "$OUT"
printf '%s\n' 'all checks OK'
