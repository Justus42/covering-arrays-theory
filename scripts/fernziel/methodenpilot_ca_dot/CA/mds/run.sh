#!/bin/sh
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT HUP INT TERM
node check.js > "$tmp"
diff -u reference.txt "$tmp"
