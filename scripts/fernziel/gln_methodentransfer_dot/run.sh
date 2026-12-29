#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp -d)
trap 'rm -rf "$out"' EXIT HUP INT TERM
for p in pencil matroid stress; do
  PYTHONSAFEPATH=1 python3 "$p.py" > "$out/$p.txt"
  diff -u "ref/$p.txt" "$out/$p.txt"
  cat "$out/$p.txt"
done
printf '%s\n' 'All 3 reference outputs identical.'
