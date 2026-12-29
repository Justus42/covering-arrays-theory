#!/bin/sh
set -eu
ROOT=$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)
cd "$ROOT"
export PYTHONPATH="$ROOT"
export PYTHONDONTWRITEBYTECODE=1
sha256sum -c SHA256SUMS
TMP=$(mktemp -d)
trap 'rm -rf "$TMP"' EXIT HUP INT TERM
for p in gauge blocks curves repair nearlines rich mixed loop; do
  python3 "$ROOT/$p.py" > "$TMP/$p.txt"
  diff -u "$ROOT/ref/$p.txt" "$TMP/$p.txt"
  printf '%s: identisch\n' "$p"
done
printf '%s\n' 'Alle acht Referenzausgaben identisch.'
