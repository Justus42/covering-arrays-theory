#!/bin/sh
# Lemma Z, Rand 4, Doppellochzweig (Opus): Punktbild in GK und Schwelle des
# Duennalphabet-Schlusses TA. Prueft SHA256SUMS, rechnet neu und vergleicht
# mit referenz.txt (ohne Zeiten).
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT HUP INT TERM
{
  python3 gk_punkte.py 2 3
  python3 ta_schwelle.py
} > "$t/ausgabe.txt"
cmp referenz.txt "$t/ausgabe.txt"
echo "alle Pruefungen OK (referenz.txt identisch)"
