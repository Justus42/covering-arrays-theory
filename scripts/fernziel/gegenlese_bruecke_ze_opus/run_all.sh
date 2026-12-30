#!/usr/bin/env bash
# Gegenlese Lemma Z, Bruecke (Z_E) (Nachtrag 368, Astra), Opus.
# k1 (§1, Korang <= 4), k2 (§§2-4, lokale Schritte bei Korang 5), k3 (§6, Grenzbeispiel), k4 (Teil 2, Korang 6).
# Vergleich mit referenz.txt (ohne Zeiten). Laufzeit etwa 20 s, Python 3.10+, nur Standardbibliothek, feste Seeds.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out="$(mktemp)"
for s in matching.py k1_korang_le4.py k2_lokal.py k3_grenze.py k4_korang6.py; do
  python3 -B -E -s "$s"
done > "$out"
if [ "${1:-}" = "--neu" ]; then cp "$out" referenz.txt; echo "referenz.txt neu geschrieben"; exit 0; fi
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
