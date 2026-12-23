#!/usr/bin/env bash
# Lemma Z, nabenreicher Fall: vollstaendige Reproduktion (Bericht LEMMA_Z_NABENREICH_FABLE.md).
# Python 3 mit NumPy, ein Prozess, fester Seed (20261223 + q) fuer die ausgeduennten Testmengen, keine Suche. Laufzeit etwa 5 s.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
