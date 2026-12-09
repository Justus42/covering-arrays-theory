#!/usr/bin/env bash
# SPEKTRAL-MESSUNG: Gate 0 and P1-P4 on the ca-tools arrays (read only).
# Usage: CA_TOOLS=/path/to/ca-tools ./run_spektral.sh [outdir]
set -euo pipefail
cd "$(dirname "$0")"
: "${CA_TOOLS:?set CA_TOOLS to a ca-tools clone at 0030f9b}"
A="$CA_TOOLS/table/arrays"
O="${1:-out}"
mkdir -p "$O"
python3 spektral_messung.py gate0 "$O"
python3 spektral_messung.py messe "$A/CA_340_4_6_4.txt" 4 340_4_6_4 "$O" --p4
python3 spektral_messung.py messe "$A/CA_4250_5_7_5.txt" 5 4250_5_7_5 "$O" --p4
for c in 0 1 2 3 4 5; do
  python3 spektral_messung.py messe "$A/CA_33_3_6_3.txt" 3 "33_3_5_3_ohne$c" "$O" --drop-col "$c"
done
