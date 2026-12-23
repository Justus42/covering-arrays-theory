#!/usr/bin/env bash
# Lemma Z, Zweig (b): vollstaendige Reproduktion (Bericht LEMMA_Z_ZWEIG_B_FABLE.md).
# Python 3 mit NumPy, ein Prozess, fester Seed (20261223) fuer die ausgeduennten Testmengen, keine Suche. Laufzeit etwa 70 s.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
