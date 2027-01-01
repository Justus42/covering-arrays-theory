#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
PYTHONSAFEPATH=1 python3 check_gstar_helium.py > "$tmp"
PYTHONSAFEPATH=1 python3 check_astra_441_s3_helium.py >> "$tmp"
cmp referenz.txt "$tmp"
cat "$tmp"
printf '%s\n' 'OK: Ausgabe gleich referenz.txt'
