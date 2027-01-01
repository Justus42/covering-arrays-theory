#!/bin/sh
# Gegenlese MAX2 / Forschung (P4): Reproduktion. Ausgabe deterministisch, ohne Zeiten.
set -eu
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS >/dev/null
( cd ../katalog_spreizungen_49_dot && sha256sum -c SHA256SUMS >/dev/null )
tmp=$(mktemp)
{
  echo "== identitaeten.py 3 5 7 =="
  python3 identitaeten.py 3 5 7
  echo "== klein_rang.py catalogue49.txt =="
  python3 klein_rang.py ../katalog_spreizungen_49_dot/catalogue49.txt
} > "$tmp"
if cmp -s "$tmp" referenz.txt; then echo "Referenz identisch"; rm -f "$tmp"; else echo "ABWEICHUNG, siehe $tmp"; exit 1; fi
