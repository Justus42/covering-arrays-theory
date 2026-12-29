#!/usr/bin/env bash
# Gegenlese Lemma Z Hürde 1 (Astra, Nachtrag 345). Nur Python-Standardbibliothek.
# Aufruf: bash scripts/fernziel/gegenlese_lemma_z_huerde1_opus/run_all.sh
# Vergleicht die Ausgabe mit reference.txt (enthält keine Zeiten). Laufzeit etwa 2 min.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out=$(mktemp)
trap 'rm -f "$out"' EXIT
{
  python3 lemma_t.py
  python3 safe_lines.py 7 11 13 17 19
  python3 directions.py
  python3 delta1.py
} > "$out"
diff -u reference.txt "$out"
echo "OK: Ausgabe stimmt mit reference.txt ueberein"
