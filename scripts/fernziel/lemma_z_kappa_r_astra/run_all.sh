#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
output=$(python3 check.py)
printf '%s\n' "$output"
printf '%s\n' "$output" | diff -u reference.txt -
