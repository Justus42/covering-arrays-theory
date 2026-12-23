#!/usr/bin/env bash
# Lemma Z ueber Stabilitaet zu Netzrueckzuegen: vollstaendige Reproduktion (Bericht LEMMA_Z_STABILITAET_FABLE.md).
# Python 3 mit NumPy, ein Prozess, fester Seed (20261223) fuer die Zufallsproben, keine Suche. Laufzeit etwa 10 s.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
python3 check.py | diff -u output.txt -
echo "OK: output.txt bytegleich reproduziert"
