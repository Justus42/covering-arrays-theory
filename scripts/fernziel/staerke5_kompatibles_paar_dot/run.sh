#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
tmp=$(mktemp)
trap 'rm -f "$tmp"' 0 HUP INT TERM
PYTHONSAFEPATH=1 sh replay.sh > "$tmp"
diff -u ref.txt "$tmp"
cat "$tmp"
