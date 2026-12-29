#!/usr/bin/env bash
# Lemma Z, Zwei-Blatt-Klasse scharf (Opus): Rechnungen nachrechnen und mit Referenz vergleichen.
# Laufzeit etwa 1 Minute (1 Kern). Benoetigt python3 und numpy.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out="$(mktemp)"
trap 'rm -f "$out"' EXIT
{
  python3 klein.py
  python3 gross.py
  python3 modell.py
} > "$out"
if diff -u referenz.txt "$out"; then
  echo "run_all: Ausgabe identisch mit referenz.txt"
else
  echo "run_all: ABWEICHUNG von referenz.txt" >&2
  exit 1
fi
