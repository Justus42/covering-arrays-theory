#!/usr/bin/env bash
set -euo pipefail
cd "$(dirname "$0")"
python3 part_a_bounds.py
echo
python3 part_b_checks.py
