#!/bin/sh
# Lemma Z, Rand 4, Streuung (Opus): Fremdwort-Erklaerung der Defekte (FW),
# Lochprofil der Zeugen (LP) und Achsenschnittpaare (AS) in GK, q = 16, 64.
# Prueft SHA256SUMS, rechnet neu und vergleicht mit referenz.txt (ohne Zeiten).
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
t=$(mktemp -d)
trap 'rm -rf "$t"' EXIT HUP INT TERM
python3 gk_streuung.py 2 3 > "$t/ausgabe.txt"
cmp referenz.txt "$t/ausgabe.txt"
echo "alle Pruefungen OK (referenz.txt identisch)"
