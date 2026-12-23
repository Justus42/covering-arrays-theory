#!/usr/bin/env bash
# Gegenlese Opus zu R3_TQ_ECKE_ASTRA.md: Pruefer laufen lassen und mit output.txt vergleichen.
set -euo pipefail
cd "$(dirname "$0")"
sha256sum -c SHA256SUMS
python3 check.py | diff -u output.txt -
echo "run_all: OK"
