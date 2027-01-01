#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
export PYTHONPATH="$PWD${PYTHONPATH:+:$PYTHONPATH}"
export PYTHONSAFEPATH=1
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
python3 check.py > "$tmp"
cmp "$tmp" check.ref
cat "$tmp"
