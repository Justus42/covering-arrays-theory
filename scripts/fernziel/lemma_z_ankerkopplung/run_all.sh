#!/usr/bin/env bash
# Lemma Z, Ankerkopplung (Opus): alle Kontrollen, etwa 1 CPU-Minute.
set -euo pipefail
cd "$(dirname "$0")"
python3 -I -u check.py | tee /dev/stderr | diff -u reference.txt -
echo "OK: Ausgabe gleich reference.txt"
