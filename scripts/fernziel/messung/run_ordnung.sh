#!/usr/bin/env bash
# ORDNUNG-MESSUNG: Gate 0, M1-M3 on the ca-tools arrays (read only), M4 Behrend control.
# Usage: CA_TOOLS=/path/to/ca-tools ./run_ordnung.sh
set -euo pipefail
cd "$(dirname "$0")"
: "${CA_TOOLS:?set CA_TOOLS to a ca-tools clone at 0030f9b}"
A="$CA_TOOLS/table/arrays"
O=out
mkdir -p "$O"
python3 ordnung_messung.py gate0 "$O"
python3 ordnung_messung.py behrend "$O"
python3 ordnung_messung.py messe "$A/CA_340_4_6_4.txt" 4 340_4_6_4 "$O"
python3 ordnung_messung.py messe "$A/CA_4250_5_7_5.txt" 5 4250_5_7_5 "$O"
for c in 0 1 2 3 4 5; do
  python3 ordnung_messung.py messe "$A/CA_33_3_6_3.txt" 3 "33_3_5_3_ohne$c" "$O" --drop-col "$c"
done
