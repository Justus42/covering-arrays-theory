#!/bin/sh
set -eu
DIR=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$DIR"

OUT=$(mktemp)
trap 'rm -f "$OUT"' EXIT

PYTHONSAFEPATH=1 python3 verify_d34.py > "$OUT"
PYTHONSAFEPATH=1 python3 verify_v4_and_o.py >> "$OUT"

diff -u ref.txt "$OUT"
sha256sum -c SHA256SUMS
echo "all checks OK"
