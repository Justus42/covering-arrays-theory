#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT HUP INT TERM
python3 check.py > "$t/check.ref"
cmp check.ref "$t/check.ref"
python3 pack.py > "$t/pack.ref"
cmp pack.ref "$t/pack.ref"
printf '%s\n' 'Both reference outputs identical.'
