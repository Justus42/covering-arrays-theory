#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 -I check_q11.py | diff -u output.txt - && echo "OK: output.txt reproduziert"
