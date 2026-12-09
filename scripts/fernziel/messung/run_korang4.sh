#!/usr/bin/env bash
# KORANG4-SUCHE: Gate 0 (mit F0-ILP, 15 min) und Befund. Die Suche selbst (korang4_lauf.py)
# startet nur nach bestandenem Gate 0.
# Usage: CA_TOOLS=/path/to/ca-tools ./run_korang4.sh [outdir]   (ca-tools @ 0030f9b, nur gelesen)
set -euo pipefail
cd "$(dirname "$0")"
: "${CA_TOOLS:?set CA_TOOLS to a ca-tools clone at 0030f9b}"
O="${1:-out/korang4}"
mkdir -p "$O"
python3 korang4_gf.py
python3 korang4_suche.py liste "$O" > /dev/null
if python3 korang4_suche.py gate0 "$CA_TOOLS/table/arrays/CA_4250_5_7_5.txt" "$O"; then
  python3 korang4_lauf.py "$O" 4
else
  echo "Gate 0 nicht bestanden: keine Suche (Abbruchregel)."
fi
python3 korang4_diagnose.py "$O/ilp/q5_F0.json" > "$O/korang4_diagnose.txt"
python3 korang4_pruef.py "$O/ilp/q5_F0.json" > "$O/korang4_pruef_F0.txt"
python3 korang4_bericht.py "$O" "$O/korang4_ilp.csv"
