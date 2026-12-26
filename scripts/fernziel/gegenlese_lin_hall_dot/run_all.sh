#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 -I check.py | diff -u output.txt - && echo "OK: output.txt reproduziert"
