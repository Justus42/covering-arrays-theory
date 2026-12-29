#!/usr/bin/env bash
# Lemma Z, Huerde 1 fuer alle Primzahlen p >= 13. Nur Python-Standardbibliothek.
# Aufruf: bash scripts/fernziel/lemma_z_huerde1_alle_p/run_all.sh
# Prueft SHA256SUMS und vergleicht die Ausgabe mit reference.txt (ohne Zeiten).
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' EXIT
{
  python3 lemma_t_bilanz.py
  python3 sichere_geraden.py 11 13 17 19 23 29
} > "$out"
diff -u reference.txt "$out"
echo "OK: Ausgabe stimmt mit reference.txt ueberein"
