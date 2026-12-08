#!/usr/bin/env bash
# SATZ-T-MESSUNG: Gate 0 und Messung an den ca-tools-Arrays (nur gelesen).
# Aufruf: CA_TOOLS=/pfad/zu/ca-tools ./run_messung.sh
set -euo pipefail
cd "$(dirname "$0")"
: "${CA_TOOLS:?CA_TOOLS auf einen ca-tools-Klon setzen}"
A="$CA_TOOLS/table/arrays"
O=out
mkdir -p "$O"
python3 satz_t_messung.py gate0 "$O"
python3 satz_t_messung.py messe "$A/CA_340_4_6_4.txt" 4 340_4_6_4 "$O"
python3 satz_t_messung.py messe "$A/CA_4250_5_7_5.txt" 5 4250_5_7_5 "$O"
for c in 0 1 2 3 4 5; do
  python3 satz_t_messung.py messe "$A/CA_33_3_6_3.txt" 3 "33_3_5_3_ohne$c" "$O" --drop-col "$c"
done
