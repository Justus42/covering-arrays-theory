#!/bin/sh
# Prüfer aus R3_TQ_DASZKO_TRANSFER_DOT.md (Anhang), unverändert übernommen.
set -eu
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
