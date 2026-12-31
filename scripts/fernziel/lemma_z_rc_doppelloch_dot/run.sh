#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
work=$(mktemp -d)
trap 'rm -rf "$work"' 0 HUP INT TERM
for p in completegrid dgrid eprice rc_local realized; do
  python3 "$p.py" > "$work/$p.out"
  cmp "$work/$p.out" "$p.ref"
  cat "$work/$p.out"
done
printf '%s\n' 'Alle fünf Referenzvergleiche identisch.'
