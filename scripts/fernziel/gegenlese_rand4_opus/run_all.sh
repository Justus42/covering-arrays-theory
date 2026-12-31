#!/usr/bin/env bash
# Gegenlese Rand 4 (Opus): alle eigenen Pruefer, Vergleich mit der Referenz,
# danach Astras Pruefer zu Nachtrag 403 und 406 (nur laufen lassen).
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
{
  python3 -IBu pruef_projektion.py
  python3 -IBu pruef_inzidenz.py
  python3 -IBu pruef_modelle.py
} | tee /dev/stderr | diff -u referenz.txt -
echo "OK: referenz.txt"
bash ../lemma_z_rand4_astra/run_all.sh > /dev/null
echo "OK: Astra 403 (lemma_z_rand4_astra)"
bash ../lemma_z_haeufung_astra/run_all.sh > /dev/null
echo "OK: Astra 406 (lemma_z_haeufung_astra)"
