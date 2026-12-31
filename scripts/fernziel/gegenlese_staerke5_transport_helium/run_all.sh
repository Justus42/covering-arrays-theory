#!/bin/sh
set -eu

DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
cd "$DIR"

sha256sum -c SHA256SUMS

TMP="$(mktemp)"
trap 'rm -f "$TMP"' EXIT

PYTHONSAFEPATH=1 python3 "$DIR/check_independent.py" > "$TMP"
diff -u "$DIR/ref.txt" "$TMP"

echo "independent checks reproduced byte-identically"
