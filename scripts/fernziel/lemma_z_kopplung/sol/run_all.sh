#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
echo 'OK: output.txt bytegleich reproduziert'
