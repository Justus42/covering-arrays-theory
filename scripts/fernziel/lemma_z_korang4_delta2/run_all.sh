#!/usr/bin/env bash
# Lemma Z, Korang 4, δ = 2: alle Standardbibliothek-Rechnungen.
# Prüft SHA256SUMS, führt die Skripte aus und vergleicht mit reference.txt.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' EXIT
for s in zerfall.py lemma_t2.py schichten.py zaehlungen.py gewichts_z.py; do
  echo "=== $s"
  python3 "$s"
done > "$out"
if diff -u reference.txt "$out"; then
  echo "OK: Ausgabe gleich reference.txt"
else
  echo "FEHLER: Ausgabe weicht von reference.txt ab" >&2
  exit 1
fi
