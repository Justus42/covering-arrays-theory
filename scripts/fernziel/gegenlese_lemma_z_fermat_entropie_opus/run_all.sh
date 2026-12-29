#!/usr/bin/env bash
# Gegenlese Lemma Z, Fermat-Bau (Nachtrag 357) und Entropie (Nachtrag 360), Opus.
# Alle Pruefungen G1-G5, Vergleich mit referenz.txt (ohne Zeiten). Laufzeit etwa 1 min, Python 3.10+ mit numpy.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out="$(mktemp)"
python3 -E -s matching.py > "$out"
for s in g1_fermat_bau.py g2_rechtecktest.py g3_satz_e.py g4_satz_g_u.py g5_reichweite.py; do
  python3 -E -s "$s"
done >> "$out"
if [ "${1:-}" = "--neu" ]; then cp "$out" referenz.txt; echo "referenz.txt neu geschrieben"; exit 0; fi
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
