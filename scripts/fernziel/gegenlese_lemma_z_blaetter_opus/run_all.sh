#!/usr/bin/env bash
# Gegenlese Lemma Z (Blaetter, Astra): Pruefskripte nachrechnen und mit Referenz vergleichen.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out="$(mktemp)"
trap 'rm -f "$out"' EXIT
python3 checks.py > "$out"
if diff -u referenz.txt "$out"; then
  echo "run_all: Ausgabe identisch mit referenz.txt"
else
  echo "run_all: ABWEICHUNG von referenz.txt" >&2
  exit 1
fi
