#!/usr/bin/env bash
# Gegenlese Lemma Z Transport (Opus): alle Pruefungen P1-P7, Vergleich mit referenz.txt.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
out="$(mktemp)"
for s in p1_konzentration.py p2_satz_g.py p3_satz_r_astra.py p4_duenn_vs_gerade.py p5_redei_probe.py p6_familie_dick.py p7_konstanten.py; do
  python3 -I "$s"
done > "$out"
if [ "${1:-}" = "--neu" ]; then cp "$out" referenz.txt; echo "referenz.txt neu geschrieben"; exit 0; fi
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
