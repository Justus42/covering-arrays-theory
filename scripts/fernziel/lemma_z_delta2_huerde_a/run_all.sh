#!/usr/bin/env bash
# Lemma Z, Korang 4, delta = 2: Huerde A und B. Nur Standardbibliothek, etwa 10 s.
# Prueft SHA256SUMS, fuehrt die Skripte aus und vergleicht mit reference.txt.
set -euo pipefail
export PYTHONDONTWRITEBYTECODE=1
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' EXIT
for s in formeln.py kleine_p.py kandidaten.py; do
  echo "=== $s"
  python3 "$s"
done > "$out"
if diff -u reference.txt "$out"; then
  echo "OK: Ausgabe gleich reference.txt"
else
  echo "FEHLER: Ausgabe weicht von reference.txt ab" >&2
  exit 1
fi
