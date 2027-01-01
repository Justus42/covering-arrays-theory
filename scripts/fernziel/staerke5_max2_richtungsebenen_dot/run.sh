#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' 0 1 2 3 15
export PYTHONPATH="$PWD"
export PYTHONDONTWRITEBYTECODE=1
for prog in check matrixcheck planes sharedclass holes
do
  python3 -m "$prog" >> "$out"
done
diff -u referenz.txt "$out"
echo "Alle Referenzausgaben identisch."
