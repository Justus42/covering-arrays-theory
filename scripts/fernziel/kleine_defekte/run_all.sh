#!/usr/bin/env bash
set -euo pipefail
DIR="$(cd "$(dirname "$0")" && pwd)"
TMPDIR="$(mktemp -d)"
trap 'rm -rf "$TMPDIR"' EXIT

gcc -O3 "$DIR/phantom_multi_sym.c" -o "$TMPDIR/phantom_multi_sym"
gcc -O3 "$DIR/phantom_indep_verify.c" -o "$TMPDIR/phantom_indep_verify"

echo "=== 1. phantom_multi_sym ==="
"$TMPDIR/phantom_multi_sym" 4 1 50000000
"$TMPDIR/phantom_multi_sym" 4 2 50000000
"$TMPDIR/phantom_multi_sym" 4 3 50000000
"$TMPDIR/phantom_multi_sym" 5 1 50000000
"$TMPDIR/phantom_multi_sym" 5 2 50000000
"$TMPDIR/phantom_multi_sym" 5 3 50000000
"$TMPDIR/phantom_multi_sym" 5 4 50000000
"$TMPDIR/phantom_multi_sym" 6 1 5000000

echo "=== 2. phantom_indep_verify ==="
"$TMPDIR/phantom_indep_verify"

echo "=== 3. kleine_defekte_checks.py ==="
python3 "$DIR/kleine_defekte_checks.py"
