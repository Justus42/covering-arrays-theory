#!/usr/bin/env bash
set -euo pipefail

DIR="$(cd "$(dirname "$0")" && pwd)"
cd "$DIR"

sha256sum -c SHA256SUMS

OUT="$(mktemp)"
BIN="$(mktemp)"
trap 'rm -f "$OUT" "$BIN"' EXIT

gcc -O2 -std=c99 -Wall -Wextra -o "$BIN" check_huerten_all.c

{
  echo "=== check_formeln.py ==="
  python3 check_formeln.py
  echo "=== check_huerten_all.c ==="
  "$BIN"
} > "$OUT"

diff -u reference.txt "$OUT"
echo "OK: Ausgabe stimmt exakt mit reference.txt ueberein."
