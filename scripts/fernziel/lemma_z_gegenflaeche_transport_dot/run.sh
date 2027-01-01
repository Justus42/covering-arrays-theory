#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
python3 check.py > "$tmp"
cmp referenz.txt "$tmp"
cat "$tmp"
printf '%s\n' 'OK: Referenz bytegleich'
