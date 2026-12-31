#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
{
    python3 -IB -u check.py
    python3 -IB -u projection.py
} | tee /dev/stderr | diff -u reference.txt -
echo 'OK'
