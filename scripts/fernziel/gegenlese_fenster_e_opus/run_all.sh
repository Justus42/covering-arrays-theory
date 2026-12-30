#!/usr/bin/env bash
# Gegenlese Lemma Z, Fenster (E) bei Korang fuenf (Nachtrag 364, Astra), Opus.
# P1 (lokale Ungleichung (L), (2), (3) direkt), P2 (Quotient, (4)-(6), Satz 1), P3 (Normkurve, Teil 2).
# Vergleich mit referenz.txt (ohne Zeiten). Laufzeit etwa 40 s, Python 3.10+ mit numpy, feste Seeds.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c --quiet SHA256SUMS
out="$(mktemp)"
for s in p1_lokal.py p2_quotient.py p3_normkurve.py; do
  python3 -B -E -s "$s"
done > "$out"
if [ "${1:-}" = "--neu" ]; then cp "$out" referenz.txt; echo "referenz.txt neu geschrieben"; exit 0; fi
if diff -u referenz.txt "$out"; then echo "OK: Ausgabe gleich referenz.txt"; else echo "ABWEICHUNG"; exit 1; fi
