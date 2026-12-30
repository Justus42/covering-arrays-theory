#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 -I -u check.py | tee /dev/stderr | diff -u reference.txt -
echo "OK: reference.txt"
