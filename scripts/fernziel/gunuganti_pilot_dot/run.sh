#!/bin/sh
set -eu
cd "$(dirname "$0")"
PYTHON=${PYTHON:-python3}
export PYTHONSAFEPATH=1 OPENBLAS_NUM_THREADS=1
tmp=$(mktemp)
trap 'rm -f "$tmp"' 0 HUP INT TERM
{
  "$PYTHON" verify_local.py
  "$PYTHON" exactcert.py verify
  "$PYTHON" primal.py verify
} >"$tmp"
cat "$tmp"
cmp "$tmp" reference.txt
echo 'reference comparison: OK'
