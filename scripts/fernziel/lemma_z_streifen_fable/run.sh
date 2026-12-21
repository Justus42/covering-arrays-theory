#!/bin/sh
# Reproduktion: prueft die Ausgabe des Pruefers gegen ausgabe.txt (rund 90 s).
set -eu
cd "$(dirname "$0")"
tmp=$(mktemp)
trap 'rm -f "$tmp"' EXIT
python3 streifen_pruefer.py > "$tmp"
diff -u ausgabe.txt "$tmp"
cat "$tmp"
