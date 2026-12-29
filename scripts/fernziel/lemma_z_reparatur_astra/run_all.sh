#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 checks.py | diff -u reference.txt -
cat reference.txt
