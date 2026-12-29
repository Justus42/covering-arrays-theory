#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
out=$(mktemp)
trap 'rm -f "$out"' EXIT
{ python3 checks.py; python3 approximation.py; } | tee "$out"
diff -u referenz.txt "$out"
