#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
cd "$DIR"

sha256sum -c SHA256SUMS

BIN="$(mktemp /tmp/check_pg2_17.XXXXXX)"
OUT="$(mktemp /tmp/gegenlese_korang4_thas_helium.XXXXXX)"
trap 'rm -f "$BIN" "$OUT"' EXIT

gcc -O3 -Wall -Wextra -o "$BIN" check_pg2_17.c

{
    python3 -u check_p0_and_a4.py
    python3 -u check_arcs_pg2_pg3.py plane direct
    echo "== C-Gegenprobe PG(2,p) (inkl. p=17, k=16 und p=19, k=18)"
    "$BIN" 7 6
    "$BIN" 11 10
    "$BIN" 11 9
    "$BIN" 13 12
    "$BIN" 17 16
    "$BIN" 17 17
    "$BIN" 19 18
    "$BIN" 19 19
} > "$OUT"

if [[ "${1:-}" == "--write-ref" ]]; then
    cp "$OUT" reference.txt
    echo "reference.txt geschrieben ($(sha256sum reference.txt | awk '{print $1}'))"
else
    diff -u reference.txt "$OUT"
    echo "OK: Ausgabe stimmt mit reference.txt ueberein"
fi
