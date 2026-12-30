#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"

sha256sum -c SHA256SUMS

tmpfile="$(mktemp)"
trap 'rm -f "$tmpfile"' EXIT

python3 k1_zaehlmass_und_p2.py > "$tmpfile"
python3 k2_wege_und_wechsel.py >> "$tmpfile"
python3 k3_sekanten_und_char2.py >> "$tmpfile"
python3 k4_rang8_und_konstanten.py >> "$tmpfile"

diff -u referenz.txt "$tmpfile"
echo "OK: Ausgabe gleich referenz.txt"
