#!/usr/bin/env bash
# Lemma Z und Nelsons Mittelungsargument: vollstaendige Reproduktion (Bericht LEMMA_Z_NELSON_FABLE.md).
# Python 3 mit NumPy, ein Prozess, kein Seed, keine Suche. Laufzeit etwa 30 s.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
