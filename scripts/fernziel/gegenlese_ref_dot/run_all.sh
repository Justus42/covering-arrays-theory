#!/bin/sh
set -eu
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
node check.js | diff -u output.txt - && echo "OK: output.txt reproduziert"
