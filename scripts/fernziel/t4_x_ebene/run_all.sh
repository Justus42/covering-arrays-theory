#!/bin/sh
# T4-X-EBENE: alle Pruefungen, deterministisch, nur Standardbibliothek.
set -eu
cd "$(dirname "$0")"
export PYTHONOPTIMIZE=0
timeout 1h python3 -B check.py
timeout 1h python3 -B hl_parity.py
